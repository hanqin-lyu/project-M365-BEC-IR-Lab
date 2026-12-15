# Blue team brief (3-def)

Written by the white cell (owner + mainline). Outside the repo on purpose. Blue team
sessions read this file, `main` and their own branch only.

## The exercise
A team-style red vs blue exercise in the lab tenant. Blue is the SOC for this tenant.
Blue knows an exercise will run during the trial (ends about 2026-12-29), not when,
not from where and not with what. The README describes the scenario in outline;
treat it as a threat briefing, not as evidence. Every finding must stand on logs.

## What blue is not given (do not open)
- `/Users/hanqin/Documents/Cert/project/M365-IR/handover/red-team.md` and the
  `red-only/` folder next to it.
- The `attack/` branch, the run sheet, the randomiser output, 2-attack's chat.
- The 1-infra hand-over note in the side-session notes folders (it mixes both sides);
  what blue needs from it is below.
- `STATUS.md` and `todo.md` (white cell files).

## How blue starts
Like a SOC: from a user report (`colleague-b` is the user who reports), an alert or an
incident in the Defender portal. Not from a message saying "the attack is done".

## The environment blue owns (phase 1, recorded)
- Baseline settings: `docs/phase1-baseline.md` (B0–B11, A1–A6, PIM1–PIM7).
  Microsoft defaults: security defaults on, no Conditional Access, user consent
  "Microsoft managed" with the mail-client policy on, admin consent requests off,
  external forwarding "Automatic - System-controlled", no preset email policies,
  AIR email remediation waits for approval, attack disruption with no exclusions
  (break-glass not excluded).
- Audit was off on this trial; it was turned on 2026-11-30. Mailbox audit records
  rules, sends and reads from about 2026-11-30 evening on.
- Admin: `lab-admin` works through PIM (Security Administrator active, other roles
  eligible, Global Administrator eligible). Break-glass is the only active GA.
- User baseline: `finance-user` used Outlook on the web normally on 2026-12-10 to
  12-13, from the usual device and location, with internal and external mail. Use it
  as the "normal" for sign-in and mail queries.

## What the logs can and cannot show (phase 1 tests)
- KQL in `investigation/kql/`: 01–06, 08–13 and 15 checked against test traffic.
  07 (external forward) and 14 (email remediation) are not yet checked.
- `CloudAppEvents` works since the Microsoft 365 connector was connected; no backfill
  before that. Exchange records can take hours, sometimes about a day.
- `UrlClickEvents` stayed empty for the whole tenant: the built-in Safe Links
  protection does not rewrite links. A click is shown by what follows it.
- `EmailEvents` `LatestDeliveryLocation` does not follow inbox-rule moves. Hidden mail
  is found from `MailItemsAccessed` folder paths, content search or the mailbox.
- Mail sent through a Graph mail client carries a Microsoft IP, not the client's.
  Tie it by app ID and session, not by IP.
- `SessionId` ties an interactive sign-in to the Exchange actions in that session
  (OWA reads, rules, sends) and to a mail client's delegated reads and sends. App-only
  Microsoft background reads have no `SessionId`.
- Graph mail-client reads are logged per opened item (Bind), not for the whole sync.
- Save `Get-InboxRule` output before removing a rule: a rule made before audit started
  has no `New-InboxRule` record.
- A built-in alert tuning rule resolves "Email reported by user as not junk" alerts.
  A Resolved alert may mean suppressed, not investigated: list the tuning rules first.

## Known benign activity (rule it out, do not chase it)
- `lab-admin` consent to "Microsoft Graph Command Line Tools", about 2026-11-30 03:47Z.
- Purview Workload Content Administrator added to `lab-admin` by
  PurviewRoleAssignmentMigrator, 2026-11-30 03:51Z (from the Search and Purge group).
- Three `New-Mailbox` records, 2026-12-03, by Office 365 Search Service (arbitration
  mailboxes).
- Break-glass: set-up sign-ins on 2026-11-29/30, including three rows from JP and SG in
  `EntraIdSignInEvents` that are not in the Entra portal.
- `lab-admin` PIM activations: the owner's own admin work. Check reason and time.
- Phase 1 test traffic on `colleague-a` (2026-11-30 to 12-07, mails titled "Lab test"),
  since cleaned up.

## Where blue writes
- `investigation/` on its own branch; hypothesis log as it goes.
- Hand-back to the mainline: a short message. Blue opens the red side only after its
  walkthrough is written and the white cell says so.
