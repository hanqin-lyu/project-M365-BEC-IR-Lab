# Phase 1: test traffic and field checks

The owner's run sheet for the last item of phase 1 (README, Plan, phase 1): send a
little traffic, run each KQL draft in [investigation/kql](../investigation/kql/) once,
and confirm or correct the tables and fields it relies on. The owner does every tenant
step; 1-infra corrects the drafts from what the owner reports.

Rules for this run:

- **Only `colleague-a` and the external lab mailboxes.** Never `finance-user`: its
  history must stay clean for the attack, and query 01 uses it as the baseline.
- **No EICAR, no forwarding rule, no phishing lure.** Those are attack steps; trying them
  now would test the controls early and put alerts in the baseline.
- **Results stay out of the repo.** They show real addresses and IPs. Report back only
  what the check column asks: a column present or not, empty or filled, the value
  *type* or the fixed strings (for example a `LogonType` or `ActionType` value).

## T0. Before any traffic (read first)

| Item | Where | Record |
|------|-------|--------|
| T0a. Microsoft 365 app connector | Defender portal, Settings, Cloud apps, App connectors | Is Microsoft 365 listed, and its status. `CloudAppEvents` stays empty without it, and the "Microsoft 365 activities" component must be ticked [1] |
| T0b. Mailbox auditing | Exchange Online PowerShell, read-only: `Get-OrganizationConfig \| Format-List AuditDisabled` | Expected `False` (mailbox audit on). The connector needs it for Exchange activity [2] |

If T0a shows Microsoft 365 is not connected: connecting it is the second exception to
"look, do not change", like audit (B9). It sends logs to Defender; it loosens no
control. Screenshot before, connect (Settings, Cloud apps, App connectors, Connect an
app, Microsoft 365, keep all components ticked [2]), screenshot after, note the time.
Security Administrator should be enough; if the page refuses, activate Cloud
Application Administrator in PIM. This goes into Design notes.

## T1 to T6. The traffic (one sitting, then wait a day)

No need to note times: the tenant is quiet, so each query uses the whole test day as
its window and finds the rows by subject (`Lab test T…`) or user. "External" means `supplier-mbx`, the Outlook.com lab
mailbox from [lab-users.md](lab-users.md) (phase 0 checklist, item 2); create it first
if it does not exist yet. Never `attacker-mbx`: its first mail to the tenant should be
the step 1 campaign, not a test.

| Item | Do | Feeds |
|------|----|-------|
| T1. Mail in | External sends `colleague-a` one mail with a link to a harmless public page and a small `.txt` attachment. `colleague-a` opens it in Outlook on the web and clicks the link | `EmailEvents`, `EmailUrlInfo`, `EmailAttachmentInfo`, `UrlClickEvents` (10, 11) |
| T2. Mail out | `colleague-a` sends one mail to `colleague-b` (internal) and one to External (outbound) | `EmailEvents` direction values (07, 09) |
| T3. Inbox rule | `colleague-a`, Outlook on the web, Settings, Mail, Rules: one rule, from External, move to a new folder "Lab test". No forwarding. Then External sends one more mail, which the rule should move | `New-InboxRule` in `CloudAppEvents` (06); where the moved mail shows (08) |
| T4. User consent with eM Client | On the Mac, install eM Client, add `colleague-a`'s account, accept the consent prompt. Screenshot the prompt (the permissions it lists) | Consent events (03), the app's tokens (04) |
| T5. Mailbox read with eM Client | Let eM Client sync the mailbox, then open two or three mails in it | `MailItemsAccessed` (05), session view (15) |
| T6. Send with eM Client | Send one mail from eM Client to `colleague-b` | `Send` audit record and its session (09 Part B) |

Already in the logs, no traffic needed: today's PIM and role changes, the Purview role
sync and the `break-glass` sign-in (12); every lab user's sign-ins (01, 02).

**Then wait.** Mail tables fill in minutes; audit-based rows in `CloudAppEvents` can
take hours, and if the connector was just connected, longer [2]. Run the queries the
next day.

