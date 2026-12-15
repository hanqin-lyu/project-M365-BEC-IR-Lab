# M365 Account Compromise & BEC Investigation Lab

A Microsoft 365 E5 trial tenant in which I simulate one complete account compromise
and business email compromise (BEC): phishing, an unusual sign-in, an OAuth consent
grant that keeps the attacker in the mailbox, inbox rules that try to forward mail out
and hide the supplier's replies, and payment
fraud and internal phishing sent from a finance user's mailbox. Defender's automated
investigation and response (AIR) runs first; I review what it found and proposed,
approve or reject its actions, then investigate what it does not cover. I contain,
recover and harden, and write it up as a client-facing post-incident report.

> **Status: stopped and archived (15 Dec 2026).** The run stopped at step 1: default
> protections blocked the attacker mailbox before any lure reached the victim. The lab
> users and the trial subscription are deleted. The plan below is kept as it was. What the lab did find is
> written up in the briefing
> [From stolen session to payment fraud](https://hanqinlyu.com/Briefings/aitm-to-bec-2026.html).
> This repository is read-only.

> The client is fictional and is the same one used in
> [project-Endpoint-IR-Lab](https://github.com/hanqin-lyu/project-Endpoint-IR-Lab).
> All telemetry, timestamps and screenshots come from my own trial tenant. No synthetic logs.

## Why

- The endpoint project covers endpoint investigation. This one covers account compromise
  and mailbox investigation. Together they are the two incident types SOC analyst and
  junior security analyst roles ask about most.
- It maps to two certifications: the investigation uses SC-200 skills, the containment
  and hardening use SC-300 skills.

## Boundary, cost and threat model

- **Environment.** Only the new E5 trial tenant, the lab users in it (the finance user,
  two colleagues, my admin account and a break-glass account), two Outlook.com mailboxes
  made for the lab (attacker and supplier), a separate lab device for the attacker, my VPN and the Authenticator app on my phone for the test user.
  No other tenant, personal or work account, Azure subscription or real mailbox is touched.
- **Cost.** Cap A$0. If the trial asks for a card, recurring billing is turned off on the
  first day. No Azure subscription is needed.
- **Protect:** the finance user's mailbox, the payments it can set off (supplier bank
  details) and the mail an attacker could read in it.
- **Against:** an outside, financially motivated BEC attacker using phishing, a fake IT
  call to get MFA approved and a legitimate mail client for persistence. No insider
  access; admins are not the target.
- **Assumptions:** the tenant is on Microsoft's defaults (security defaults on, no
  Conditional Access); the victim is a standard account with no admin role; MFA is on but
  a user can be talked into approving it; Defender XDR with AIR is included in E5; no
  device is compromised (endpoints belong to the endpoint project).
- **Frameworks.** MITRE ATT&CK for the attack and the coverage map. Essential Eight for
  two strategies only: multi-factor authentication (step 2 and the admin comparison's
  phishing-resistant MFA) and restricting administrative privileges (P5). The other
  strategies are mostly about Windows endpoints and are not claimed here.

## Architecture

The two external mailboxes, the attacker's device (with the VPN
and eM Client), the phone and the link page are mine and made or used only for the lab. Numbers are the incident steps.

```mermaid
flowchart LR
  subgraph EXT["Outside the tenant (lab only)"]
    ATK["Attacker mailbox<br/>Outlook.com"]
    LINK["Phishing link<br/>harmless page, no sign-in form"]
    VPN["Attacker device<br/>VPN exit abroad<br/>browser + eM Client"]
    PHONE["Test user's phone<br/>Authenticator"]
    SUP["Supplier mailbox<br/>Outlook.com"]
  end
  subgraph T["E5 trial tenant"]
    MDO["Defender for Office 365<br/>Safe Links, Safe Attachments, ZAP"]
    subgraph U["Users and mailboxes"]
      FIN["Finance user (victim)"]
      C1["Colleague A"]
      C2["Colleague B"]
      ADM["My admin account"]
      BG["Break-glass account<br/>not used"]
    end
    ENTRA["Entra ID<br/>sign-ins, audit, app consent,<br/>security defaults, later CA"]
    PV["Purview Audit<br/>MailItemsAccessed, content search"]
    XDR["Defender XDR<br/>alerts, AIR, attack disruption,<br/>advanced hunting"]
  end
  ATK -- "1 link + EICAR" --> MDO
  MDO --> FIN
  MDO --> C1
  FIN -. "1 click" .-> LINK
  VPN -- "2 sign-in, 3 consent" --> ENTRA
  PHONE -- "2 MFA approved" --> ENTRA
  VPN -- "3 mailbox sync" --> FIN
  FIN -- "4 forward, bounces" --> ATK
  FIN -- "5 bank-details request" --> SUP
  SUP -- "replies hidden by rule 4" --> FIN
  FIN -- "5 internal phishing" --> C2
  C1 -- "Report button" --> XDR
  C2 -- "Report button" --> XDR
  MDO -. "email events" .-> XDR
  ENTRA -. "sign-ins, audit" .-> XDR
  PV -. "mailbox audit" .-> XDR
  ADM -- "review, investigate, contain" --> XDR
```

