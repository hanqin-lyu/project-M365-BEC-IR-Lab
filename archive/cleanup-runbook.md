# M365 BEC lab: clean-up runbook (2026-12-15)

The owner runs every step. Tick as you go. Do not start a section before the one above it
is done. Order matters: evidence first, then what is public, then the tenant.

Already done by the mainline (copies only, nothing deleted):
- [x] Session notes copied to `archive/session-notes/` (1-infra findings, 3-def phase 0).
- [x] `attack/` archived from both attack branches to `archive/attack-phase0/` and
      `archive/attack-phase2/` (incl. `link-page/index.html`, commit list).

## 0. Evidence (before anything is deleted)

Save into `M365-IR/sreenshots/` (raw, unredacted; stays outside the repo).

- [x] E1. In the VM, Edge profile Attacker: open attacker-mbx. Screenshot the
      "temporarily blocked" banner and the draft in Drafts. Do not click Verify.
- [x] E2. Defender portal, Email & collaboration, Explorer (or Advanced hunting,
      `EmailEvents`): INV-2041 (N4, 12-15). Screenshot or export: delivery location,
      threat types, detection methods, directionality.
- [x] E3. Same for INV-1101 (12-10, quarantined as High Confidence Phish), if not
      already screenshotted.
- [x] E4. (done: archive/purview-audit-2026-11-30_2026-12-14.csv, 489 records,
      11-30 05:37Z to 12-14 23:55Z; 12-15 not in it yet, audit lag) Purview portal, Audit: new search, 2026-11-29 to 2026-12-15, all users, all
      activities. Export to CSV. If it is too big, split by week.
- [x] E5. (done: archive/entra-signins/, 4 CSVs, 11-30 00:18Z to 12-15 01:20Z) Optional: Entra admin center, Sign-in logs, last 30 days, Download (CSV), for
      the forensic section (session and token findings).
- [x] E6. (not found; covered by the E4 export) If the 12-07 Purview export (MailItemsAccessed + Send) is still on disk, move it
      into `archive/`.

## 1. Outside the tenant

- [x] 1.1 Netlify: delete the link-page site (Site configuration, Delete this site).
      Check the URL no longer loads. Then delete the Netlify account (User settings).
- [x] 1.2 VM: disconnect Proton and sign out. Then remove the VM in VMware Fusion
      (Virtual Machine Library, right-click, Delete, Move to Trash, then empty).
      This removes the snapshot, Edge profiles, eM Client and any EICAR exclusion.
      Do E1 before this.
- [x] 1.3a attacker-mbx: left as is (owner, 2026-12-15). It is blocked and closing it
      would need phone verification, so it is not signed in to again and is left to
      expire as an inactive account.
- [x] 1.3b Close supplier-mbx (account.microsoft.com, Your info, Close account). Microsoft
      keeps a closed account for 30 or 60 days before it is gone; pick 30.
- [x] 1.4 Proton (owner, 2026-12-15): the VM used Proton as a guest, so nothing is left
      after the VM was deleted. The phone app and its account are kept for later use.
- [x] 1.5 Mac: uninstall eM Client if it is still there from T4.

## 2. Tenant (delete the whole tenant)

Sign in as break-glass, or activate Global Administrator for lab-admin in PIM.
Source: Microsoft Learn, "Delete a tenant in Microsoft Entra ID" and "Close your
Microsoft business account".

- [x] 2.1 (card cannot be removed: the billing account must keep one payment method, only
      replace. Left as is; the subscription is deleted, so nothing can bill. It goes with
      the tenant.) Microsoft 365 admin center, Billing, Your products: confirm recurring billing
      is off. Billing, Payment methods: remove the card if it can be removed.
- [x] 2.2 Delete the users finance-user, colleague-a, colleague-b (Users, Active users).
      Keep the Global Administrator you are signed in with. Then delete the other admin
      (lab-admin or break-glass) only if the delete check later asks for it.
- [x] 2.3 (subscription deleted, about 2026-12-15 12:32 local; tenant delete possible from about 2026-12-18 12:32) Billing, Your products: Cancel subscription on the E5 trial (feedback form,
      Cancel). Then Delete on the same subscription (set Subscription status to All if
      it is hidden), accept the terms. State becomes Disabled; Deprovisioned after 72 h.
      Data is gone after that; E1–E6 must be done.
- [ ] 2.4 After 72 h: Entra admin center, Microsoft Entra ID, Overview, Manage tenants,
      tick the tenant, Delete. Fix anything the checks list (for example a leftover
      Entra ID Free subscription needs nothing; other blocks link to how to pass).
- [ ] 2.5 Phone: remove the five lab accounts from Microsoft Authenticator. Hardware
      key: remove the break-glass passkey.
- [ ] 2.6 Password manager: delete the lab entries (tenant accounts, both Outlook.com
      mailboxes, Netlify, Proton, VPN IP notes).

## 3. Local git (run from the main repo folder) – done 2026-12-15

Archive is done (see top), so these lose nothing.

```bash
cd /Users/hanqin/VSCODE/github/project-M365-BEC-IR-Lab
git worktree remove .claude/worktrees/phase0-attack-4fa7a1
git worktree remove .claude/worktrees/phase0-infra-416cee
git worktree remove .claude/worktrees/phase0-report-0f5d54
git branch -D claude/phase0-attack-4fa7a1 claude/phase2-attack-d58fa2
git branch -d claude/phase0-def-4503db claude/phase0-infra-416cee claude/phase0-report-0f5d54
git push origin --delete claude/phase0-infra-416cee
```

`-D` only for the two attack branches (not merged; archived). `-d` refuses if a branch
is not merged, which is a safety check for the other three.

## 4. After the briefing is written (not now)

- The repo (public on GitHub) and `M365-IR/` (screenshots, handover, archive): delete
  or archive.
- Site project page: handled in the site changes.
- Claude sessions for 1-infra, 3-def, 4-report: archive.