**After the queries, revoke the eM Client grant** (README: revoked afterwards and noted
in the baseline). Activate Cloud Application Administrator in PIM, then Entra admin
center, Enterprise apps, eM Client: note what Permissions shows, then delete the
enterprise app. Note how the activation went (a second PIM7 data point).
Afterwards check A2 for `colleague-a`: app grants empty again.

## Field checks

For each query: set the `let` values (the window is the test day, the user is
`colleague-a`), run it, and report the check. "Unknown n" points to the numbered list
"Not confirmed from docs" in [investigation/kql/README.md](../investigation/kql/README.md).

| Query | Run with | Check and report |
|-------|----------|------------------|
| 01 new country | `BaselineStart` a week back, window = test day | Runs without error. Every projected column exists |
| 02 sign-in detail | `SuspectUpn` = `colleague-a` | The `LogonType` values seen, and which one marks the eM Client token refresh (unknown 6). `AuthenticationProcessingDetails` filled or empty |
| 03 consent | Window = test day | The exact `ActionType` strings (unknown 1). Which `ModifiedProperties` names appear (`ConsentAction.Permissions`, `ConsentContext.IsAdminConsent`, others). `OAuthAppId` filled or empty |
| 04 app tokens | `VictimUpn` = `colleague-a`, `AppId` empty | Does eM Client show its own `Application` / `ApplicationId`, or only the resource (unknown 7) |
| 05 mail read, Part A | Window = test day | Any rows at all. `ClientAppId`, `AppIdRaw`, `OAuthAppId`: which are filled (unknown 4). `OpPropsSample`: does it hold `MailAccessType`, Sync or Bind (unknown 3, 5). This decides how P3 can be answered |
| 05 mail read, Part B | `SuspectAppId` from Part A | `Folders[].FolderItems[].InternetMessageId` present (unknown 2), and does it join to `EmailEvents` |
| 06 inbox rules | Window = test day | `ActionType` is `New-InboxRule`. `Params` holds `From` and `MoveToFolder` (unknown 2, 10). `SessionId` and `ClientIP` filled |
| 07 forward attempts | `VictimUpn` = `colleague-a`, no `ExternalTarget` | The T2 outbound mail shows with `EmailDirection` "Outbound". Unknown 8 (a bounced forward) cannot be tested without a forwarding rule; it stays open for phase 2 |
| 08 hidden replies | `RuleSender` = External, `RuleCreatedAt` = the rule's time from 06 | For the second T3 mail: what `DeliveryLocation` and `LatestDeliveryLocation` say, compared with the folder it is really in |
| 09 mail sent | `colleague-a`, test day | Part A: T2 and T6 mails present. Part B: does a `Send` record reach `CloudAppEvents` for the eM Client mail, and which field holds its `InternetMessageId` |
| 10 clicks | Set to the T1 message | The T1 click shows, with `ActionType` and `IsClickedThrough`. If no row: is Safe Links on for this user (built-in protection, B8) |
| 11 campaign scope | Set to the T1 message | Runs; the attachment row and URL row join. Threat columns empty, as expected for clean mail |
| 12 privilege check | Window = today (2026-11-30) | Part A: today's PIM, role and Purview sync events show, with which `ActionType` strings. Part B: the `break-glass` sign-in shows |
| 13 alerts | Window = test day | Runs. Rows or none; if rows, which alert and why (it may be noise to note) |
| 14 remediation | Window = test day | Runs. Expected no rows |
| 15 session | The `SessionId` or IP from 06 | The rule creation, the eM Client reads and sends appear in time order. Does `ClientIP` carry a port suffix |

Anything the check shows to be wrong: tell 1-infra the column or string that is there
instead. 1-infra corrects the draft, marks the unknown as confirmed or not, and the
change goes into Design notes.

## Sources

1. CloudAppEvents table: prerequisites (Microsoft 365 activities in the app connector).
   <https://learn.microsoft.com/defender-xdr/advanced-hunting-cloudappevents-table>
2. Connect Microsoft 365 to Defender for Cloud Apps: prerequisites (audit, mailbox
   audit), components, and log delay.
   <https://learn.microsoft.com/defender-cloud-apps/protect-office-365>
