# Recovery record template

Template only. Filled in phase 4 from the real run; an empty row stays empty until a
real result exists. Times are UTC. Defang every indicator. Name people by lab role,
never by address.

One rule for every area: nothing the attacker wrote is used to check anything. Bank
details, phone numbers and names in the fraud email are evidence, not contacts.

Columns used in every table:

- **Item**: the thing being recovered.
- **Source**: where the information comes from (portal, table, record).
- **Check**: how the item is confirmed recovered.
- **Result**: what the check showed.
- **Who**: lab role or the client role that did it.
- **When**: UTC time it was done.

## 1. Funds

> No money moves in the lab, so this area is written as the procedure and the time it
> would start, not as a result. Say so in the Result column.

| Item | Source | Check | Result | Who | When |
|------|--------|-------|--------|-----|------|

> Expected items: when the fraud was confirmed; the bank-details request (from Explorer
> or `EmailEvents`: sent when, to whom, which details asked for); the accounts payable
> record for any payment after that time; the call to the supplier on the number on
> file; the call to the bank's fraud team; the ReportCyber report.

## 2. Mail

> Supplier replies the hiding rule moved or deleted, found and restored, and forward
> attempts counted. The forward count is the same number reported for P2.

| Item | Source | Check | Result | Who | When |
|------|--------|-------|--------|-----|------|

> Expected items: the rule's creation event and conditions (`CloudAppEvents`,
> `New-InboxRule`); each message that matched after the rule was created (message trace
> or `EmailEvents`); each restored item (Deleted Items or Recoverable Items, Purview
> content search); forward attempts to the external address, delivered or bounced.

## 3. Account

> The account back to the known-good baseline from phase 1, item by item, and the P1
> re-test showing each attacker foothold rejected.

| Item | Source | Check | Result | Who | When |
|------|--------|-------|--------|-----|------|

> Expected items: sessions and tokens; MFA methods; enterprise app consent grants;
> inbox rules; interactive and non-interactive sign-ins. Re-test attempts should show as
> failed sign-ins with the expected error code.

## 4. People

> Every recipient of the fraud and phishing emails, and the impersonated supplier, told
> what happened and what to ignore or check. Detail goes in the notification record;
> this table confirms the list is complete.

| Item | Source | Check | Result | Who | When |
|------|--------|-------|--------|-----|------|

> Expected items: the recipient list (message trace or `EmailEvents`, and the AIR email
> cluster); clicks (`UrlClickEvents`) and a sign-in check for each person who clicked;
> the supplier contact from the client's own records; a notification entry with a time
> for every recipient.

## Sign-off

> Who confirmed recovery is complete, when, and anything left open.
