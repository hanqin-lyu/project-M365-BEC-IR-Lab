# M365 Account Compromise & BEC Investigation Lab

A Microsoft 365 E5 trial tenant in which I simulate one complete account compromise
and business email compromise (BEC): phishing, an unusual sign-in, an OAuth consent
grant that keeps the attacker in the mailbox, an inbox forwarding rule, and payment
fraud and internal phishing sent from a finance user's mailbox. I then investigate it in
the Defender portal starting from the alert, contain and harden, and write it up as a
client-facing post-incident report.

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

Metrics for each problem: [placeholder — filled in from real runs].

## The incident

One story, run as a single compromise in this order. The victim is a user in the
fictional client's finance team: a standard account with no admin role, but one that
can make money move. That is the account BEC goes after.

| Step | What happens |
|------|--------------|
| 1 | A phishing campaign reaches several users: the finance user gets a credential-phishing link and clicks it; a colleague gets a version with an attachment, which Defender for Office 365 blocks |
| 2 | Unusual sign-in to the account |
| 3 | Persistence: signed in as the user, the attacker consents to an app with mailbox access, so access survives a password reset |
| 4 | Inbox rule that forwards mail outside the organisation |
| 5 | From the finance mailbox, the attacker sends a bank-details change request to a lab "supplier" contact, and phishing to colleagues |

MITRE ATT&CK mapping and the tables used for each step: [placeholder — filled in once
checked against real data].

