#!/usr/bin/env python3
"""Pick the BEC lab timing so the owner does not choose it.

Picks a time for each attack step (1-5, kept in order) inside a window the owner
gives, and decides which noise items run and when. The owner runs every step, so he
knows what runs; the randomiser only takes the timing and the noise choice out of his
hands, and every finding must still stand on log evidence. The result is written to the
file the owner passes and is not printed, so it stays apart from the investigation files
until the walkthrough is written.

Standard library only. Keep the output outside the repo, next to the attacker run log.

Usage:
    python3 randomiser.py --start "2026-12-03T09:00" --end "2026-12-03T17:00"
    python3 randomiser.py --start ... --end ... --out ~/m365-bec-lab/schedule.json

Datetimes are parsed by datetime.fromisoformat (e.g. "2026-12-03T09:00"). A
date-only value ("2026-12-03") is taken as 00:00 that day, so pass times for a
same-day window.
"""

import argparse
import datetime as dt
import json
import os
import random
import sys
from pathlib import Path

# The five attack steps, in the order they must run.
STEPS = [
    ("1", "Phishing campaign (link to finance-user, EICAR to colleague-a) + the click"),
    ("2", "Unusual sign-in from the VPN exit + MFA approved via the fake IT call"),
    ("3", "Persistence: add the mailbox to eM Client (OAuth consent grant)"),
    ("4", "Two inbox rules: forward to attacker-mbx, hide supplier replies"),
    ("5", "Bank-details change request to supplier-mbx + internal phishing to colleague-b"),
]

# Noise items. before_attack=True must fall before step 1 (the supplier invoices).
NOISE = [
    ("N1", "Colleague travel sign-in (VPN abroad, own MFA)", False),
    ("N2", "Colleague creates a normal inbox rule (newsletters to a folder)", False),
    ("N3", "Colleague consents to a low-permission app (User.Read only)", False),
    ("N4", "Supplier sends normal invoice emails (before the attack)", True),
    ("N5", "A user reports a clean email", False),
]

DEFAULT_OUT = Path.home() / "m365-bec-lab" / "schedule.sealed.json"


def parse_when(value):
    try:
        return dt.datetime.fromisoformat(value)
    except ValueError:
        sys.exit(f"Could not parse datetime {value!r}; use e.g. 2026-12-03T09:00")


def ordered_step_times(rng, start, end, min_gap):
    """Five times in [start, end], strictly in order, each at least min_gap apart."""
    span = (end - start).total_seconds()
    needed = min_gap.total_seconds() * (len(STEPS) - 1)
    if span < needed:
        sys.exit(
            f"Window is too short: {len(STEPS)} steps need at least "
            f"{int(needed // 60)} min of gaps, window is {int(span // 60)} min."
        )
    # Pick points in the "free" span (after removing the mandatory gaps), sort,
    # then push each one forward by the gaps that precede it. This guarantees order
    # and spacing without rejection-sampling.
    free = span - needed
    offsets = sorted(rng.uniform(0, free) for _ in STEPS)
    times = []
    for i, off in enumerate(offsets):
        t = start + dt.timedelta(seconds=off + i * min_gap.total_seconds())
        times.append(t.replace(microsecond=0))
    return times


def noise_schedule(rng, start, end, first_step_time, p_run):
    picked = []
    for code, desc, before in NOISE:
        if rng.random() > p_run:
            continue
        hi = first_step_time if before else end
        lo = start
        if hi <= lo:  # no room before the first step; skip this benign item
            continue
        secs = rng.uniform(0, (hi - lo).total_seconds())
        when = (lo + dt.timedelta(seconds=secs)).replace(microsecond=0)
        picked.append({"id": code, "what": desc, "when": when.isoformat()})
    picked.sort(key=lambda n: n["when"])
    return picked


def main():
    ap = argparse.ArgumentParser(description="Seal the BEC lab timing. Output is not printed.")
    ap.add_argument("--start", required=True, help="window start, ISO 8601")
    ap.add_argument("--end", required=True, help="window end, ISO 8601")
    ap.add_argument("--out", default=str(DEFAULT_OUT),
                    help=f"output file (default: {DEFAULT_OUT})")
    ap.add_argument("--min-gap-minutes", type=int, default=10,
                    help="minimum minutes between attack steps (default: 10)")
    ap.add_argument("--noise-probability", type=float, default=0.6,
                    help="chance each noise item runs, 0..1 (default: 0.6)")
    ap.add_argument("--seed", type=int, default=None,
                    help="optional seed; by default a random one is chosen and stored")
    ap.add_argument("--force", action="store_true",
                    help="overwrite the output file if it already exists")
    args = ap.parse_args()

    start, end = parse_when(args.start), parse_when(args.end)
    if end <= start:
        sys.exit("--end must be after --start")
    if not 0.0 <= args.noise_probability <= 1.0:
        sys.exit("--noise-probability must be between 0 and 1")

    out = Path(args.out).expanduser()
    if out.exists() and not args.force:
        sys.exit(f"{out} already exists; pass --force to overwrite (this re-seals the lab).")

    seed = args.seed if args.seed is not None else random.SystemRandom().randrange(2**32)
    rng = random.Random(seed)
    min_gap = dt.timedelta(minutes=args.min_gap_minutes)

    step_times = ordered_step_times(rng, start, end, min_gap)
    steps = [{"step": s, "what": desc, "when": t.isoformat()}
             for (s, desc), t in zip(STEPS, step_times)]
    noise = noise_schedule(rng, start, end, step_times[0], args.noise_probability)

    schedule = {
        "generated_at": dt.datetime.now().replace(microsecond=0).isoformat(),
        "window": {"start": start.isoformat(), "end": end.isoformat()},
        "seed": seed,  # lets the same schedule be reproduced after the walkthrough is written
        "min_gap_minutes": args.min_gap_minutes,
        "noise_probability": args.noise_probability,
        "steps": steps,
        "noise": noise,
    }

    # Warn (do not block) if the output lands inside a git repo, where it could be
    # committed by accident. The run sheet says keep it outside the repo.
    if any((p / ".git").exists() for p in [out.resolve().parent, *out.resolve().parents]):
        print("WARNING: output is inside a git repo. The default path is outside it; if you "
              "keep it in the repo, name it *.sealed.json so .gitignore skips it. Prefer a "
              "path under your home folder.")

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(schedule, indent=2) + "\n")
    os.chmod(out, 0o600)

    # Confirmation only; the schedule itself is never printed, so it stays apart from
    # the investigation files until the walkthrough is written.
    print(f"schedule written to {out}")


if __name__ == "__main__":
    main()