## Problems it has to solve

Each part of the investigation and response must serve one of these. Each problem is
answered with evidence from the tenant, not from the simulation notes.

| # | Problem | What the project shows |
|---|---------|------------------------|
| P1 | A password reset does not end the compromise. The OAuth consent grant, the inbox rule and tokens already issued keep working. | Containment in order: revoke sessions, reset the password, remove the inbox rule, revoke the app's consent grant. A re-test then shows each attacker foothold is rejected. |
| P2 | Inbox rules are quiet: one tries to send mail out, another hides replies the user should see. | Both rules are found and tied to the session that created them; attempted forwards (and whether they bounced) are counted, and the hidden replies are found. |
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
| 2 | Unusual sign-in from another country with the stolen password. The sign-in asks for MFA; posing as IT support on a call, the attacker reads out the number on screen and the finance user enters it in Authenticator. In the lab I approve it on the test user's phone, standing in for that call |
| 3 | Persistence: signed in as the user, the attacker adds the mailbox to a legitimate third-party mail client (eM Client), which grants that app mailbox access that survives a password reset |
| 4 | Two inbox rules: one forwards mail to an outside address, which the tenant's default blocks (the forwarded mail bounces); one moves the supplier's replies into an obscure folder so the finance user does not see them |
| 5 | From the finance mailbox, the attacker sends a bank-details change request to a lab "supplier" contact, and phishing to colleagues |

Planned MITRE ATT&CK mapping: phishing (T1566.002 link, T1566.001 attachment), valid
cloud account (T1078.004), MFA request approved through a fake IT call (T1621, T1566.004), cloud application integration for persistence (T1671), email
forwarding rule (T1114.003), email hiding rule (T1564.008), internal spearphishing (T1534) and financial theft (T1657).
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

A real investigation starts without knowing the story and takes wrong turns. I run both
sides, so I cannot be blind to what happened. Instead of acting out mistakes, the lab
makes the investigation stand on the logs alone:

- **Benign noise.** Around the attack, the other lab accounts do normal things that look
  suspicious. Each one has to be checked and ruled out with evidence.

  | Noise | Looks like | Ruled out by |
  |-------|------------|--------------|
  | A colleague signs in through a VPN in another country (travel) | A second compromised account | Told apart by account and sign-in device: the colleague's own account, from their own known device, matches a planned trip, nothing suspicious after the sign-in |
  | A colleague creates a normal inbox rule (newsletters to a folder) | A second malicious rule | Created from that user's own session; no external forwarding |
  | A colleague consents to a low-permission app | A second persistence app | Only `User.Read`; no mailbox reads by that app |
  | The "supplier" sends normal invoice emails before the attack | Every supplier email is fraud | Only one message asks to change bank details, and it came from the attacker's session |
  | A user reports a clean email | Another phishing wave | Clean verdict; closed as a false report |

- **The randomiser decides, not me.** A randomiser script picks the time of each attack
  step inside a window and which noise items run and when, so I do not choose timing or
  noise to suit the detection. I run what it says, so I know what ran. The rule is that
  the investigation proves every step and rules out every noise item from the logs,
  never from memory or the run notes. The schedule and my attacker run log are kept
  apart from the investigation files and opened only to compare, once the walkthrough
  is written.
- **A hypothesis log.** Every step of the investigation is logged: the hypothesis, the
  query, the result, the conclusion (confirmed or ruled out) and the time spent. The
  ruled-out hypotheses are the wrong turns, each with its evidence. Measured: hypotheses
  tested, how many were ruled out, and the time spent on dead ends.

