# STATUS

Written by the mainline session only. Overwritten, not appended. Last update: 2026-12-15.

【决定 2026-12-15】
The M365 BEC lab is terminated (owner, 2026-12-15). Forks 2–4 are cancelled. Phase 2
stopped at step 1: Outlook.com temporarily blocked the attacker mailbox for unusual
activity, so the step 1 mail was never sent (it stays in drafts; Verify was not clicked).
Fork 2 closed 2026-12-15; nothing was bypassed. Its note is
handover/red-only/2-attack-closeout.md in the owner's Cert folder (run log beside it).
Protections hit:
- Step 1: Outlook.com temporarily blocked the attacker mailbox for unusual activity (new
  account sending a link over a VPN). The EICAR lure was never sent.
- N4: an ordinary supplier invoice landed in finance-user's Junk Email (default filtering).
- Prep, 2026-12-14: GitHub refused an account for the attacker mailbox ("email domain
  could not be verified"); the link page moved to Netlify.
- Never reached: the click, MDO URL and attachment checks, EICAR on the endpoint, MFA,
  consent, inbox rules, step 5.
Artifacts (nothing deleted yet): in the tenant only the N4 mail in finance-user's Junk
(no red sign-in, rule, consent or account). Outside: attacker mailbox (blocked, one
draft), supplier mailbox (N4 in Sent Items), Netlify account and the link-page site
(still public), two Proton accounts, the VM (snapshot pre-phase2, Edge profiles, eM
Client with no account, Proton connected, maybe an EICAR folder exclusion).

Replacement (revised by the owner the same day): no mini lab. The existing material
becomes a deep-dive briefing on AiTM → BEC (Identity and access track):
- Technical point: why MFA does not stop AiTM, and what happens after a session is stolen.
- Case: Microsoft's 2022 public write-up of the AiTM phishing → BEC campaign.
- Core content: the owner's own attack attempt: difficulties, which default protection
  blocked which step, and the forensic findings from phase 1 and the run.
Order: collect material, confirm evidence is exported, clean up everything the lab made
(tenant and local, full list confirmed by the owner before anything is deleted), then
write the briefing, then the site.

Site impact (spec in site-structure-decisions.md). Not changed yet:
- Remove the BEC project from Architecture; it does not go into Write-ups either.
- Remove "to be validated in the M365 BEC lab" from the KQL tools row.

The sections below are the plan as it stood before the decision. Kept for the record.

【目标】
A Microsoft 365 E5 trial tenant where the owner simulates one account compromise and BEC
against a standard finance user, reviews what Defender AIR found and proposed, investigates
only the gaps, contains, recovers, hardens, and writes a client-facing post-incident report.
Interview story (S0, confirmed 2026-11-29): "I ran a real BEC end to end in an M365
tenant: reviewed Defender's automation instead of redoing it, proved the attacker's app
access survived a password reset, scoped which mail was read for the notification
decision, and showed each hardening change stopping – or not stopping – the step it
targets."

【约束】
- Hard rules in CLAUDE.md: Claude edits files only (owner commits unless he says so), no
  tenant changes by Claude, no secrets, never invent results, lab tenant only.
- No default security setting is loosened to make a step work. A default that blocks a
  step is recorded as a result.
- E5 trial: about one month, 25 licences. Everything that does not need the tenant is
  done in phase 0, before the trial starts.
- Cost cap A$0: E5 trial, two free Outlook.com mailboxes, the owner's existing VPN. If the
  trial asks for a card, recurring billing is turned off on day one. No Azure subscription.
- Environment boundary (S0, confirmed 2026-11-29): only the E5 trial tenant, its lab
  users, two lab Outlook.com mailboxes (attacker, supplier), the attacker's lab device,
  the VPN and the test user's Authenticator. No other
  tenant, personal or work account, Azure subscription or real mailbox.
- No Graph activity logs; evidence comes from the Defender portal, Entra and Purview only.
- Red vs blue exercise (owner, 2026-12-14): each team gets only its own brief, outside
  the repo in the owner's Cert folder, handover/red-team.md and handover/blue-team.md.
  Red output goes to handover/red-only/. Mainline + owner are the white cell. Blue never
  sees the red brief, run sheet or randomiser output until its walkthrough is written;
  red never sees blue's brief, investigation/ or phase 1 log findings. STATUS.md and
  todo.md are white cell files. README keeps the attacker device generic until the report.

【已定稿】
- README plan (pushed, dc06fee): five-step incident, P1–P6, noise and wrong turns,
  deliverables, user reporting and training, recovery with sources and checks, settings
  before and after (baseline and hardening tables), phases 0–6, wave 2, design notes.
- Step 2: MFA stays on; a fake IT call gets the user to approve (T1621, T1566.004).
- Step 3: eM Client consent grant as persistence (T1671), allowed by the default
  mail-client consent policy.
- Step 4: forwarding rule (expected to bounce on the default) plus a hiding rule (T1564.008).
- Step 5: bank-details change request to a lab "supplier" plus internal phishing.
- AIR runs first; analyst reviews it and works the gaps (P6).
- S0 done 2026-11-29, in README "Boundary, cost and threat model": environment boundary,
  cost cap A$0, three-line threat model, frameworks (MITRE ATT&CK; Essential Eight for
  MFA and admin privileges only), interview story (above). Project type: identity +
  detection and response.
- S1 done 2026-11-29: Mermaid architecture diagram in README "Architecture". It adds a
  second Outlook.com mailbox (attacker: sends step 1, receives the step 4 forward) and a
  harmless link page with no sign-in form (no credential harvesting page).
- Break-glass account: created in phase 1, excluded from every CA policy (README lab
  setup choices, hardening table, design notes).
- Admin account and PIM (owner, 2026-11-30): lab-admin keeps Security Administrator
  active; every other role is eligible in PIM and activated per task with a reason and
  time limit; its standing Global Administrator becomes eligible after phase 1, once a
  break-glass sign-in is tested. Break-glass stays Global Administrator with MFA
  (passkey). Role list verified by 1-infra on Microsoft Learn (docs/lab-users.md on its
  branch). lab-admin now needs an E5 licence with Exchange Online off (PIM needs P2).
- Attacker device (owner, 2026-12-14): a Windows 11 VM in VMware Fusion on the owner's
  Mac, with the VPN client and eM Client installed only there; snapshot before phase 2;
  eM Client kept running until containment ends. Not Kali (no use for its tools; no eM
  Client for Linux). Supplier mailbox stays in the Mac browser. README updated.
- Attacker VPN (owner, 2026-12-14): Proton VPN free tier in the VM. The exit country
  is random: connect once on run day, keep it up until containment ends, record any
  drop or country change as a result. N1 uses the Proton app on the phone with a second
  Proton account (never the VM's account), with its country checked against the
  attacker exit first.
- Same-day run (owner, 2026-12-14): steps 1–5 in a morning window of 3–4 h, then
  containment the same day. eM Client stays up through the password reset, at least
  one token refresh after it, and the grant revoke. The white cell sets when colleague-b
  reports and when 3-def starts; red is not told. Delayed audit and alert data on the
  day are recorded as a result, not worked around.
- Chinese summary of the plan: docs/M365_BEC_IR_Lab_Plan.md in the owner's Cert folder
  (not in this repo). The README wins when they differ.
- Site page Projects/M365-BEC-IR-Lab.html matches the plan (f0d634d).

【已作废的方向】
- Custom OAuth app for step 3 (blocked by the default consent policy).
- Consent-phishing email as a second initial access (step 3 is persistence only).
- Admin account as the main victim (only P5 check and wave 2).
- Ransomware / DR in this project.
- Microsoft Graph activity logs.
- Turning MFA off for standard users; AiTM phishing kits; MFA push fatigue.
- Allowing external forwarding to make step 4 work.
- A credential harvesting page that copies the Microsoft sign-in (impersonation).
- One Outlook.com mailbox for both attacker and supplier.
- A "sealed" schedule that keeps the timing and noise unknown to the owner (he runs
  every step, so it cannot hold).
- Time-of-day sign-in limits (Conditional Access has no time condition).
- The full five-step BEC run with red vs blue forks (terminated 2026-12-15; replaced by
  the AiTM → BEC deep-dive).
- `[placeholder]` markers in plan files: plan choices are written as decisions, unknown
  results are left out.

【下一步】
Clean-up runbook: archive/cleanup-runbook.md in the owner's M365-IR folder (outside the repo).
Done 2026-12-15: evidence saved (screenshots E1–E3, Purview audit CSV 11-30..12-14, Entra
sign-in CSVs 11-30..12-15, session notes and attack/ files archived); Netlify site and
account deleted; VM deleted; supplier mailbox closed; eM Client removed from the Mac;
all worktrees and lab branches deleted (local and remote); tenant users deleted; E5
trial subscription cancelled and deleted (about 12:32 local).
Kept on purpose: attacker mailbox (blocked; left to expire, not signed in again);
Proton app and account on the phone.
1. From about 2026-12-18 12:32 local (72 h): delete the tenant in Entra (Manage tenants).
2. Then: Authenticator entries, break-glass passkey on the hardware key, password manager
   entries. Confirm the card is removed and nothing was billed.
3. Done 2026-12-15: AiTM → BEC deep-dive published on the site (Briefings/aitm-to-bec-2026.html, affdc69).
4. Done 2026-12-15: site changes (e511255).
5. After the briefing: decide on this repo (public) and the M365-IR folder; archive the
   remaining Claude sessions.

【已部署资源清单】
- Microsoft 365 E5 trial tenant, started 2026-11-29. Users deleted and the subscription
  cancelled and deleted 2026-12-15; tenant deletion due from 2026-12-18.
- Accounts: lab-admin (Global Admin; E5 licence with Exchange off planned before PIM), break-glass (unlicensed, Global
  Admin, passkey), finance-user, colleague-a, colleague-b (E5 licence each).
- No Azure subscription. Outside: lab mailboxes, link page and VPN per docs/lab-users.md.

【当前花费】
A$0.
