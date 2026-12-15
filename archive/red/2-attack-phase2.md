# 2-attack: phase 2 run sheet ready (2026-12-14, red only)

Branch claude/phase2-attack-d58fa2 (worktree phase0-infra-416cee). Not committed; owner commits.
Owner merges main into this branch first (git merge main); attack/ is never merged into main
before blue's walkthrough.

Changed (uncommitted):
- attack/run-sheet.md: rewritten from red's view only. Owner prep checklist; where each action
  runs (VM over vpn-exit / Mac home IP / phone); VM and VPN prep with snapshot; "Red records"
  per step instead of planned log evidence; step 3 includes mailbox recon; step 5 built from a
  supplier thread found after access (invoice copied as PDF in the VM, fictional account
  BSB 999-999 / 9999 9999); stop branches "record, stop, white cell decides" for step 1 not
  landing or not clicked, no MFA prompt or refused, consent refused, rule refused, attack
  disruption. Admin commands and re-enable removed (lab-admin out of scope for red).
- attack/noise.md: N1 on the phone with a phone VPN (agreed 12-14); N3 states the
  scope rule; N4 says supplier mailbox only from the Mac browser.
- Role names aligned with docs/lab-users.md in attack/ (incl. randomiser.py strings).

White cell agreed 12-14: N1 on the phone with a phone VPN, off straight after, never on during step 2.
Still open for the owner: VM, vpn-exit and country, attacker-mbx, link-page, randomiser run
(--out into this folder).

Update 2026-12-14 (white cell): VPN is Proton free in the VM (exit country random; record as seen; home country = stop and tell white cell; after a drop reconnect once, never again for the old country). N1 on a different VPN app on the phone, white cell OK. Same-day run approved: steps 1-5 in the morning inside a 3-4 h randomiser window; eM Client runs until the white cell ends containment. Edge profiles renamed attacker / finance.

Prep status 2026-12-14 (owner, in the VM over Proton, prep-day exit Japan): attacker-mbx created (MFA on, private recovery email); link-page live on Netlify (account made with attacker-mbx; GitHub sign-up refused "email domain could not be verified"), public, checked from a Mac private window; Proton kill switch Advanced; eM Client installed, no account; snapshot pre-phase2 taken. Commits on claude/phase2-attack-d58fa2: d491da4, 5624a4b.
Open: N1 phone VPN app (not the VM's Proton account); N3 app pick; run day and randomiser run.