The report's method section says the noise was planted on purpose, that I ran both the
attack and the noise, and that every finding rests on log evidence. The randomiser
output is the record the findings are compared against.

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
  PIM, phishing-resistant MFA). Template:
  [report/post-incident-report-template.md](report/post-incident-report-template.md)
- A recovery record (see Recovery). Template:
  [report/recovery-record-template.md](report/recovery-record-template.md)
- A notification record: who was told, when, how, and through which contact on file.
  Template: [report/notification-record-template.md](report/notification-record-template.md)
- A user training record (see User reporting and training)

## User reporting and training

Users are part of both detection and prevention, so they appear at both ends of the story.

- **Reporting as a detection source.** The colleague who gets the internal phishing in
  step 5 reports it with the built-in Report button. The colleague who gets the
  attachment is expected never to see it (it is blocked); if it is delivered, it is
  reported too. The investigation records whether the report or an automatic alert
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

### Where the recovery information comes from and how it is checked

One rule applies to every area: nothing the attacker wrote is used to check anything.
Bank details, phone numbers and names in the fraud email are evidence, not contacts.

- **Funds**
  - *Source:* the fraud email itself (Explorer or `EmailEvents`), for when it was sent,
    to whom and what bank details it asked for. The client's accounts payable record
    shows whether any payment went out after that time. In the lab there is no payment,
    so the AP record is part of the procedure, not a result.
  - *Check:* compare the bank details in the email with the supplier's details already on
    file, and confirm with the supplier by calling the number on file. Any payment made
    after the email was sent goes to the bank's fraud team.
- **Mail**
  - *Source:* the inbox rule's creation event and its conditions (`CloudAppEvents`,
    `New-InboxRule`), message trace or `EmailEvents` for every message that matched
    those conditions after the rule was created, and the mailbox's Deleted Items and
    Recoverable Items (Purview content search).
  - *Check:* each matched message is either back in the Inbox or accounted for. Forward
    attempts are counted from message trace (to the external address, delivered or
    bounced), and the count is the same number used for P2.
- **Account**
  - *Source:* the known-good baseline taken in phase 1 (MFA methods, app grants, inbox
    rules); after containment, the Entra audit log, the user's MFA methods, enterprise app
    consent grants, the mailbox's inbox rules, and interactive and non-interactive sign-ins.
  - *Check:* the state after containment matches the baseline, item by item. The re-test
    attempts (P1) appear as failed sign-ins with the expected error code, not as
    successful ones.
- **People**
  - *Source:* recipients of the fraud and phishing emails from message trace or
    `EmailEvents` (and the AIR email cluster), clicks from `UrlClickEvents`, and the
    supplier's contact from the client's own records.
  - *Check:* every recipient on the list has a notification entry with a time. Anyone
    who clicked also gets a sign-in check. The supplier is reached through the contact
    on file, never by replying to the fraud thread.

Table and field names are confirmed against real data in phase 1.

## Settings before and after

The lab is only valid if the attack ran against a tenant as it comes, with no security
setting loosened to let it through, and if each hardening change is shown to stop the
step it targets. So the settings are recorded twice.

**Baseline (phase 1).** Before the attack, each setting that can change the story is
recorded with a screenshot. The "expected default" column comes from Microsoft's
documentation; the recorded value replaces it, and if it differs the story is adjusted
and the change goes into Design notes.

| Setting | Where | Expected default | Step it affects |
|---------|-------|------------------|-----------------|
| User consent to apps | Entra, Enterprise apps, Consent and permissions | Microsoft managed; mail-client policy lets users consent for eM Client | 3 |
| Admin consent requests | Entra, Enterprise apps | Off | 3 |
| Automatic external forwarding | Defender, Anti-spam, outbound policy | Automatic – System-controlled, which acts as Off in new tenants | 4 |
| Security defaults and MFA | Entra, Properties | On: every user registers MFA (no 14-day grace period), number matching in Authenticator; users are prompted when Microsoft judges it necessary, for example a new location | 2 |
| Authenticator prompt context | Entra, Authentication methods, Microsoft Authenticator | Location and app name: Microsoft managed, currently off | 2 |
| Report suspicious activity | Entra, Authentication methods, Settings | Microsoft managed, currently off | 2 |
| Conditional Access | Entra, Conditional Access | None | 2 |
| Email threat protection | Defender, Preset security policies | Built-in protection only (Safe Links and Safe Attachments) | 1 |
| Audit and `MailItemsAccessed` | Purview, Audit | On | Investigation (P3) |
| Microsoft 365 app connector | Defender, Settings, Cloud apps, App connectors (Microsoft 365 activities) | Not stated in the docs; recorded as found. The `CloudAppEvents` hunting table stays empty without it | Investigation (P1–P5) |
| AIR automation level and attack disruption | Defender, Settings | Remediation needs approval; disruption on | Investigation (P6) |

