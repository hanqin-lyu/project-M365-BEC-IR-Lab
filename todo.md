# todo

Written by the mainline session only. Other sessions report finished items to the
mainline, which ticks them here. Phases follow the README.

Sessions: **mainline** (plan, STATUS, todo, resume and site), **1-infra** (tenant setup,
settings, hardening changes), **2-attack** (attack scripts and schedule; the owner runs
them), **3-def** (investigation, containment, recovery), **4-report** (report and
coverage; writes only after real results exist).

Separation rule: 3-def never opens the run sheet, the randomiser output or 2-attack's
chat until the walkthrough is written.

## Mainline – before any fork
- [x] Confirm the S0 items with the owner (boundary, cost cap, threat model, framework, interview story)
- [x] Architecture diagram (tenant, users, external mailboxes, VPN, Defender / Entra / Purview)
- [x] Owner reviews and commits README.md, STATUS.md and todo.md (a23184b)

## Phase 0 – Prepare, no tenant
- [x] 2-attack: attack run sheet for steps 1–5, including what to do if attack disruption fires (branch claude/phase0-attack-4fa7a1, not merged)
- [x] 2-attack: noise list and randomiser script (writes its output outside the repo) (same branch)
- [x] 2-attack: fake IT call script for step 2 (branch claude/phase0-attack-4fa7a1, not merged)
- [x] 3-def: investigation checklist per problem (P1–P6) (branch claude/phase0-def-4503db, not merged)
- [x] 3-def: first KQL drafts, tables and fields commented (15 drafts, not run; same branch)
- [x] 3-def: hypothesis log template (same branch)
- [x] 4-report: report, recovery and notification templates (branch claude/phase0-report-0f5d54, not merged)
- [x] 1-infra: list of lab users and mailboxes (branch claude/phase0-infra-416cee, not merged)
- [ ] Owner: two Outlook.com lab mailboxes (attacker, supplier), harmless link page and VPN ready

## Phase 1 – Tenant baseline (1-infra)
- [ ] Owner starts the E5 trial (recurring billing off if a card is asked); finance user, two colleagues and break-glass account created
- [ ] Baseline settings table filled in with recorded values and screenshots
- [ ] Test traffic sent; table and field names confirmed, KQL drafts corrected (hand to 3-def)
- [ ] Any default that differs from the plan noted in Design notes

## Phase 2 – Run the attack (2-attack, owner runs)
- [ ] Randomiser run; output and attacker run log kept apart from the investigation
- [ ] Steps 1–5 and the chosen noise run on schedule
- [ ] Colleagues report what they received

## Phase 3 – Review automation, then investigate the gaps (3-def)
- [ ] Automation review: AIR findings, each pending action approved or rejected with the reason
- [ ] Gaps investigated: OAuth grant, what was read (P3), privilege check (P5), anything AIR missed
- [ ] Noise items ruled out with evidence; hypothesis log kept
- [ ] Timeline; time to detect, AIR time, analyst time, time on dead ends
- [ ] Randomiser output opened and compared

## Phase 4 – Contain and recover (3-def)
- [ ] Remaining containment in order, then the P1 re-test
- [ ] Hidden mail restored; funds procedure and notification record written

## Phase 5 – Harden and train
- [ ] 1-infra: each change in the hardening table made
- [ ] 2-attack: re-test for each row, including steps not stopped
- [ ] 1-infra: one Attack simulation training run copying the real lures

## Phase 6 – Report and publish
- [ ] 4-report: post-incident report with MITRE mapping, metrics and admin comparison
- [ ] 4-report: Results section in the README with the real numbers
- [ ] Mainline: resume entry and site page from merged results only

## Close
- [ ] Redaction check before publishing (tenant ID, domain, mailboxes, IPs, screenshots)
- [ ] Trial ended or cancelled; nothing billed
- [ ] Wave 2 (admin account) only if phase 6 is done and the trial has time
