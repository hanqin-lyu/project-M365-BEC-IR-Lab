# KQL drafts

First drafts for Advanced hunting in the Defender portal. One file per question.
**All are drafts.** Table and column names come from Microsoft Learn (links below), but
none has been run yet. Phase 1 (1-infra, test traffic) checks each one against real data
and corrects it; until then no query here has a known result.

How to use: set the `let` values at the top of each query before running it. They are
empty on purpose; no real address, IP or ID goes into this repo. Files with Part A and
Part B hold two queries separated by a blank line; put the cursor in one and run it on
its own (the editor splits queries on blank lines). Copy results out as
CSV or screenshots: Advanced hunting keeps about 30 days of data, about the length of
the trial.

## Files

| File | Question | Problem |
|------|----------|---------|
| [01-signins-new-country.kql](01-signins-new-country.kql) | Which sign-ins for lab users came from a country not seen for that user before? | Step 2, noise (travel) |
| [02-signin-detail-for-ip.kql](02-signin-detail-for-ip.kql) | What did every sign-in from one IP look like (MFA, app, device, result)? | Step 2, P1 re-test |
| [03-consent-grants.kql](03-consent-grants.kql) | Who consented to which app, with which permissions, from which IP? | P1, noise (low-permission app) |
| [04-app-token-activity.kql](04-app-token-activity.kql) | When and from where did a consented app get tokens for the user, before and after revocation? | P1 |
| [05-mailitemsaccessed-by-app.kql](05-mailitemsaccessed-by-app.kql) | Which mail did the user's mailbox give out, by client app and IP? | P3 |
| [06-inbox-rules.kql](06-inbox-rules.kql) | Which inbox rules were created or changed, by whom, from which session? | P2, noise (newsletter rule) |
| [07-forward-attempts.kql](07-forward-attempts.kql) | How many messages did the victim's mailbox try to send to external addresses, and what happened to them? | P2 |
| [08-hidden-replies.kql](08-hidden-replies.kql) | Which inbound messages from a sender ended up outside the Inbox after a rule was made? | P2, Recovery (mail) |
| [09-mail-sent-by-user.kql](09-mail-sent-by-user.kql) | What did the user's mailbox send in the window, to whom, from which IP? | P4, noise (supplier invoices) |
| [10-clicks-on-mail.kql](10-clicks-on-mail.kql) | Who clicked links in a given set of messages? | P4, step 1 |
| [11-campaign-scope.kql](11-campaign-scope.kql) | Who got the step 1 campaign, what verdict, where is each copy now? | Step 1 |
| [12-privilege-check.kql](12-privilege-check.kql) | Any role, admin consent, app credential, mail flow or mailbox forwarding change in the window? | P5 |
| [13-alerts-and-evidence.kql](13-alerts-and-evidence.kql) | Which alerts fired, when, and on which entities? | P6, timeline |
| [14-email-remediation-history.kql](14-email-remediation-history.kql) | Which post-delivery actions ran on mail (ZAP, AIR approvals, manual), and who approved them? | P6, P4 |
| [15-session-activity.kql](15-session-activity.kql) | Everything one IP or session did in cloud apps, in time order | P2, P1, timeline |

## Tables used and where they are documented

| Table | Doc | Note |
|-------|-----|------|
| `EntraIdSignInEvents` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-entraidsigninevents-table> | Replaced `AADSignInEventsBeta` on 2026-10-19. Needs Entra ID P2 (in E5). Holds interactive and non-interactive sign-ins. |
| `CloudAppEvents` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table> | Only filled if the Microsoft 365 app connector is on (Settings > Cloud apps > App connectors > Microsoft 365 activities). Phase 1 must check this. |
| `EmailEvents` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailevents-table> | |
| `EmailUrlInfo` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailurlinfo-table> | |
| `EmailAttachmentInfo` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailattachmentinfo-table> | |
| `EmailPostDeliveryEvents` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailpostdeliveryevents-table> | `ActionType`: Manual remediation (includes approved AIR actions), Phish ZAP, Malware ZAP |
| `UrlClickEvents` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-urlclickevents-table> | Safe Links clicks only |
| `AlertInfo`, `AlertEvidence` | <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-alertinfo-table>, <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-alertevidence-table> | Join on `AlertId` |

