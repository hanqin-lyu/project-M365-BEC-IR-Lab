# Investigation checklist

For phase 3 (review automation, then investigate the gaps). Written in phase 0 from the
README and Microsoft documentation only, without the run sheet or the randomiser output.

Rules while working through it:
- Every check is a hypothesis in [hypothesis-log.md](hypothesis-log.md), with its
  query or source, result, conclusion and time spent. Ruled-out ones stay in the log.
- Evidence comes from the tenant: portal screenshots, query results exported as CSV,
  audit exports. Never from memory of the run, the randomiser output or the attacker run
  log; those are opened only to compare, once the walkthrough is written.
- Before approving any action that deletes or changes something, save the evidence it
  touches (message IDs, rule parameters, grant details).
- Defang IPs, URLs and addresses in notes and the walkthrough.
- Queries are in [kql/](kql/). They are drafts until phase 1 confirms the fields.
- Advanced hunting keeps about 30 days. Export as you go.

## 0. Start

| Check | Where | Record |
|-------|-------|--------|
| First signal: alert or user report, whichever came first | Defender portal > Incidents & alerts; Actions & submissions > Submissions > User reported | Time, source, what it said. This is time zero for time to detect. |
| User reports | Submissions > User reported | Expected: the colleague who got the step 5 internal phishing reports it. The colleague who got the attachment should never see it (blocked); a report from them means it was delivered, which is a finding. |
| Incident it belongs to and the AIR investigation it started | Incident > Investigations tab; Email & collaboration > Investigations | Investigation IDs, start and end times, status |
| Incident window | From the first and last related events seen so far | Start and end; widen it if later evidence falls outside |
| Alerts in the window | [13-alerts-and-evidence.kql](kql/13-alerts-and-evidence.kql) | Each alert: time, product, entities |

## P6. Automation review (do this first)

Question: what did AIR (and attack disruption, if it fired) find, propose and do; which
pending actions do I approve or reject and why; what did it miss?

### Read the AIR investigation

For each investigation, in the investigation details page:

1. **Alert and trigger.** Which alert or user report started it, and when.
2. **Evidence.** For each email cluster, URL, file, user and mailbox: AIR's verdict, and
   whether the evidence agrees. Check a cluster against
   [11-campaign-scope.kql](kql/11-campaign-scope.kql) or Explorer: same recipients, same
   counts, same delivery locations? A cluster can mix clean and bad mail.
3. **Users and mailboxes.** What AIR says about the finance user's mailbox (forwarding,
   delegations, rules it saw) and about each colleague.
4. **Pending actions.** List each one with its type and target before deciding anything.
5. **Completed actions.** Anything that ran without approval (for example ZAP, or attack
   disruption on the user).
6. **Attack disruption.** If it fired: what it did to the account and when (Action center >
   History). If it disabled the account partway through, record it as a result.