Why step 2 still works with MFA on: no setting lets the attacker skip MFA. The user is
talked into approving it, which is how attackers get past number matching today. That
is the gap the defaults leave, and the hardening and training below aim at it.

**Hardening (phase 5).** Each change says why it is there and which step it targets, and
the same step is run again against the hardened tenant. The re-test result goes next to
each row in the report; a step the change does not stop is reported as not stopped.

| Change | Before | After | Why | Re-test |
|--------|--------|-------|-----|---------|
| Restrict user consent | Users can consent for mail clients | User consent off; mail-client policy off; admin consent requests on | The grant in step 3 is what outlived the password reset (P1) | Add the mailbox to eM Client again as the finance user: it should end in an admin request, not a grant |
| Forwarding set explicitly | Automatic – System-controlled | Off – Forwarding is disabled | Expected to have blocked step 4's forward already, but Microsoft advises an explicit value because Automatic can differ by tenant (P2) | Recreate the forwarding rule: forwarded mail bounces with 5.7.520 |
| Alert on suspicious inbox rules | Default alert policies only | Check the built-in detections for suspicious inbox rules are on and reach the SOC | The hiding rule in step 4 is not stopped by any setting; it has to be seen | Recreate the hiding rule: an alert should be raised |
| Move from security defaults to Conditional Access | Security defaults | Microsoft's path for E5 tenants: security defaults off and, in the same change, CA policies for MFA for all users, MFA for admins and blocking legacy authentication; the break-glass account is excluded from every CA policy | Security defaults cannot be customised, and the location rule below needs CA. The tenant is never left without MFA | Sign in with the password only: MFA is still required, now shown as a CA result in the sign-in log |
| Authenticator prompt context and reporting | Prompt shows only the number | Location and app name shown in the prompt; report suspicious activity on | In step 2 the user approved a prompt with nothing showing it came from another country | Repeat the sign-in through the VPN: the prompt shows the foreign location, and the user reports it instead of approving |
| Conditional Access: location | Sign-in allowed from any country | Named location for Australia; sign-ins from other countries are blocked; a travel group can be excluded for a set period | The sign-in in step 2 came from another country | Sign in again through the VPN exit abroad: blocked, with the CA result in the sign-in log |
| Standard preset security policy | Built-in protection only | Standard preset policy for all users | Stricter phishing thresholds and Safe Links for the lures in step 1 | Send the same lures again and compare the verdicts |
| Bank-details call-back rule | No written rule | Any change to bank details is confirmed by calling the number on file | Step 5 is a process problem a setting cannot fix | Send the fraud email again: finance follows the call-back rule |
| Attack simulation training | None | One run copying the real lures | Users are part of detection (reporting) and prevention. Includes the step 2 lesson: IT never asks you to approve a prompt or type a number | Who clicked and who reported, recorded as numbers |

Not changed, with the reason: the EICAR attachment was blocked by the default protection,
and internal phishing from a real mailbox (step 5) still lands after hardening. Its
answers are detection, AIR and training, not a setting. Time-of-day sign-in limits are
not used: Conditional Access has no time condition, and finance staff work odd hours at
month end, so the cost is high for little gain.

## Phases

The E5 trial runs for about a month (25 licences), so
everything that does not need the tenant is done before it starts. I am both the
attacker and the investigator, so I know what ran. After phase 2 the randomiser's output
and my attacker run log are kept out of the investigation files, and are opened only to
compare once the investigation in phase 3 is written. Every finding has to stand on log
evidence.

