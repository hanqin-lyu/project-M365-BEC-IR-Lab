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
| `lab-admin` | The owner's admin account: the account made at trial sign-up. Reviews AIR, investigates, contains, hardens. Not part of the attack | Microsoft 365 E5 (trial), Exchange Online plan turned off, so no mailbox (see below) | Security Administrator, active. Every other role eligible in PIM, Global Administrator included from the end of phase 1 (see "`lab-admin` roles") | Microsoft Authenticator | Phase 1, at trial sign-up | None: covered by "MFA for admins" |
| `break-glass` | Emergency access only. Not used in the story; its sign-ins are part of the P5 check | None | Global Administrator, permanent | Passkey (FIDO2) (see below) | Phase 1, first account made after sign-up | Excluded from every CA policy |

Which colleague does which noise item (travel sign-in, newsletter rule, low-permission
app consent, false report) is picked by 2-attack's randomiser, not here.

### Choices made here

- **`lab-admin` gets an E5 licence with the Exchange Online plan off.** Every user
  with an eligible PIM assignment must be covered by an Entra ID P2 licence [8], and
  E5 includes P2. Turning off the Exchange Online service plan on that licence keeps
  the account without a mailbox, as the report recommends for admins. Microsoft's
  Defender lab guide also licenses the admin [5].