Step 1 is scoped as a campaign, not a single email: who else received it, what verdict
each message got, whether it was delivered, and whether it was removed after delivery
(zero-hour auto purge). The attachment is the EICAR anti-malware test file, never a real
malware sample. The investigation stays on the email side; what would happen if an
attachment were opened on a device is endpoint work, covered by
[project-Endpoint-IR-Lab](https://github.com/hanqin-lyu/project-Endpoint-IR-Lab).

The investigation also runs a privilege check (P5): did the attacker gain or use admin
rights? In this story the expected answer is no, but the answer has to come from the
logs, not from the simulation notes.

## Deliverables

- An investigation walkthrough that starts from the alert, including the wrong turns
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

Measured: [placeholder — clicks, credentials entered, reports and time to first report,
from the real simulation]. The lab has only a handful of test users, so these numbers
show the mechanism working, not how a real workforce would behave, and the report says so.

## Recovery

BEC does not encrypt or destroy anything, so recovery is not about restoring systems.
It is about the money, the mail, the account and the people who were contacted. The
report covers each, with who did what and when.

| Area | What recovery means here | Evidence |
|------|--------------------------|----------|
| Funds | The client contacts its bank's fraud team at once to stop or recall any payment, and reports to ReportCyber. No money moves in the lab, so this is written as the procedure and the time it would start, not as a result. | Timeline entry for when the fraud was confirmed and when the bank would be called |
| Mail | Supplier replies that the attacker's inbox rule moved or deleted are found and restored, so the user sees the real conversation again. | Restored items from Deleted Items and Recoverable Items: [placeholder] |
| Account | After containment the account is back to a known-good state: no unknown sessions, app grants, inbox rules or MFA methods. A re-test shows each attacker foothold is rejected (P1). | Re-test results: [placeholder] |
| People | The impersonated supplier and every colleague who received the phishing are told what happened and what to ignore or check. | List of who was told and when: [placeholder] |

## Phases

The E5 trial runs for a limited time ([placeholder — trial length and end date]), so
everything that does not need the tenant is done before it starts. I am both the
attacker and the investigator: the attack run sheet, with its timestamps, is set aside
after phase 2 and not opened until the investigation in phase 3 is written.

| Phase | Work | Done when |
|-------|------|-----------|
| 0. Prepare (no tenant) | Attack run sheet for steps 1–5; investigation checklist per problem (P1–P5); first KQL drafts with tables and fields commented; report and recovery templates; list of lab users and mailboxes. Decide whether Graph activity logs are collected (see Decisions to settle). | Every step has a planned evidence source, and the run sheet can be followed without the tenant in front of me |
| 1. Tenant baseline | Start the trial. Create the lab users: the finance user and two colleagues. Record the default settings that change the story: user consent, external forwarding, anti-malware and Safe Attachments, audit including `MailItemsAccessed`. Send test traffic and check the tables and field names the KQL drafts rely on. | Defaults recorded with screenshots; field names confirmed or the drafts corrected; checks noted in Design notes |
| 2. Run the attack | Follow the run sheet in one sitting: the campaign (link and EICAR attachment), sign-in from a second network, consent grant, inbox rule, fraud and phishing emails. Colleagues report what they received. | All five steps ran; the run sheet is set aside |
| 3. Investigate | Start from the first alert or user report in the Defender portal. Scope the campaign, build the timeline, and answer P2, P3 and P5 with evidence. | Walkthrough written with evidence for each step, wrong turns included; time to detect recorded |
| 4. Contain and recover | Ordered containment, then the re-test (P1). Restore hidden mail, write the funds procedure and the notification record. | Re-test shows every attacker foothold rejected; recovery record complete |
| 5. Harden and train | Restrict user consent and turn on admin consent requests; block automatic external forwarding; tighten Conditional Access for sign-in; one Attack simulation training run copying the real lures. Re-run the relevant attack steps against the hardened tenant. | Each hardening change has a before and after result; simulation results recorded |
| 6. Report and publish | Post-incident report with the MITRE mapping, metrics and the admin comparison. Fill in Results; update the site page. | Report in the repo; README and site match the real run |

Wave 2, only if phase 6 is done and the trial still has time: the same story against an
admin account.

### Decisions to settle

- **Graph activity logs.** Collecting `MicrosoftGraphActivityLogs` needs a Log Analytics
  workspace, which needs an Azure subscription linked to the trial tenant. The trial does
  not come with one. Either add a pay-as-you-go subscription (cost: [placeholder]) or
  investigate in the Defender portal only and drop the table. Decide in phase 0.
- **The external mailbox.** Step 4 forwards mail outside the organisation and step 5
  writes to a "supplier". Both need a mailbox outside the tenant that I own:
  [placeholder — which one]. No real third party receives anything.
- **The second network for step 2.** [placeholder — how the unusual sign-in is made,
  for example a VPN exit in another country].

## Results

[placeholder — filled in from real runs]

## Design notes

- Split out of the endpoint project, which dropped the M365 identity and email half
  because it needs a test tenant. This project is that half, done on its own.
- The OAuth consent grant is persistence, not a second way in. The attacker already has
  the password after step 2; the app grant (mail read and send, plus `offline_access`)
  is how access outlives a password reset and session revocation. It is made from the
  compromised session, not from a separate consent-phishing email, so the story has one
  initial access. It is also what makes P1 hold and what the consent hardening answers.
  [placeholder — MITRE technique ID checked against the current ATT&CK version.]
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
  [placeholder — confirm in phase 1 how the trial tenant's anti-malware and Safe
  Attachments policies treat the EICAR file, and record the verdict actually shown.]
- Impersonation BEC (lookalike domains, spoofed senders, no account compromise) is not
  simulated. It leaves little to investigate inside the tenant; the report covers it as
  a hardening recommendation (anti-impersonation policies, SPF, DKIM and DMARC).
- New tenants may block user consent for some permissions by default. Check the trial
  tenant's consent settings in phase 1. If the lab has to allow user consent for step 3
  to work, the report says so as a stated lab baseline, and restricting consent becomes
  a hardening recommendation.
- Collect Microsoft Graph activity logs (`MicrosoftGraphActivityLogs`), not just sign-in
  logs. Sign-in logs show that the account authenticated; the Graph logs show what the
  attacker then did through the API — the OAuth consent grant, the forwarding inbox rule,
  and the directory reads before internal spread. The table is not collected by default:
  it is turned on with an Entra ID diagnostic setting routed to the workspace, which needs
  Entra ID P1 (this project already assumes P1) and a directory role to configure. Join it
  back to `SigninLogs` on `SignInActivityId` to tie each Graph call to the sign-in that
  drove it. Graph activity is high volume, so set a short retention and revisit after the
  first ingestion review. [placeholder — field names and the join confirmed against real
  data before any rule is written.]