| Phase | Work | Done when |
|-------|------|-----------|
| 0. Prepare (no tenant) | Attack run sheet for steps 1–5, including what to do if automatic attack disruption disables the account partway (stop, record it as a result, and decide whether to re-run the later steps); investigation checklist per problem (P1–P6); first KQL drafts with tables and fields commented; report and recovery templates; the noise list and the randomiser script; the fake IT call script for step 2; hypothesis log template; list of lab users and mailboxes; the two Outlook.com mailboxes, the link page and the VPN ready. | Every step has a planned evidence source, and the run sheet can be followed without the tenant in front of me |
| 1. Tenant baseline | Start the trial. Create the lab users: the finance user, two colleagues and a break-glass admin account. Set up PIM for my admin account (roles checked against Microsoft Learn first), then make its Global Administrator eligible. Record every setting in the baseline table (Settings before and after) with a screenshot. Send test traffic and check the tables and field names the KQL drafts rely on. The test traffic includes one inbox rule, one user consent and one mailbox read with eM Client, all on a lab account that is not the finance user; the eM Client grant is revoked afterwards and noted in the baseline. | Baseline table filled in with the recorded values and screenshots; field names confirmed or the drafts corrected; checks noted in Design notes |
| 2. Run the attack | Run the randomiser, then follow its schedule: the campaign (link and EICAR attachment), sign-in from a second network, consent grant, inbox rule, fraud and phishing emails, with the noise items mixed in. Colleagues report what they received. | All five steps and the chosen noise ran; the randomiser output and attacker run log are kept apart from the investigation |
| 3. Review automation, then investigate the gaps | Start from the first alert or user report and the AIR investigation it started. Check each AIR finding against the evidence and approve or reject each pending action, with the reason. Then investigate only what AIR did not cover: the OAuth grant, what was read (P3), the privilege check (P5), and anything it missed. Check and rule out each noise item met on the way. Log every hypothesis. Build the timeline. | Automation review, hypothesis log and walkthrough written; time to detect, AIR time, analyst time and time on dead ends recorded; then the randomiser output is opened and compared |
| 4. Contain and recover | The remaining containment in order, beyond what AIR did, then the re-test (P1). Restore hidden mail, write the funds procedure and the notification record. | Re-test shows every attacker foothold rejected; recovery record complete |
| 5. Harden and train | Make each change in the hardening table and run its re-test against the hardened tenant; one Attack simulation training run copying the real lures. | Every row in the hardening table has a re-test result, including any step it did not stop; simulation results recorded |
| 6. Report and publish | Post-incident report with the MITRE mapping, metrics and the admin comparison. Add a Results section with the real numbers; update the site page. | Report in the repo; README and site match the real run |

Wave 2, only if phase 6 is done and the trial still has time: the same story against an
admin account.

### Lab setup choices

The plan is a starting point; any of these can change once the lab is running.

- **The external mailboxes.** Two free Outlook.com mailboxes made for the lab. The
  attacker mailbox sends the step 1 campaign and is the target of the forwarding rule
  (step 4). The supplier mailbox plays the "supplier" (step 5) and sends the normal
  invoice noise. No real third party receives anything.
- **The phishing link.** It points to a harmless static page I host for free (for
  example GitHub Pages), with no sign-in form. The lab does not build a credential
  harvesting page; the password is taken as stolen, and the report says so. The click
  is still recorded by Safe Links.
- **The second network for step 2.** The attacker signs in through a VPN exit in another
  country.
- **The attacker's device.** A separate lab device, not my Mac, with the VPN only on
  it. Its details stay in the red team's brief until the report, as they would in a
  red vs blue exercise.
- **Red vs blue separation.** The run is a team-style exercise. The red team (2-attack)
  and the blue team (3-def) each get their own brief, kept outside the repo; the white
  cell (me and the mainline session) holds both and decides when a step is blocked.
  Blue starts from a user report or an alert, not from being told the attack is done.
- **Break-glass account.** One cloud-only Global Administrator, created in phase 1 and
  excluded from every Conditional Access policy, so a wrong policy in phase 5 cannot lock
  the tenant. It still uses MFA (a passkey on a hardware key, kept safe), since
  Microsoft requires MFA for the admin portals. It is not used in the story; its
  sign-ins are part of the P5 check. Microsoft recommends two or more; one is enough for a one-month lab, and the report
  states the gap.
