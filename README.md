# M365 Account Compromise & BEC Investigation Lab

A Microsoft 365 E5 trial tenant in which I simulate one complete account compromise
and business email compromise (BEC): phishing, an unusual sign-in, an OAuth consent
grant that keeps the attacker in the mailbox, an inbox forwarding rule, and payment
fraud and internal phishing sent from a finance user's mailbox. Defender's automated
investigation and response (AIR) runs first; I review what it found and proposed,
approve or reject its actions, then investigate what it does not cover. I contain,
recover and harden, and write it up as a client-facing post-incident report.

Status: planning. Nothing is built yet.

> The client is fictional and is the same one used in
> [project-Endpoint-IR-Lab](https://github.com/hanqin-lyu/project-Endpoint-IR-Lab).
> All telemetry, timestamps and screenshots come from my own trial tenant. No synthetic logs.

## Why

- The endpoint project covers endpoint investigation. This one covers account compromise
  and mailbox investigation. Together they are the two incident types SOC analyst and
  junior security analyst roles ask about most.
- It maps to two certifications: the investigation uses SC-200 skills, the containment
  and hardening use SC-300 skills.

## Problems it has to solve

Each part of the investigation and response must serve one of these. Each problem is
answered with evidence from the tenant, not from the simulation notes.

| # | Problem | What the project shows |
|---|---------|------------------------|
| P1 | A password reset does not end the compromise. The OAuth consent grant, the inbox rule and tokens already issued keep working. | Containment in order: revoke sessions, reset the password, remove the inbox rule, revoke the app's consent grant. A re-test then shows each attacker foothold is rejected. |
| P2 | A forwarding inbox rule is quiet, so mail leaves the organisation unseen. | The rule is found, tied to the session that created it, and the mail it forwarded is counted. |
| P3 | The client's first question is which mail was read and whether they must notify anyone. | Purview Audit `MailItemsAccessed` scopes what the attacker read. The report states what was accessed and the evidence for it, as input to the client's notification decision (for example, Australia's Notifiable Data Breaches scheme). |
| P4 | Mail from a real internal finance mailbox is trusted: a request to change bank details or a link to colleagues looks legitimate. | Every payment-fraud email and internal phishing email is traced to its recipients and clicks, the delivered messages are removed, and the report names who must be warned before money moves. |
| P5 | Nobody checks whether the attacker reached admin rights, so a tenant takeover can be missed. | A privilege check with evidence: role assignments, admin consent, new app credentials and mail flow rule changes in the incident window. The report states what was found and how the response would change for an admin account. |
| P6 | Automation is either trusted blindly or redone by hand. Both waste the analyst's time; the first also misses what automation cannot see. | An automation review: what AIR (and automatic attack disruption, if it fires) found, proposed and did; which actions I approved or rejected and why; what it missed. Manual work is spent only on the gaps. |

Each problem gets a metric from the real run. One of them is automation coverage: of the evidence in the final timeline, how much AIR found on its
own and how much needed an analyst, with the time each took.

## The incident

One story, run as a single compromise in this order. The victim is a user in the
fictional client's finance team: a standard account with no admin role, but one that
can make money move. That is the account BEC goes after.

| Step | What happens |
|------|--------------|
| 1 | A phishing campaign reaches several users: the finance user gets a credential-phishing link and clicks it; a colleague gets a version with an attachment, which Defender for Office 365 blocks |
| 2 | Unusual sign-in to the account |
| 3 | Persistence: signed in as the user, the attacker adds the mailbox to a legitimate third-party mail client (eM Client), which grants that app mailbox access that survives a password reset |
| 4 | Inbox rule that forwards mail outside the organisation |
| 5 | From the finance mailbox, the attacker sends a bank-details change request to a lab "supplier" contact, and phishing to colleagues |

Planned MITRE ATT&CK mapping: phishing (T1566.002 link, T1566.001 attachment), valid
cloud account (T1078.004), cloud application integration for persistence (T1671), email
forwarding rule (T1114.003), internal spearphishing (T1534) and financial theft (T1657).
The tables for each step are confirmed against the real data in phase 1.

Step 1 is scoped as a campaign, not a single email: who else received it, what verdict
each message got, whether it was delivered, and whether it was removed after delivery
(zero-hour auto purge). The attachment is the EICAR anti-malware test file, never a real
malware sample. The investigation stays on the email side; what would happen if an
attachment were opened on a device is endpoint work, covered by
[project-Endpoint-IR-Lab](https://github.com/hanqin-lyu/project-Endpoint-IR-Lab).

The investigation also runs a privilege check (P5): did the attacker gain or use admin
rights? In this story the expected answer is no, but the answer has to come from the
logs, not from the simulation notes.

## Noise and wrong turns

A real investigation starts without knowing the story and takes wrong turns. I know the
story, so the lab adds real uncertainty instead of acting out mistakes:

- **Benign noise.** Around the attack, the other lab accounts do normal things that look
  suspicious. Each one has to be checked and ruled out with evidence.

  | Noise | Looks like | Ruled out by |
  |-------|------------|--------------|
  | A colleague signs in through a VPN in another country (travel) | A second compromised account | MFA satisfied, known device, nothing suspicious after the sign-in |
  | A colleague creates a normal inbox rule (newsletters to a folder) | A second malicious rule | Created from that user's own session; no external forwarding |
  | A colleague consents to a low-permission app | A second persistence app | Only `User.Read`; no mailbox reads by that app |
  | The "supplier" sends normal invoice emails before the attack | Every supplier email is fraud | Only one message asks to change bank details, and it came from the attacker's session |
  | A user reports a clean email | Another phishing wave | Clean verdict; closed as a false report |

- **I do not know the details.** A randomiser script, which I run, picks the time of
  each attack step inside a window and which noise items happen and when. It writes the
  result to a file that stays sealed until the walkthrough is written. I know the
  outline of the story, not the timing or which noise is in it.
- **A hypothesis log.** Every step of the investigation is logged: the hypothesis, the
  query, the result, the conclusion (confirmed or ruled out) and the time spent. The
  ruled-out hypotheses are the wrong turns, each with its evidence. Measured: hypotheses
  tested, how many were ruled out, and the time spent on dead ends.

The report's method section says the noise was planted on purpose and that its timing
and content were unknown during the investigation.

## Deliverables

- An automation review (P6): AIR's findings and proposed actions, my decision on each,
  and what it missed
- An investigation walkthrough of the gaps automation left, with the hypothesis log
  (wrong turns included)
- A record of the containment and hardening actions taken
- A post-incident report for the client, with a section on how the attack, the response
  and the hardening would differ if the account had been an admin
  (standard account: user consent limits, external forwarding blocked, call-back checks
  before bank details change; admin account: separate admin accounts without a mailbox,
  PIM, phishing-resistant MFA)
- A recovery record (see Recovery)
- A user training record (see User reporting and training)

## User reporting and training

Users are part of both detection and prevention, so they appear at both ends of the story.

- **Reporting as a detection source.** The colleague who got the blocked attachment, or
  a colleague who got the internal phishing in step 5, reports it with the built-in
  Report button. The investigation records whether the report or an automatic alert
  came first, and how long each took.
- **Training after the incident.** Attack simulation training (Defender for Office 365,
  included in E5) runs one simulation that copies the real lure: a credential-harvest
  email, and a second one built like the bank-details change request. Users who click
  get training assigned; users who report are counted.
- **Finance process, not only awareness.** For the finance team the recommendation is a
  process control: any change to bank details is confirmed by calling a number already
  on file, never one from the email. Training explains the rule; the rule stops the loss.

Measured: clicks, credentials entered, reports and time to first report. The lab has only a handful of test users, so these numbers
show the mechanism working, not how a real workforce would behave, and the report says so.

## Recovery

BEC does not encrypt or destroy anything, so recovery is not about restoring systems.
It is about the money, the mail, the account and the people who were contacted. The
report covers each, with who did what and when.

| Area | What recovery means here | Evidence |
|------|--------------------------|----------|
| Funds | The client contacts its bank's fraud team at once to stop or recall any payment, and reports to ReportCyber. No money moves in the lab, so this is written as the procedure and the time it would start, not as a result. | Timeline entry for when the fraud was confirmed and when the bank would be called |
| Mail | Supplier replies that the attacker's inbox rule moved or deleted are found and restored, so the user sees the real conversation again. | Restored items from Deleted Items and Recoverable Items |
| Account | After containment the account is back to a known-good state: no unknown sessions, app grants, inbox rules or MFA methods. A re-test shows each attacker foothold is rejected (P1). | Re-test results |
| People | The impersonated supplier and every colleague who received the phishing are told what happened and what to ignore or check. | List of who was told and when |

## Phases

The E5 trial runs for about a month (25 licences), so
everything that does not need the tenant is done before it starts. I am both the
attacker and the investigator: the randomiser's output, with the real timing and the
noise picked, stays sealed after phase 2 and is not opened until the investigation in
phase 3 is written.

| Phase | Work | Done when |
|-------|------|-----------|
| 0. Prepare (no tenant) | Attack run sheet for steps 1–5, including what to do if automatic attack disruption disables the account partway (stop, record it as a result, and decide whether to re-run the later steps); investigation checklist per problem (P1–P6); first KQL drafts with tables and fields commented; report and recovery templates; the noise list and the randomiser script; hypothesis log template; list of lab users and mailboxes; the Outlook.com mailbox and VPN ready. | Every step has a planned evidence source, and the run sheet can be followed without the tenant in front of me |
| 1. Tenant baseline | Start the trial. Create the lab users: the finance user and two colleagues. Record the default settings that change the story: user consent, external forwarding, anti-malware and Safe Attachments, audit including `MailItemsAccessed`, AIR's automation level (which actions need approval) and whether automatic attack disruption is on. Send test traffic and check the tables and field names the KQL drafts rely on. | Defaults recorded with screenshots; field names confirmed or the drafts corrected; checks noted in Design notes |
| 2. Run the attack | Run the randomiser, then follow its schedule: the campaign (link and EICAR attachment), sign-in from a second network, consent grant, inbox rule, fraud and phishing emails, with the noise items mixed in. Colleagues report what they received. | All five steps and the chosen noise ran; the randomiser output is sealed |
| 3. Review automation, then investigate the gaps | Start from the first alert or user report and the AIR investigation it started. Check each AIR finding against the evidence and approve or reject each pending action, with the reason. Then investigate only what AIR did not cover: the OAuth grant, what was read (P3), the privilege check (P5), and anything it missed. Check and rule out each noise item met on the way. Log every hypothesis. Build the timeline. | Automation review, hypothesis log and walkthrough written; time to detect, AIR time, analyst time and time on dead ends recorded; then the sealed output is opened and compared |
| 4. Contain and recover | The remaining containment in order, beyond what AIR did, then the re-test (P1). Restore hidden mail, write the funds procedure and the notification record. | Re-test shows every attacker foothold rejected; recovery record complete |
| 5. Harden and train | Restrict user consent and turn on admin consent requests; block automatic external forwarding; tighten Conditional Access for sign-in; one Attack simulation training run copying the real lures. Re-run the relevant attack steps against the hardened tenant. | Each hardening change has a before and after result; simulation results recorded |
| 6. Report and publish | Post-incident report with the MITRE mapping, metrics and the admin comparison. Add a Results section with the real numbers; update the site page. | Report in the repo; README and site match the real run |

Wave 2, only if phase 6 is done and the trial still has time: the same story against an
admin account.

### Lab setup choices

The plan is a starting point; any of these can change once the lab is running.

- **The external mailbox.** A free Outlook.com mailbox made for the lab receives the
  forwarded mail (step 4) and plays the "supplier" (step 5). No real third party
  receives anything.
- **The second network for step 2.** The attacker signs in through a VPN exit in another
  country.

## Design notes

- Real uncertainty, not acted-out mistakes. Writing wrong turns into a story I already
  know would read as staged. Benign noise and a sealed randomiser make the dead ends real,
  and the hypothesis log shows each one with its evidence. Telling noise from attack is
  most of a SOC analyst's day, so the noise is part of the skill being shown, not filler.
- Split out of the endpoint project, which dropped the M365 identity and email half
  because it needs a test tenant. This project is that half, done on its own.
- Automation first, analyst on the gaps. In E5, AIR already clusters the phishing,
  finds recipients and clicks, and proposes removing mail and blocking URLs; attack
  disruption can disable a compromised account on its own. Redoing that by hand would
  not be how a real SOC works. So the analyst reviews the automation (is each finding
  right, should each action run) and spends manual effort on what it does not do:
  persistence through the app grant, what was read, the privilege check, recovery
  outside the tenant, and the report. What AIR and attack disruption actually do is
  recorded from the real run.
- The OAuth consent grant is persistence, not a second way in. The attacker already has
  the password after step 2; the app grant (mail read and send, plus `offline_access`)
  is how access outlives a password reset and session revocation. It is made from the
  compromised session, not from a separate consent-phishing email, so the story has one
  initial access. It is also what makes P1 hold and what the consent hardening answers.
  ATT&CK lists this as T1671 Cloud Application Integration (Persistence).
- The victim is a finance user, not an admin. BEC targets accounts that can move money,
  which are usually standard accounts. An admin compromise is a different incident (a
  tenant takeover: app-only consent to every mailbox, mail flow rules, new credentials on
  apps, changes to federation or Conditional Access) with a different response. Running
  both would double the work inside a time-limited trial, so the admin case is covered by
  the privilege check and the report's comparison section. A full admin run is wave 2,
  only if the main story is done and the trial still has time.
- Step 5 includes payment fraud, because that is the goal of BEC. Without it the story
  is an account compromise, not BEC. The "supplier" is a second lab mailbox; no real
  supplier, bank or recipient is used.
- The malicious attachment is part of step 1's campaign scope, not a second attack path.
  Email threats come as credential phishing, malware attachments and BEC; this project
  follows one credential-phishing click into BEC, and uses the blocked attachment to show
  how a campaign is scoped. A full malware path ends on a device, which is endpoint work.
  The report uses the verdict Defender actually shows for the EICAR file.
- Impersonation BEC (lookalike domains, spoofed senders, no account compromise) is not
  simulated. It leaves little to investigate inside the tenant; the report covers it as
  a hardening recommendation (anti-impersonation policies, SPF, DKIM and DMARC).
- Step 3 uses a real mail client, not a custom app. A new tenant's default
  Microsoft-managed consent policy stops users consenting to mail permissions such as
  `Mail.Read` for most apps, but a second default policy still lets them consent for a
  few popular mail clients (Apple Mail, Spark, eM Client, Samsung Email). So no setting
  has to be loosened for the lab: the attacker uses eM Client, a legitimate app the
  default allows. Hardening turns that mail-client policy off and turns on admin consent
  requests.
- No Microsoft Graph activity logs. Step 3 is proven from three sources that are
  already in an E5 tenant, all reachable from the Defender portal and Purview: the Entra
  audit event for the consent grant (who, when, which permissions); Purview Audit
  `MailItemsAccessed`, which carries the app's ID for every mailbox read; and Entra
  non-interactive sign-ins, which show the app refreshing its token and from which IP,
  and then failing after the grant is revoked (the P1 re-test). The same app ID and IP
  across all three is the corroboration. Graph activity logs would need an Azure
  subscription, a Log Analytics workspace and a diagnostic setting, cost time inside a
  short trial, and may not even see eM Client if it does not use the Graph API. Most
  small Australian organisations do not collect them either. The report notes them as
  an extra source for organisations that already do.
