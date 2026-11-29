# Lab users and mailboxes

Every account, mailbox and outside resource the lab uses, by role name. Plan choices,
not results: the values recorded in phase 1 replace them, and any difference goes into
the README's Design notes.

Real values (sign-in names, the tenant's `onmicrosoft.com` name, Outlook.com addresses,
the link page URL, passwords, the VPN exit IP) live only in the owner's password
manager. They never go into this repo, a note or a screenshot that is not redacted.

## Tenant accounts

All are cloud-only users in the trial's `onmicrosoft.com` domain. No custom domain is
added. The trial includes 25 licences for one month [1]; the lab uses three.

| Role name | Role in the story | Licence | Admin roles | MFA method | Created in | CA exclusions (phase 5) |
|-----------|-------------------|---------|-------------|------------|------------|-------------------------|
| `finance-user` | The victim. Gets the phishing link (step 1), approves the MFA prompt (step 2), mailbox synced by eM Client (step 3), inbox rules (step 4), sends the fraud and internal phishing (step 5) | Microsoft 365 E5 (trial) | None | Microsoft Authenticator, number matching (security defaults [3]) | Phase 1 | None |
| `colleague-a` | Gets the EICAR attachment version of step 1, which is expected to be blocked; reports it only if it is delivered. Takes part in noise items | Microsoft 365 E5 (trial) | None | Microsoft Authenticator | Phase 1 | None |
| `colleague-b` | Gets the internal phishing in step 5 and reports it. Takes part in noise items | Microsoft 365 E5 (trial) | None | Microsoft Authenticator | Phase 1 | None |
| `lab-admin` | The owner's admin account: the account made at trial sign-up. Reviews AIR, investigates, contains, hardens. Not part of the attack | None (see below) | Global Administrator (given at sign-up) | Microsoft Authenticator | Phase 1, at trial sign-up | None: covered by "MFA for admins" |
| `break-glass` | Emergency access only. Not used in the story; its sign-ins are part of the P5 check | None | Global Administrator, permanent | Passkey (FIDO2) (see below) | Phase 1, first account made after sign-up | Excluded from every CA policy |

Which colleague does which noise item (travel sign-in, newsletter rule, low-permission
app consent, false report) is picked by 2-attack's randomiser, not here.

### Choices made here

- **`lab-admin` has no licence, so no mailbox.** The report recommends admin accounts
  without a mailbox, and the Defender, Entra and Purview portals are reached through
  the admin role. Microsoft's Defender lab guide assigns an E5 licence to the admin [5];
  if a portal or feature refuses without one in phase 1, assign it and note it in Design
  notes.
- **One break-glass account, not two.** Microsoft recommends two or more [2]. One is
  enough for this lab: its only job is to undo a wrong CA policy in phase 5, inside a
  one-month trial with one admin. The report states the gap.
- **Break-glass MFA.** Every account that signs in to the admin portals must do MFA
  (mandatory MFA), and Microsoft recommends a passkey (FIDO2) or certificate-based
  authentication for emergency accounts, a different method from the normal admin [2].
  Plan: a passkey on a hardware security key if the owner has one; if not, a passkey in
  Microsoft Authenticator. Security defaults make every user register Authenticator on
  first sign-in [3], so the break-glass account may first be asked to do that; record
  what the sign-in actually asks for. Its password is long, random and stored in the
  password manager.
- **One phone.** The owner's phone runs Authenticator for `finance-user`, both
  colleagues and `lab-admin`. Authenticator holds several work accounts. The limit this
  brings: in the travel noise item, "the colleague's own registered device" is the same
  phone as the victim's, so the investigation tells them apart by the account and the
  sign-in device, not the Authenticator device. The report says so.
- **Mail from `onmicrosoft.com`.** Microsoft limits sending from `onmicrosoft.com`
  domains to about 100 external recipients per 24 hours [4]. The lab sends a handful of
  external messages (step 4 forward, step 5 supplier mail), well under it.

## Outside the tenant (lab only)

| Item | Role name | Used for, by step |
|------|-----------|-------------------|
| Attacker mailbox (Outlook.com, free) | `attacker-mbx` | Step 1: sends the campaign (link to `finance-user`, EICAR to `colleague-a`). Step 4: target of the forwarding rule; the forward is expected to bounce |
| Supplier mailbox (Outlook.com, free) | `supplier-mbx` | Noise: sends normal invoice emails to `finance-user` before the attack. Step 5: receives the bank-details change request; its reply is hidden by the step 4 rule. Recovery: the "supplier" told what happened |
| Harmless link page | `link-page` | Step 1: target of the phishing link; Safe Links records the click. Static page, no sign-in form, hosted free (for example GitHub Pages) |
| VPN exit abroad | `vpn-exit` | Step 2: sign-in as `finance-user` from another country. Step 3: eM Client syncs the mailbox through it. Phase 5: the location re-test. One exit country, fixed for the whole run |
| Owner's phone with Authenticator | `test-phone` | Step 2: the MFA approval standing in for the fake IT call. Daily MFA for the lab users. Phase 5: the prompt context re-test |
| eM Client on the owner's computer | `mail-client` | Step 3: the legitimate mail client granted mailbox access. P1 re-test: should fail after the grant is revoked. Used only through `vpn-exit` |