- **My admin account has an E5 licence with Exchange Online turned off.** PIM needs
  Entra ID P2 for a user with eligible roles, so it cannot stay unlicensed; with the
  Exchange plan off it still has no mailbox, as the report recommends for admins.
- **My admin account uses PIM, not standing Global Administrator.** It is the account
  made at trial sign-up. Roles were checked against Microsoft Learn (table with links in
  [docs/lab-users.md](docs/lab-users.md)):
  - Active: Security Administrator (Defender settings, attack simulation, anti-spam,
    attack disruption, Conditional Access policies). AIR email approvals also need
    Search and Purge, given through a custom Email & collaboration role group;
    restoring Recoverable Items needs Mailbox Import Export, through a custom Exchange
    role group. Purview audit and content search come from Purview role groups, which
    PIM does not cover, so they stay standing.
  - Eligible in PIM, activated per task with a reason and a time limit: User
    Administrator, Exchange Administrator, Cloud Application Administrator (revoking
    the eM Client grant), Privileged Role Administrator (user consent settings),
    Conditional Access Administrator, Authentication Policy Administrator, and Global
    Administrator (the admin consent workflow needs it).
  - Order: baseline first, then the licence, PIM settings recorded, roles assigned, a
    break-glass sign-in tested, and only then is lab-admin's Global Administrator made
    eligible (done from break-glass), followed by one test activation.
- **One phone.** Authenticator for every lab user is on my phone. So the travel noise
  cannot be ruled out by "the user's own device"; it is told apart by account and
  sign-in device instead, and the report says so.

## Design notes

- Two inbox rules in step 4, not one. A new tenant blocks automatic external forwarding
  by default, and the attacker does not need it: eM Client already syncs the whole
  mailbox. The rule that matters in payment fraud is the one that hides the supplier's
  "did you really change your bank details?" reply. The bounced forward stays in the
  story as a step the defaults stopped.
- No security setting is loosened to make the attack work. Step 2 gets past MFA the way
  attackers do against number matching, by talking the user into approving it, so the
  tenant stays on its defaults and the investigation has to deal with a sign-in where
  MFA succeeded but the sign-in was still malicious.
- Evidence, not acted-out mistakes. Writing wrong turns into a story I already know
  would read as staged. The plan first said the randomiser would keep the timing and
  noise unknown to me; that cannot hold when I run every step, so the claim was dropped.
  The randomiser takes timing and noise out of my hands, and every step and noise item
  has to be proved or ruled out from the logs, with the hypothesis log showing each
  candidate and its evidence. Telling noise from attack is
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
- A break-glass account was added before any Conditional Access work. Phase 5 replaces
  security defaults with CA policies, including a country block; without an excluded
  emergency account, one wrong policy could lock me out of the trial tenant.
- Two external mailboxes, not one. If the supplier mailbox also sent the phishing and
  received the forward, the supplier would look like the attacker and the "normal
  invoice" noise could not be ruled out cleanly. The attacker gets its own mailbox.
- The attacker works from its own device, not my Mac. The finance user's baseline was
  made from my Mac, so an attack from the same machine would differ only by IP, and the
  "new device" evidence in step 2 would be lost.
- No credential harvesting page. A page that copies the Microsoft sign-in would be
  impersonation even in a lab. The link goes to a harmless page; the investigation
  still has the delivery, the click and the sign-in that follows.
- `MailItemsAccessed` may not show eM Client's sync. Microsoft documents Sync records
  only for desktop Outlook on Windows and Mac, and removes duplicate records within an
  hour, so eM Client may leave only per-message Bind records, or none. Phase 1 tests what
  it leaves. If there are no Sync records, P3 is answered as everything the app could
  reach while the grant was active, bounded in time by the app's token activity in the
  non-interactive sign-ins, and the report says so.
- The step 4 inbox rules are made in Outlook on the web from the attacker's session, not
  with PowerShell. A rule made from an admin PowerShell connection would be logged
  against the admin, and tying each rule to the session that made it is part of P2.
- My admin account works through PIM. Least privilege during the response is part of
  what the project shows: the report's admin comparison recommends PIM, and Essential
  Eight's "restrict administrative privileges" is one of the two strategies it maps.
  It also adds a real item to the P5 privilege check: my own role activations appear
  in the audit log in the incident window and have to be told apart from the attacker,
  by account, reason and time.