- **`lab-admin` uses PIM (owner's decision).** Security Administrator stays active,
  because most of the lab's daily work needs it. Every other role is eligible and is
  activated per task, with a reason and the shortest time that fits. Global
  Administrator becomes eligible only at the end of phase 1, after a break-glass
  sign-in has been tested. `break-glass` stays permanent Global Administrator, so the
  tenant always keeps one active Global Administrator. The PIM role settings are left
  at their defaults and recorded ([phase1-baseline.md](phase1-baseline.md), PIM rows).

### `lab-admin` roles

Least-privilege role for each lab job, from Microsoft Learn. "Active" roles are always
on; "eligible" roles are activated in PIM when the job comes up.

| Job | Role | How held | Source |
|-----|------|----------|--------|
| Defender settings, AIR settings, attack simulation, anti-spam and outbound policies, attack disruption settings and exclusions | Security Administrator | Active | [9] [10] [11] [12] |
| Revoke sessions of `finance-user` (a non-admin) | Security Administrator (least: Helpdesk Administrator) | Active | [13] |
| Create CA policies and named locations | Security Administrator (least: Conditional Access Administrator) | Active | [13] |
| Approve AIR email actions | Security Administrator **plus** the Search and Purge role, which by default is only in the Organization Management and Data Investigator role groups | Active, plus a custom Email & collaboration role group with Search and Purge only | [9] |
| Audit search | Security Administrator role group in Purview, which holds the Audit Logs roles; check that Audit search opens as `lab-admin` | Active | [14] |
| Content search | eDiscovery Manager role group (Purview) | Member, standing (Purview role groups are not PIM roles) | [15] |
| Create users, assign licences, reset passwords of non-admins | User Administrator (least: License Administrator for licences, Password Administrator for passwords) | Eligible | [13] |
| Remove inbox rules and mailbox forwarding | Exchange Administrator | Eligible | [16] |
| Restore deleted mail (`Restore-RecoverableItems`) | Mailbox Import Export role, which no role group has by default | Custom Exchange role group with that role only, made in phase 1 | [16] |
| Revoke the eM Client grant | Cloud Application Administrator | Eligible | [17] |
| Change user consent settings | Privileged Role Administrator | Eligible | [18] |
| Turn on the admin consent workflow | Global Administrator | Eligible | [19] |
| Turn off security defaults | Conditional Access Administrator | Eligible | [20] |
| Authenticator prompt context, report suspicious activity | Authentication Policy Administrator | Eligible | [13] |
| PIM role assignments and role settings | Privileged Role Administrator | Eligible | [8] [13] |
| Anything the roles above cannot do | Global Administrator | Eligible, from the end of phase 1 | [8] |

Side effect of the Search and Purge role group: Microsoft syncs it to the Entra role
Purview Workload Content Administrator, active and permanent, made by the app
"PurviewRoleAssignmentMigrator". It only lets Purview run purge operations; it is
expected, not a manual assignment, and a P5 privilege check should not flag it [21].

One role, User Administrator, stands in for three narrower ones to keep the list
short. Roles for Exchange and Purview may take some minutes to work after activation;
PIM7 records how long.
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

1. **Start the E5 trial in a new tenant** from a private browser window, not signed in
   to any other Microsoft account. An older tenant is not reused: its settings may no
   longer be the defaults the baseline depends on.
   - Use a contact email that is not tied to any existing work or school account.
     If the sign-up offers to sign in to an existing organisation, choose to set up a
     new account instead; otherwise the trial is added to that old tenant.
   - Country: Australia. It cannot be changed later, even during sign-up [7].
   - The `onmicrosoft.com` name is permanent [7]. Pick a neutral one with no real name
     in it.
   - The sign-in name you choose becomes `lab-admin`. Save it, the tenant name and the
     trial end date in the password manager.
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
   on `test-phone`. A new tenant has a 24-hour grace period before security defaults
   are enforced [3], so the sign-in may not ask for it yet; register from the user's
   own Security info page instead (a user action, not a setting change).
6. **Leave every other setting as it is.** Do not change security defaults, consent,
   forwarding or Defender policies here; the baseline table is recorded next, from the
   untouched tenant.
7. **Check the licence count** (3 of 25 assigned) and note the trial end date in the
   password manager.
8. Tell 1-infra it is done; the baseline settings table comes next.

## Owner checklist: end of phase 1, `lab-admin` to PIM (in order)

After the baseline ([phase1-baseline.md](phase1-baseline.md)) is recorded, so the
baseline still shows the untouched tenant. Until step 7, `lab-admin` is still Global
Administrator and does the steps itself.

1. **Licence `lab-admin`.** Admin center, Users, `lab-admin`, Licenses and apps: tick
   Microsoft 365 E5, and under Apps untick Exchange Online (Plan 2). Save. The count
   becomes 4 of 25.
2. **Record the PIM role settings** (PIM1 to PIM6 in the baseline) for Global
   Administrator, and PIM4 for Privileged Role Administrator. Change nothing.
3. **Make Security Administrator active.** PIM, Microsoft Entra roles, Roles, Add
   assignments: Security Administrator, member `lab-admin`, type Active, permanent if
   PIM5/PIM6 allow it, otherwise until the trial end date. Reason: "lab daily work".
4. **Make the other Entra roles eligible** the same way, type Eligible: User
   Administrator, Exchange Administrator, Cloud Application Administrator, Privileged
   Role Administrator, Conditional Access Administrator, Authentication Policy
   Administrator. Or run [scripts/phase1-pim-eligible.ps1](../scripts/phase1-pim-eligible.ps1),
   which does the same and prints the result. Its first Graph sign-in adds a consent
   grant for "Microsoft Graph Command Line Tools"; record the time as known noise.
5. **Add the two role groups.**
   - Defender portal, Permissions, Email & collaboration roles: create a role group
     with only the Search and Purge role; member `lab-admin`.
   - Exchange admin center, Roles, Admin roles: create a role group with only the
     Mailbox Import Export role; member `lab-admin`.
   - Purview portal, Roles and scopes, Role groups, eDiscovery Manager: add
     `lab-admin`.
   - Or run [scripts/phase1-role-groups.ps1](../scripts/phase1-role-groups.ps1), which
     does all three and prints the members.
6. **Test `break-glass`.** Private window, sign in as `break-glass` with its passkey on
   the hardware key. Open the Entra admin center, Roles and administrators, and check
   it holds Global Administrator, active. Note what the sign-in asked for. If the
   sign-in fails, stop here: `lab-admin` keeps Global Administrator until it works.
7. **As `break-glass`, make `lab-admin`'s Global Administrator eligible.** PIM,
   Microsoft Entra roles, Roles, Global Administrator, Assignments: add `lab-admin`
   as Eligible, then remove its Active assignment. Check `break-glass` is still listed
   as Active. Sign out.
8. **Test one activation as `lab-admin`.** Sign out and in again. PIM, My roles: Global
   Administrator shows as Eligible, Security Administrator as Active. Activate User
   Administrator for one hour with a reason, check it works, then deactivate it. Record
   PIM7.
9. Tell 1-infra the values (no names). The PIM move goes into Design notes.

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
   number matching; new tenants have a 24-hour grace period before protections are
   enforced. <https://learn.microsoft.com/entra/fundamentals/security-defaults>
4. Microsoft Learn, *Add or replace a onmicrosoft.com fallback domain*: from
   15 October 2025, sending from `onmicrosoft.com` may be limited to 100 external
   recipients per 24 hours.
   <https://learn.microsoft.com/microsoft-365/admin/setup/add-or-replace-your-onmicrosoftcom-domain>
5. Microsoft Learn, *Set up your Microsoft Defender XDR trial in a lab environment*:
   25 licences for a month; assigns the E5 licence to the admin account.
   <https://learn.microsoft.com/defender-xdr/setup-m365deval>
6. Microsoft Learn, *Manage recurring billing in the Microsoft 365 admin center*.
   <https://learn.microsoft.com/microsoft-365/commerce/subscriptions/renew-your-subscription>
7. Microsoft Learn, *How to sign up for a Microsoft 365 for business plan* (country
   cannot be changed later) and *Add or replace a onmicrosoft.com fallback domain*
   (the initial `onmicrosoft.com` name cannot be renamed or removed).
   <https://learn.microsoft.com/microsoft-365/admin/admin-overview/sign-up-for-office-365>
   <https://learn.microsoft.com/microsoft-365/admin/setup/add-or-replace-your-onmicrosoftcom-domain>
8. Microsoft Learn, *Microsoft Entra ID Governance licensing fundamentals* (users with
   eligible assignments need P2 or ID Governance) and *Configure Microsoft Entra role
   settings in PIM* (Privileged Role Administrator, settings per role, lockout warning).
   <https://learn.microsoft.com/entra/id-governance/licensing-fundamentals>
   <https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings>
9. Microsoft Learn, *AIR in Defender for Office 365*: required permissions (Security
   Administrator to set up; Search and Purge needed to approve email actions).
   <https://learn.microsoft.com/defender-office-365/air-about>
10. Microsoft Learn, *Get started using Attack simulation training*: Security
    Administrator or Attack Simulation Administrator.
    <https://learn.microsoft.com/defender-office-365/attack-simulation-training-get-started>
11. Microsoft Learn, *Configure outbound spam policies*: Security Administrator.
    <https://learn.microsoft.com/defender-office-365/outbound-spam-policies-configure>
12. Microsoft Learn, *Configure automatic attack disruption* and *Exclude assets from
    automated responses*: Security Administrator.
    <https://learn.microsoft.com/defender-xdr/configure-attack-disruption>
    <https://learn.microsoft.com/defender-xdr/automatic-attack-disruption-exclusions>
13. Microsoft Learn, *Least privileged roles by task in Microsoft Entra ID* (users,
    Conditional Access, authentication methods, roles).
    <https://learn.microsoft.com/entra/identity/role-based-access-control/delegate-by-task>
14. Microsoft Learn, *Get started with auditing* and *Permissions in the Microsoft
    Defender portal* (Security Administrator role group holds Audit Logs).
    <https://learn.microsoft.com/purview/audit-get-started>
    <https://learn.microsoft.com/defender-office-365/scc-permissions>
15. Microsoft Learn, *Assign permissions in eDiscovery*.
    <https://learn.microsoft.com/purview/edisc-permissions>
16. Microsoft Learn, *Restore-RecoverableItems*: needs the Mailbox Import Export role,
    not assigned to any role group by default.
    <https://learn.microsoft.com/powershell/module/exchangepowershell/restore-recoverableitems>
17. Microsoft Learn, *Review and manage permissions granted to an application*: at
    least Cloud Application Administrator.
    <https://learn.microsoft.com/entra/identity/enterprise-apps/manage-application-permissions>
18. Microsoft Learn, *Configure how users consent to applications* (PowerShell tab:
    Privileged Role Administrator).
    <https://learn.microsoft.com/entra/identity/enterprise-apps/configure-user-consent>
19. Microsoft Learn, *Configure the admin consent workflow*: Global Administrator to
    turn it on.
    <https://learn.microsoft.com/entra/identity/enterprise-apps/configure-admin-consent-workflow>
20. Microsoft Learn, *Security defaults*: at least Conditional Access Administrator to
    turn them off. <https://learn.microsoft.com/entra/fundamentals/security-defaults>
21. Microsoft Learn, *Purview Role Assignment Migrator*: Search and Purge maps to
    Purview Workload Content Administrator; how to tell the sync from an attack.
    <https://learn.microsoft.com/purview/purview-role-assignment-migrator>