None of these is a real person's or organisation's account. Neither mailbox is used for
anything but the lab, and both are closed when the trial ends.

## Owner checklist: phase 0 prep (todo item)

Do these before the trial starts. Put every real value in the password manager only.

1. Create `attacker-mbx`: a new free Outlook.com account, used for nothing else. Turn
   on MFA for it.
2. Create `supplier-mbx` the same way, with a different name. Turn on MFA.
3. Publish `link-page`: one static page, plain text, no form, no script, no Microsoft
   branding. Check the URL opens.
4. Check the VPN: pick one exit country outside Australia and check the public IP
   changes when connected. Keep that country for steps 2, 3 and the phase 5 re-test.
5. Install Microsoft Authenticator on `test-phone` (no accounts yet).
6. Install eM Client on the computer you will use as the attacker. Do not add any
   account yet.
7. If you have a hardware security key, keep it for `break-glass`.
8. Tell the mainline it is done (no values, just "done").

## Owner checklist: phase 1 account setup (in order)

Only after the owner says phase 1 starts. The owner does every step; Claude runs
nothing against the tenant.

1. **Start the E5 trial** from a private browser window, not signed in to any other
   Microsoft account. The sign-in name you choose becomes `lab-admin`. Save it and the
   tenant name in the password manager.
2. **If a card was asked for, turn off recurring billing now**: Microsoft 365 admin
   center, Billing, Your products, the E5 trial, Edit recurring billing, Off [6]. Take a
   screenshot. The trial then ends without a charge [1].
3. **Register MFA for `lab-admin`** when security defaults ask (Authenticator on
   `test-phone`).
4. **Create `break-glass` first.** Admin center, Users, Add a user: cloud-only, in the
   `onmicrosoft.com` domain, a long random password, no licence. Assign Global
   Administrator. Sign in once in a private window and register its MFA (passkey; see
   above). Confirm it can open the Entra admin center. Sign out.
5. **Create `finance-user`, `colleague-a`, `colleague-b`.** No admin roles, one E5
   licence each. Sign in as each once, in a private window, and register Authenticator
   on `test-phone`.
6. **Leave every other setting as it is.** Do not change security defaults, consent,
   forwarding or Defender policies here; the baseline table is recorded next, from the
   untouched tenant.
7. **Check the licence count** (3 of 25 assigned) and note the trial end date in the
   password manager.
8. Tell 1-infra it is done; the baseline settings table comes next.

## Sources

1. Microsoft Learn, *Try or buy a Microsoft 365 for business subscription*: all trials
   include 25 licences; turning off recurring billing lets the trial expire without a
   charge. <https://learn.microsoft.com/microsoft-365/commerce/try-or-buy-microsoft-365>
2. Microsoft Learn, *Manage emergency access accounts in Microsoft Entra ID*: two or
   more cloud-only accounts on `*.onmicrosoft.com`, passkey (FIDO2) or CBA to meet
   mandatory MFA, a method different from the normal admin's, excluded from CA
   policies that block or restrict sign-in.
   <https://learn.microsoft.com/entra/identity/role-based-access-control/security-emergency-access>
3. Microsoft Learn, *Security defaults in Microsoft Entra ID*: every user registers
   Microsoft Authenticator (notifications), no 14-day grace period since 29 July 2024,
   number matching. <https://learn.microsoft.com/entra/fundamentals/security-defaults>
4. Microsoft Learn, *Add or replace a onmicrosoft.com fallback domain*: from
   15 October 2025, sending from `onmicrosoft.com` may be limited to 100 external
   recipients per 24 hours.
   <https://learn.microsoft.com/microsoft-365/admin/setup/add-or-replace-your-onmicrosoftcom-domain>
5. Microsoft Learn, *Set up your Microsoft Defender XDR trial in a lab environment*:
   25 licences for a month; assigns the E5 licence to the admin account.
   <https://learn.microsoft.com/defender-xdr/setup-m365deval>
6. Microsoft Learn, *Manage recurring billing in the Microsoft 365 admin center*.
   <https://learn.microsoft.com/microsoft-365/commerce/subscriptions/renew-your-subscription>