Times to record: AIR start, AIR end, each pending action's creation time, my decision
time. Pending actions time out after one week, and an approval of the same cluster within
an hour is not processed twice ([Microsoft
Learn](https://learn.microsoft.com/en-us/defender-office-365/air-review-approve-pending-completed-actions)).

### Decide each pending action

Possible actions in Defender for Office 365 ([Microsoft
Learn](https://learn.microsoft.com/en-us/defender-xdr/m365d-remediation-actions)): soft
delete email or cluster, block URL (time of click), quarantine email or attachment, turn
off external mail forwarding; for users: disable user, reset password, confirm user as
compromised.

| Action | Approve when | Reject (or approve in part) when | Before approving |
|--------|--------------|----------------------------------|------------------|
| Soft delete email / cluster | Each message in it is confirmed malicious by verdict and content | The cluster holds legitimate mail (for example the supplier's normal invoices) or messages I still need to read | Export recipients and NetworkMessageIds; save one copy of each distinct message |
| Block URL | The URL is the lure from the campaign | The URL is a legitimate site that shares a domain with something the business uses | Note the URL (defanged) and which messages carried it |
| Quarantine email / attachment | Verdict confirmed (for the EICAR file, use the verdict Defender shows) | Verdict is wrong | Record verdict and detection method |
| Turn off external mail forwarding | Forwarding goes to an address outside the tenant and was set from the attacker's session (P2) | Forwarding is a business setup the user made from their own session | Export the rule parameters ([06-inbox-rules.kql](kql/06-inbox-rules.kql)) |
| Disable user / reset password / confirm compromised | Compromise is confirmed by sign-in and session evidence | The account is noise (for example the travelling colleague) | Note that a reset alone does not end it (P1) |

Each decision goes into the automation review table: action, target, AIR's reason, my
decision, my reason, time. A rejected action gets its evidence.

### What AIR does not cover (the gaps)

From the docs, these are not AIR remediation actions, so they are checked by hand unless
the real run shows otherwise:

- Revoking the app's consent grant (P1).
- Removing an inbox rule that hides mail without forwarding it (P2). "Turn off external
  mail forwarding" covers forwarding only.
- Scoping which mail was read (P3).
- The privilege check (P5).
- Mail sent by the user to an outside supplier (P4): outside the tenant, cannot be
  recalled; the supplier is told instead.
- Recovery outside the tenant (funds, people).

### Closes when

- Every AIR finding is marked agreed or disagreed, with evidence.
- Every pending action has a decision and a reason.
- The gap list is final and each gap is covered by P1–P5 below.
- Coverage metric: of the evidence items in the final timeline, which AIR found on its
  own and which needed me, with the time each took.

## P1. A password reset does not end the compromise

Question: which footholds survive a password reset, and does containment remove each?

| Check | Where | Closing evidence |
|-------|-------|------------------|
| The suspicious sign-in: country, IP, MFA result, device, app | [01](kql/01-signins-new-country.kql), [02](kql/02-signin-detail-for-ip.kql); Entra > Sign-in logs | Sign-in row with IP, country, MFA satisfied or not, device not known for the user |
| Consent grants from that session | [03](kql/03-consent-grants.kql); Entra > Enterprise apps > Audit logs (Consent to application); the app's Permissions page | Grant: app, scopes (for example `Mail.Read`, `Mail.Send`, `offline_access`), user or admin consent, IP |
| The app keeps getting tokens | [04](kql/04-app-token-activity.kql); Entra > Sign-in logs > Non-interactive | Token activity for that app over time, with IP |
| Other footholds | User's MFA methods (Entra > Users > Authentication methods); inbox rules (P2); mailbox forwarding and delegates ([12](kql/12-privilege-check.kql)) | Each listed against the phase 1 baseline |

Containment order (phase 4; commands go into notes, the owner runs them): revoke
sessions, reset the password, remove the inbox rules, revoke the app's consent grant.
Record the time of each.

Re-test (phase 4): each foothold tried again. Closes when each attempt shows as rejected:
sign-in failures with an error code in [02](kql/02-signin-detail-for-ip.kql) or
[04](kql/04-app-token-activity.kql), no new `MailItemsAccessed` from the app
([05](kql/05-mailitemsaccessed-by-app.kql)), no rule left. A foothold that still works is
reported as such.

## P2. Inbox rules

Question: which rules forward or hide mail, who made them from which session, how many
forwards were tried, and which replies were hidden?

| Check | Where | Closing evidence |
|-------|-------|------------------|
| Rules created or changed in the window | [06](kql/06-inbox-rules.kql); Purview Audit (New-InboxRule, Set-InboxRule, UpdateInboxRules); Exchange admin center or `Get-InboxRule` (read-only, owner runs) | Each rule: name, conditions, actions, time |
| Tie each rule to a session | Rule's `ClientIP` and `SessionId` against the suspicious sign-in and the app access ([15](kql/15-session-activity.kql)) | Same IP or session as the attacker; or the user's own session (noise) |
| Forward attempts and result | Message trace in Exchange admin center (sender = victim, recipient = forward target); [07](kql/07-forward-attempts.kql) as cross-check | Count of attempts, delivered vs failed, NDR code (expected 5.7.520 if the default blocked it; the real code is recorded) |
| Hidden replies | [08](kql/08-hidden-replies.kql) for the messages; Purview content search for their folder | Each matching message found, with folder. Same list feeds the mail recovery record. |

Closes when both rules are found and tied to a session, the forward count is final, and
every hidden message is accounted for.

## P3. Which mail was read

Question: what did the attacker access, as input to the client's notification decision?

| Check | Where | Closing evidence |
|-------|-------|------------------|
| `MailItemsAccessed` for the victim's mailbox, grouped by app ID, IP and session | [05](kql/05-mailitemsaccessed-by-app.kql) Part A; Purview Audit search, activity MailItemsAccessed | Which client apps and IPs read the mailbox; which are the user's own |
| Sync vs Bind for the attacker's app | Same records, `MailAccessType` | Sync: whole folders count as read. Bind: a message list. |
| Message list for the attacker's access | [05](kql/05-mailitemsaccessed-by-app.kql) Part B | InternetMessageIds with subject and sender, or the folder list for Sync |
| Mail sent from the account | [09](kql/09-mail-sent-by-user.kql) | Part of what the attacker did, not what was read; listed separately |

Known limit from the docs: Sync records are only made for desktop Outlook on Windows or
Mac, and audit records are de-duplicated within an hour
([Microsoft Learn](https://learn.microsoft.com/en-us/purview/audit-log-investigate-accounts)).
If eM Client leaves no Sync records, the report states that, and the scope falls back to
"everything the app could reach while the grant was active", with the app's token
activity ([04](kql/04-app-token-activity.kql)) as the time bounds.

Closes when the report can say what was accessed, from which app and IP, in which time
span, and the evidence for each statement. The notification decision itself is the
client's.

## P4. Mail from the real finance mailbox

Question: who received the fraud and internal phishing mail, who clicked, and who must be
warned before money moves?

| Check | Where | Closing evidence |
|-------|-------|------------------|
| Every message the victim's mailbox sent in the window | [09](kql/09-mail-sent-by-user.kql); Explorer (sender = victim) | List with recipient, subject, time, internal or external |
| Which were sent by the attacker | Part B of [09](kql/09-mail-sent-by-user.kql), [15](kql/15-session-activity.kql) | Sending session or IP matches the attacker |
| Clicks on links in them | [10](kql/10-clicks-on-mail.kql); Explorer URL clicks | Who clicked, allowed or blocked, click-through |
| Sign-in check for everyone who clicked | [01](kql/01-signins-new-country.kql), [02](kql/02-signin-detail-for-ip.kql) per user | No suspicious sign-in after the click, or a new finding |
| Removal of delivered internal phishing | AIR action or manual remediation; [14](kql/14-email-remediation-history.kql) | Each delivered copy removed, with time and who approved |
| External recipients (the supplier) | From the list above | Cannot be recalled; goes to the people list for notification through the contact on file |

Closes when every attacker-sent message has its recipients, clicks and removal status,
and the warn list is complete.

## P5. Privilege check

Question: did the attacker gain or use admin rights? Expected no; the answer comes from
the logs.

| Check | Where | Closing evidence |
|-------|-------|------------------|
| Role assignments in the window | [12](kql/12-privilege-check.kql) Part A; Entra > Roles and admins | No change, or the change with actor and IP |
| Admin consent and app-only permissions | [12](kql/12-privilege-check.kql), [03](kql/03-consent-grants.kql) | `ConsentContext.IsAdminConsent` false for every grant; no app role assignment |
| New credentials or owners on apps and service principals | [12](kql/12-privilege-check.kql) | None, or each with actor |
| Mail flow rules, connectors, mailbox forwarding, delegations | [12](kql/12-privilege-check.kql); Exchange admin center > Mail flow > Rules | No change in the window |
| Victim's role membership at the end | Entra > Users > victim > Assigned roles | No admin role |
| Break-glass sign-ins | [12](kql/12-privilege-check.kql) Part B | Listed; any sign-in is explained |

Closes when each row has a result with a screenshot or export.

## Noise: rule each one out

The README names five kinds. The randomiser decides which run and when. Each one is
proved or ruled out from the logs, not from what I remember running: any of them I meet
gets a hypothesis in the log and is closed with the evidence below.

| Noise | Looks like | Check | Closing evidence |
|-------|------------|-------|------------------|
| Colleague signs in through a VPN abroad | Second compromised account | [01](kql/01-signins-new-country.kql), [02](kql/02-signin-detail-for-ip.kql), [15](kql/15-session-activity.kql) for that user | Told apart by account and sign-in device: the sign-in is to the colleague's own account, from the colleague's known laptop (device ID); matches a planned trip; nothing suspicious after (no consent, rules, unusual sends). MFA approval does not tell them apart: every lab user's Authenticator is on one phone, and the report says so |
| Colleague creates a normal inbox rule | Second malicious rule | [06](kql/06-inbox-rules.kql) | Created from that user's own session and IP; moves newsletters to a folder; no forward or redirect |
| Colleague consents to a low-permission app | Second persistence app | [03](kql/03-consent-grants.kql), [05](kql/05-mailitemsaccessed-by-app.kql) with that app ID | Scope only `User.Read`; no `MailItemsAccessed` with that app ID |
| Supplier sends normal invoices before the attack | Every supplier email is fraud | [09](kql/09-mail-sent-by-user.kql), [08](kql/08-hidden-replies.kql), Explorer | Only one message asks to change bank details, and its session is the attacker's; the rest are routine |
| A user reports a clean email | Another phishing wave | Submissions > User reported; Explorer for that message | Clean verdict; no other recipient with a bad verdict; closed as a false report |

Something that looks like none of these and none of the attack goes in the log as an
open hypothesis until it is explained.

## Timeline and metrics

One timeline in UTC, each row with its source (portal page or query file) and who found
it (AIR or analyst). Recorded:

- Time to detect: first malicious event to first signal (alert or report).
- Report vs alert: which came first, and the gap.
- AIR time: investigation start to end.
- Analyst time: per problem, from the hypothesis log.
- Hypotheses tested, how many ruled out, time on dead ends.
- Automation coverage (P6).

After the walkthrough is written, the randomiser output and the attacker run log are
opened and compared with it.
