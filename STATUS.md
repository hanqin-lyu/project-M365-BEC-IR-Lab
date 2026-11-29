# STATUS

Written by the mainline session only. Overwritten, not appended. Last update: 2026-11-29.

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
  users, two lab Outlook.com mailboxes (attacker, supplier), the VPN and the test user's Authenticator. No other
  tenant, personal or work account, Azure subscription or real mailbox.
- No Graph activity logs; evidence comes from the Defender portal, Entra and Purview only.
- The investigation (3-def) must not see the randomiser output or the attack run sheet
  until the walkthrough is written.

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
- `[placeholder]` markers in plan files: plan choices are written as decisions, unknown
  results are left out.

【下一步】
1. Phase 0 sessions reported 2026-11-29; work is on four unmerged branches
   (claude/phase0-infra-416cee, -attack-4fa7a1, -def-4503db, -report-0f5d54).
2. Option A chosen 2026-11-29: the owner knows what ran; the randomiser only takes
   timing and noise out of his hands, and every finding must stand on log evidence.
   README rewritten (Noise and wrong turns, Phases, Design notes). 2-attack files
   fixed to match and checked. 3-def restored its README (changes now on main) and
   aligned checklist.md. 1-infra reporter fix done. Phase 0 session work complete;
   branches not merged (attack/ stays unmerged until the walkthrough is written).
   Open for the owner: VPN exit country (distinct from the N1 travel country).
3. README batch applied on main (uncommitted): app connector baseline row, phase 1
   test traffic, notification record, colleague-b reports, lab-admin unlicensed, one
   break-glass, one phone, MailItemsAccessed Sync limit, inbox rules in OWA.
   Left: name the template files under Deliverables after report/ is merged.
4. Owner: two Outlook.com lab mailboxes, harmless link page and VPN ready.

【已部署资源清单】
None. The E5 trial has not been started.

【当前花费】
A$0.
