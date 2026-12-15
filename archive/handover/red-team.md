# Red team brief (2-attack)

Written by the white cell (owner + mainline). Outside the repo on purpose. Red team
sessions read this file and the `attack/` branch only.

## The exercise
A team-style red vs blue exercise in the lab tenant, not a real attack. Three roles:
- **Red (2-attack):** plans the attack and noise; the owner carries out every step.
- **Blue (3-def):** detects, reviews AIR, investigates, contains. Starts only from what
  a SOC would see: a user report or an alert.
- **White cell (owner + mainline):** knows both sides, sets the rules, decides when a
  step is blocked, and holds the answer key.

## What red is not given (do not open)
- `/Users/hanqin/Documents/Cert/project/M365-IR/handover/blue-team.md`
- The 1-infra hand-over note in the side-session notes folders (it mixes both sides).
- `investigation/`, `docs/phase1-test-traffic.md`, `STATUS.md`, `todo.md` in the repo.
Red does not learn what the tenant logs, which queries blue has, or how blue's checks
went. Red learns about defences only the way an attacker would: by what happens.

## Scope and targets
- Victim: `finance-user` (standard finance account, no admin role).
- `colleague-a`: gets the EICAR version of step 1.
- `colleague-b`: gets the internal phishing in step 5.
- External: `attacker-mbx` (yours), `supplier-mbx` (the "supplier", run by the owner).
- Out of scope: `lab-admin`, break-glass, anything outside the lab tenant and the two
  lab mailboxes.
- Red knows the finance user deals with suppliers. Which supplier, which thread and
  what invoices look like are found only after access, in the mailbox (step 5 is built
  from what red finds there).

## Red infrastructure (owner decision 2026-12-14)
- Attacker device: a Windows 11 VM in VMware Fusion on the owner's Mac, free and
  unactivated. Everything red does runs in it: `attacker-mbx`, the step 2 sign-in,
  eM Client (steps 3 and 5), the step 4 rules in Outlook on the web.
- The attacker VPN runs only in the VM. One exit country for the whole run,
  different from the travel-noise country. The Mac stays off the VPN.
- N1 (colleague travel sign-in) runs on the owner's phone with a VPN app set to the N1
  country, turned off straight after (white cell OK, 2026-12-14). The phone has no VPN
  during the step 2 approval.
- eM Client keeps running in the VM until the white cell says containment is over.
- Snapshot the VM before phase 2.
- Not Kali: the attack needs only a browser, a VPN and eM Client (no Linux version).

## Rules of engagement
- No default setting is loosened to make a step work. A blocked step is a result.
- Step 1 attachment is EICAR only. The link goes to a harmless page with no sign-in
  form. No credential harvesting page.
- Step 2: the MFA approval is made on the owner's phone after the fake IT call.
- The low-permission noise app must not ask for mail, file, calendar, contacts or chat
  scopes.
- `supplier-mbx` is used only in the owner's own browser on the Mac, never in an
  automated browser.
- No real person, organisation or recipient outside the lab.
- Red writes no tenant IDs, real addresses, passwords or real IPs in any file.

## When a step does not go as planned
Red records what it saw and stops that step; the white cell decides what happens next.
Write a branch in the run sheet for each of these:
- The step 1 mail never reaches the user, or is never clicked.
- The step 2 sign-in gets no MFA prompt, or the user refuses it.
- The account is disabled or the session revoked partway (attack disruption).

## Where red writes
- The run sheet and scripts: the `attack/` branch (not merged to main before blue's
  walkthrough).
- The randomiser output and the attacker run log (times, what was done):
  `/Users/hanqin/Documents/Cert/project/M365-IR/handover/red-only/`. Never in the
  repo and never in the shared side-session notes folder.
- Hand-back to the mainline: a short message, with nothing blue must not see.