Audit record fields inside `CloudAppEvents.RawEventData` follow the Purview audit
record (AuditData):
- Exchange audit properties (`Parameters`, `SessionId`, `ClientIP`, `ClientInfoString`,
  `ClientAppId`, `Folders`, `OperationCount`, `MailboxOwnerUPN`):
  <https://learn.microsoft.com/en-us/purview/audit-log-exchange-properties>
- `MailItemsAccessed` (Sync vs Bind, `MailAccessType`, deduplication):
  <https://learn.microsoft.com/en-us/purview/audit-log-investigate-accounts>
- Sample `MailItemsAccessed` query on `CloudAppEvents` (`RawEventData.Folders`,
  `FolderItems`, `InternetMessageId`):
  <https://learn.microsoft.com/en-us/defender-cloud-apps/ops-guide/ops-guide-ad-hoc>
- Entra operation names in the unified audit log end with a full stop (for example
  `Add member to role.`, `Add service principal credentials.`):
  <https://learn.microsoft.com/en-us/purview/audit-log-activities>,
  same ops guide as above
- Entra audit activity names for consent (`Consent to application`, `Add delegated
  permission grant`, `Add app role assignment to the service principal`):
  <https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/app-perms-audit-logs>
- `ConsentContext.IsAdminConsent` and `ConsentAction.Permissions` in the consent event:
  <https://learn.microsoft.com/en-us/entra/architecture/security-operations-applications>,
  <https://learn.microsoft.com/en-us/security/zero-trust/security-operations-playbook-compromised-malicious-app>

## Not confirmed from docs (check first in phase 1)

1. **`ActionType` strings in `CloudAppEvents` for Entra events.** Confirmed for consent
   (phase 1, one user consent to eM Client): `Consent to application.` with the full
   stop. `OAuthAppId` is filled; `IPAddress` is empty. Role and PIM events: not seen in
   `CloudAppEvents` on the test day yet (see 12).
2. **`RawEventData` mirrors AuditData.** The `MailItemsAccessed` sample relies on it; the
   inbox-rule fields (`Parameters`, `SessionId`, `ClientIP`) are assumed to follow the
   same shape.
3. **Where `MailAccessType` (Sync/Bind) sits in `RawEventData`.** Docs say it is in
   `OperationProperties`; the exact shape there is not documented.
4. **The app ID in `MailItemsAccessed`.** `ClientAppId` is in the doc's sample record.
   `AppId` is not shown. `CloudAppEvents.OAuthAppId` exists as a column but the docs do
   not say it is filled for `MailItemsAccessed`. Query 05 returns all three.
5. **Sync records for eM Client.** Docs say Sync is recorded only for desktop Outlook on
   Windows or Mac. eM Client may leave only Bind records, or neither. This decides how P3
   can be answered (see checklist, P3).
6. **`EntraIdSignInEvents.LogonType` values.** Confirmed in phase 1: a JSON array
   string, `["interactiveUser"]` or `["nonInteractiveUser"]` (see 02).
7. **`EntraIdSignInEvents.ApplicationId` for eM Client.** Confirmed in phase 1: the token
   refreshes carry eM Client's own app ID (`e9a7fea1-1cc0-4cd9-a31b-9137ca5deedd`), with
   Microsoft Graph as the resource (see 02).
8. **Bounced forwards in `EmailEvents`.** Whether a forward blocked by the outbound
   policy (NDR 5.7.520) shows up in `EmailEvents` and with which `DeliveryAction`.
   Message trace is the main source; query 07 is a cross-check.
9. **User-reported messages.** No Advanced hunting table found in the docs; the
   Submissions page (User reported tab) is the source.
10. **`Set-InboxRule`, `Remove-InboxRule`, `UpdateInboxRules` as `ActionType`.** Names
   are confirmed as audit operations; their appearance in `CloudAppEvents` is not.
