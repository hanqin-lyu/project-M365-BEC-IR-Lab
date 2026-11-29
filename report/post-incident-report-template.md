# Post-incident report template

Template only. Each section has a heading and one line of guidance. Fill it from the real
run in phase 6; leave a section out rather than guess. Times are UTC. Defang every
indicator (`203[.]0[.]113[.]10`, `hxxps://`, `user[@]example[.]com`). Name people by
lab role (finance user, Colleague A, Colleague B, supplier contact), never by address.

## Header

> A short table: client (fictional), case ID, Defender incident number, affected
> account (by role), attack date, response date, status and verdict.

> One note under the table: the client and case are fictional, and every time, alert,
> query result and screenshot comes from a real run in the lab tenant.

## 1. Executive summary

> For a non-technical reader, in one or two paragraphs: what happened, what the attacker
> got, whether money moved, what was done, and what is still open. End with the severity
> and the top three recommendations.

## 2. Method

> How the lab was run, so the reader can judge the evidence.

### 2.1 Environment and baseline

> One E5 trial tenant on Microsoft's defaults, no setting loosened; link the recorded
> baseline table and state any default that differed from the plan.

### 2.2 Planted noise and unknown timing

> State that benign noise was planted on purpose, that a randomiser chose the attack
> timing and the noise items, and that its output stayed sealed until the walkthrough was
> written.

### 2.3 What was simulated, not performed

> List what the lab stands in for: the password is taken as stolen (no harvesting page),
> the MFA approval stands in for a fake IT call, no payment is made, no real third party
> is contacted.

### 2.4 Evidence sources

> The portals and tables actually used (Defender XDR, Entra, Purview Audit, message
> trace), and that no Graph activity logs were collected.

## 3. Timeline

> One table, Time (UTC) | Event | Source | Found by (AIR, attack disruption, user report
> or analyst), from first email to last re-test. Every row has evidence.

## 4. Automation review (P6)

> What AIR and attack disruption found, proposed and did, checked against the evidence.

### 4.1 What automation found

> Each AIR finding and whether the evidence confirms it.

### 4.2 Actions proposed and decisions

> Table, Action | Proposed by | Approved or rejected | Reason | Time.

### 4.3 What automation missed

> Each gap the analyst had to work, with the problem (P1–P5) it belongs to.

### 4.4 Metric

> Automation coverage: of the evidence in the final timeline, how much AIR found and how
> much needed an analyst, with the time each took.

## 5. Findings

> One subsection per problem. Each states the finding, the evidence (table, query or
> screenshot, linked) and the metric from the real run.

### 5.1 P1: a password reset does not end the compromise

> The footholds that outlived the reset (app grant, inbox rules, issued tokens) and
> the re-test result for each.

### 5.2 P2: inbox rules

> Both rules, the session that created each, forward attempts counted (delivered or
> bounced) and the hidden replies found.

### 5.3 P3: what was read

> Summary only; the detail is in section 6.

### 5.4 P4: trusted internal mail

> Every fraud and internal phishing email traced to its recipients and clicks, what
> was removed, and who had to be warned before money moved.

### 5.5 P5: privilege check

> Role assignments, admin consent, new app credentials, mail flow rule changes and
> break-glass sign-ins in the incident window, and what was found.

### 5.6 P6: automation

> Summary only; the detail is in section 4.

### 5.7 Noise ruled out and investigation metrics

> Each noise item met and the evidence that ruled it out; hypotheses tested, how many
> were ruled out, time on dead ends, time to detect, AIR time and analyst time.

### 5.8 Campaign scope (step 1)

> Who received the lures, the verdict and delivery for each message, and what zero-hour
> auto purge removed. Report the verdict Defender actually showed for the EICAR file.

### 5.9 Detection source

> Whether a user report or an automatic alert came first, and how long each took.

## 6. What was read and notification input (P3)

> Input to the client's decision, not the decision itself.

### 6.1 Mail accessed

> From Purview Audit `MailItemsAccessed`: which folders and items, by which app or
> session, and in what time range. State what the logs cannot show.

### 6.2 Personal information involved

> Whether the accessed mail held personal information (for example bank details,
> identity documents, health or HR content), by category, without reproducing it.

### 6.3 Notification input

> The facts the client needs to assess the incident under Australia's Notifiable Data
> Breaches scheme, who in the client owns that decision, and when the input was handed
> over. Link the notification record.

## 7. Containment

> Table, Order | Action | Done by (AIR or analyst) | Time | Evidence, in the order run:
> revoke sessions, reset the password, remove the inbox rules, revoke the app's consent
> grant, and any other step.

## 8. Recovery

> Summary per area (funds, mail, account, people); link the recovery record for the
> detail.

## 9. Hardening and re-test results

> One table from the README hardening list: Change | Before | After | Step it targets |
> Re-test result. A step the change did not stop is reported as not stopped.

### 9.1 Not changed, and why

> Steps no setting answers (for example internal phishing from a real mailbox) and the
> controls that answer them instead.

### 9.2 Attack simulation training

> Clicks, credentials entered, reports and time to first report from the one simulation
> run.

## 10. MITRE ATT&CK mapping

> Table, Tactic | Technique | Observed (with evidence). Only techniques the evidence
> shows; note any planned technique not observed.

## 11. Essential Eight

> Two strategies only, multi-factor authentication and restricting administrative
> privileges: what the tenant had, what this incident showed, and the maturity gap.
> State that the other strategies are not assessed.

## 12. Standard vs admin account

> How the attack, the response and the hardening would differ had the victim been an
> admin. Standard: user consent limits, external forwarding blocked, call-back checks.
> Admin: separate admin accounts without a mailbox, PIM, phishing-resistant MFA, and a
> tenant-takeover response. Mark this section as analysis, not a run.

## 13. Recommendations

> Numbered, most important first, each tied to a finding and marked done in the lab or
> for the client to do (for example the bank-details call-back rule).

## 14. Limits

> What the lab cannot show: a handful of test users, one trial tenant, no real payment,
> no real third party, the attacker and investigator being the same person, and any
> data source that was missing.

## Appendix

> Links to the automation review, the walkthrough and hypothesis log, the containment
> and hardening record, the recovery record, the notification record, the KQL queries
> and the baseline screenshots.

### Indicators

> Table, Type | Value (defanged) | Note: sign-in IPs, app ID of the mail client, sender
> addresses, URLs and rule names seen in the real run.
