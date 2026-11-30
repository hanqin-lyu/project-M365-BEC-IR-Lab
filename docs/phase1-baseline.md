# Phase 1: tenant baseline

The owner's run sheet for phase 1. The owner does every step; Claude runs nothing
against the tenant. Account setup comes first ([lab-users.md](lab-users.md), "Owner
checklist: phase 1 account setup"), then the baseline below, in this order.

Rule for the whole phase: **look, do not change.** Every setting is read and
screenshotted as it comes. The one exception is audit (B9): it is a log, not a
security control, and turning it on loosens nothing.

## Screenshots

- Name them `p1-<row>-<short-name>.png`, for example `p1-b3-forwarding.png`.
- Keep the raw files outside the repo. They show the tenant name and sign-in names.
  Only redacted copies go into the repo, at the redaction check before publishing.
- After each row, tell 1-infra the value you saw (the words on the screen, no names).
  1-infra writes the recorded value into the README baseline table.

## B0. Audit first (do this right after the accounts)

Microsoft says audit is on by default for enterprise organisations, **but not for
unmanaged tenants on a free trial of an enterprise licence** [1]. So the README's
expected default ("On") may be wrong for this tenant. AIR also needs audit on [2], and
P3 depends on `MailItemsAccessed`. Check it first, because it should be on long before
the attack runs.

1. Microsoft Purview portal, Audit. If a banner offers to start recording user and
   admin activity, it is off.
2. Screenshot the page (`p1-b0-audit.png`) before doing anything.
3. If it is off: select the banner to turn it on, and note the time. Screenshot again
   (`p1-b0-audit-on.png`). This difference goes into Design notes.
4. Optional read-only check, Exchange Online PowerShell (not Security & Compliance
   PowerShell, which always shows `False`) [1]:

   ```powershell
   # Read-only. True = audit log ingestion is on.
   Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled
   ```

## Baseline rows

Rows match the README "Settings before and after" baseline table.

| Row | Setting | Where to look | What to screenshot and record |
|-----|---------|---------------|-------------------------------|
| B1 | User consent to apps | Entra admin center, Enterprise apps, Consent and permissions, User consent settings [3] | Which option is selected under "User consent for applications". Record the words exactly |
| B2 | Admin consent requests | Entra admin center, Enterprise apps, Consent and permissions, Admin consent settings [4] | "Users can request admin consent to apps they are unable to consent to": Yes or No |
| B3 | Automatic external forwarding | Defender portal, Email & collaboration, Policies & rules, Threat policies, Anti-spam, "Anti-spam outbound policy (Default)", Protection settings [5] | The "Automatic forwarding rules" value. Expected "Automatic - System-controlled" |
| B4 | Security defaults | Entra admin center, Overview, Properties, Manage security defaults | Enabled or Disabled |
| B5 | Authenticator prompt context | Entra admin center, Authentication methods, Microsoft Authenticator, Configure tab [6] | Status of "Show application name…" and "Show geographic location…". Expected "Microsoft managed" (which is off today [7]) |
| B6 | Report suspicious activity | Entra admin center, Authentication methods, Settings [8] | The "Report suspicious activity" state. Expected "Microsoft managed" (off today [7]) |
| B7 | Conditional Access | Entra admin center, Conditional Access, Policies | The policy list. Expected empty. Note any Microsoft-managed policies shown |
| B8 | Email threat protection | Defender portal, Email & collaboration, Policies & rules, Threat policies, Preset security policies | Which presets are on. Expected built-in protection only |
| B9 | Audit and `MailItemsAccessed` | See B0 | The state from B0, before and after |
| B10 | AIR automation | Defender portal, Settings (not the left-menu Email & collaboration), Email & collaboration, MDO automation settings; direct link `security.microsoft.com/securitysettings/mdoAutomationSettings` [9] | Which message cluster types are ticked. Expected none: by default every AIR remediation needs approval [9] |
| B11 | Attack disruption | Defender portal, Settings, Microsoft Defender XDR, Automated responses | What the page shows, including any exclusions. Expected no exclusions |

## Account baseline (for recovery and the P1 re-test)

The README's Recovery section checks the account after containment "item by item"
against a known-good state. Take it now, after the users have registered MFA and
before phase 2. For `finance-user`, and the same for both colleagues:

| Item | Where | Record |
|------|-------|--------|
| A1. MFA methods | Entra admin center, Users, the user, Authentication methods | Each method listed (type only, no phone numbers) |
| A2. App consent grants | Entra admin center, Users, the user, Applications | The list; expected empty |
| A3. Inbox rules | Outlook on the web as the user, Settings, Mail, Rules | The list; expected empty |
| A4. Mailbox forwarding | Microsoft 365 admin center, Users, the user, Mail, Email forwarding | Off |
| A5. Admin roles | Entra admin center, Users, the user, Assigned roles | None |
| A6. Mailbox delegation and email apps | Microsoft 365 admin center, Users, the user, Mail (same page as A4) | Read and manage, Send as, Send on behalf: the counts, expected 0. Email apps: the words shown. An attacker can keep access through a delegate, so recovery checks this too |

Optional read-only checks in Exchange Online PowerShell. Use the real sign-in name
from the password manager in place of `<finance-user>`; do not paste the output into
the repo unredacted.

```powershell
# Read-only. Inbox rules for one mailbox; expected none.
Get-InboxRule -Mailbox <finance-user>

# Read-only. Mailbox-level forwarding; expected both empty.
Get-Mailbox -Identity <finance-user> | Format-List ForwardingSmtpAddress, ForwardingAddress
```

## PIM role settings (end of phase 1)

Read before `lab-admin` moves to PIM ([lab-users.md](lab-users.md), "Owner checklist:
end of phase 1, `lab-admin` to PIM"). Microsoft Learn describes the options but does
not list the default values, so they are recorded from the screen [10]. Look, do not
change: settings are per role [10], and the lab keeps each role's defaults.

Entra admin center, ID Governance, Privileged Identity Management, Microsoft Entra
roles, Roles, the role, Role settings. Record Global Administrator in full. For
Privileged Role Administrator, check PIM4 only (the other role with the lockout
warning). Other roles are not read one by one: if one asks for something different,
it shows at its first activation. Screenshot `p1-pim-<role>.png`.

| Item | Record |
|------|--------|
| PIM1. Activation maximum duration | Hours (allowed range 1 to 24 [10]) |
| PIM2. On activation, require | None, Azure MFA, or authentication context. Note: MFA may not be asked again if it was done earlier in the session [10] |
| PIM3. Justification and ticket on activation | Required or not, each |
| PIM4. Require approval to activate | Yes or No, and approvers. If Yes with no approvers on Global Administrator or Privileged Role Administrator, stop and tell 1-infra: Microsoft warns this can lock the tenant out [10] |
| PIM5. Eligible assignment expiry | Permanent allowed, or the longest period |
| PIM6. Active assignment expiry and MFA on active assignment | Permanent allowed, or the longest period; MFA required or not |
| PIM7. First activation test | What the activation asked for (MFA, justification, duration) and how long until the role worked |

## Then

- Test traffic and field checks (README phase 1, third item) need 3-def's KQL drafts.
  1-infra writes that step once the drafts are handed over.
- Any recorded value that differs from the expected one is noted in Design notes,
  and the story is adjusted if it has to be.

## Sources

1. Turn auditing on or off. <https://learn.microsoft.com/purview/audit-log-enable-disable>
2. AIR in Microsoft Defender for Office 365 Plan 2: requires audit logging.
   <https://learn.microsoft.com/defender-office-365/air-about>
3. Configure how users consent to applications.
   <https://learn.microsoft.com/entra/identity/enterprise-apps/configure-user-consent>
4. Configure the admin consent workflow.
   <https://learn.microsoft.com/entra/identity/enterprise-apps/configure-admin-consent-workflow>
5. Control automatic external email forwarding.
   <https://learn.microsoft.com/defender-office-365/outbound-spam-policies-external-email-forwarding>
6. Use additional context in Authenticator notifications.
   <https://learn.microsoft.com/entra/identity/authentication/how-to-mfa-additional-context>
7. Protecting authentication methods: Microsoft managed settings.
   <https://learn.microsoft.com/entra/identity/authentication/concept-authentication-default-enablement>
8. Configure Microsoft Entra MFA settings: Report suspicious activity.
   <https://learn.microsoft.com/entra/identity/authentication/howto-mfa-mfasettings>
9. Automated remediation in AIR.
   <https://learn.microsoft.com/defender-office-365/air-auto-remediation>
10. Configure Microsoft Entra role settings in PIM.
    <https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings>
