# 2-attack (red) close-out — 2026-12-15

The lab was terminated by the mainline on 2026-12-15. The run stopped in step 1. Nothing was
bypassed. Source: `run-log.md` in this folder. Only what was actually hit is listed.

## Protections that blocked or changed a step

| When | Step | Protection (default, not changed) | What was seen |
|---|---|---|---|
| Run day, ~11:34 local | Step 1, lure (a) link mail to finance-user | Outlook.com (consumer) anti-abuse on the sending account `attacker-mbx`, new account sending over a VPN | Banner: "We've noticed some unusual activity in your Outlook account. To help protect you, we've temporarily blocked it." with a Verify button; "We couldn't send" notice. Mail stayed in Drafts. Verify was not clicked. Lure (b) with EICAR to colleague-a was never sent. |
| Run day, ~10:59 local | N4 (benign noise, before step 1) | Tenant inbound mail filtering, defaults | The plain supplier invoice mail from `supplier-mbx` (Outlook.com) to finance-user landed in Junk Email, not the inbox. Not a block, but a default filter verdict on benign external mail. |
| Prep, 2026-12-14 | link-page hosting | GitHub sign-up check | GitHub refused to create an account with `attacker-mbx`: "email domain could not be verified". Netlify was used instead. |

Not reached, so nothing to report: the click, Defender for Office 365 URL/attachment checks,
Windows Security on the EICAR file, the MFA prompt (step 2), consent (step 3), inbox rules
(step 4), step 5. No browser-side detection was hit by red.

## Artefacts created (nothing deleted yet; mainline decides)

**In the tenant**
- One inbound mail in finance-user's Junk Email: supplier invoice "INV-2041" from `supplier-mbx` (N4).
- No sign-in as a tenant user by red, no inbox rules, no app consent, no accounts created by red.

**Outside the tenant**
- `attacker-mbx` (Outlook.com): currently in a temporary block; one unsent draft "Statement of account" in Drafts; MFA and a recovery email set.
- `supplier-mbx` (Outlook.com): the N4 mail in Sent Items.
- Netlify account (signed up with `attacker-mbx`) and the public `link-page` site (static page, no form). Still online.
- Proton VPN: free account used in the VM; a second Proton account on the phone (N1 was not run).
- Attacker VM (Windows 11, VMware Fusion): snapshot `pre-phase2`, Edge profiles `Attacker` and `finance` (no sync), eM Client installed with no account, Proton VPN connected. A Windows Security folder exclusion for EICAR may have been added; not confirmed by the owner.
- Files: `run-log.md`, `schedule.sealed.json`, `2-attack-phase2.md` and this note in `handover/red-only/`. Branch `claude/phase2-attack-d58fa2` (last commit `b05718f`), not merged into main.

Suggested first clean-up when the mainline decides: take the Netlify site offline, disconnect
the VM VPN, remove the VM's EICAR folder exclusion if it exists.
