# Phase 1, lab-admin to PIM, step 5: the role groups lab-admin needs outside Entra.
# The owner runs this, signed in as lab-admin (still Global Administrator until step 7).
# Changes the tenant: two new role groups and one role group membership. Nothing else.
#   1. Exchange Online: "Lab Mailbox Import Export" (Mailbox Import Export), for Restore-RecoverableItems.
#   2. Security & Compliance: "Lab Search and Purge" (Search And Purge), to approve AIR email actions.
#   3. Security & Compliance: add lab-admin to eDiscovery Manager, for content search.
# Uses the ExchangeOnlineManagement module only (first-party, no app consent).
#
# Usage: ./phase1-role-groups.ps1 -LabAdmin <lab-admin sign-in name>

param(
    [Parameter(Mandatory)] [string] $LabAdmin
)

$ErrorActionPreference = 'Stop'

# 1. Exchange Online
Connect-ExchangeOnline -UserPrincipalName $LabAdmin -ShowBanner:$false
$name = 'Lab Mailbox Import Export'
if (-not (Get-RoleGroup -Identity $name -ErrorAction SilentlyContinue)) {
    New-RoleGroup -Name $name -Roles 'Mailbox Import Export' -Members $LabAdmin | Out-Null
}
Write-Host "`n== $name =="
Get-RoleGroup -Identity $name | Format-List Name, Roles
# In Exchange Online, Name of a newer user is its Entra object ID, so show DisplayName.
Get-RoleGroupMember -Identity $name | Format-Table DisplayName, Name, RecipientType
Disconnect-ExchangeOnline -Confirm:$false

# 2 and 3. Security & Compliance (Defender email & collaboration roles, Purview role groups)
Connect-IPPSSession -UserPrincipalName $LabAdmin -ShowBanner:$false
$name = 'Lab Search and Purge'
if (-not (Get-RoleGroup -Identity $name -ErrorAction SilentlyContinue)) {
    New-RoleGroup -Name $name -Roles 'Search And Purge' -Members $LabAdmin | Out-Null
}
Write-Host "`n== $name =="
Get-RoleGroup -Identity $name | Format-List Name, Roles
Get-RoleGroupMember -Identity $name | Format-Table Name

$ediscovery = 'eDiscoveryManager'
$members = Get-RoleGroupMember -Identity $ediscovery | Select-Object -ExpandProperty Name
$user = Get-User -Identity $LabAdmin
if ($members -notcontains $user.Name) {
    Add-RoleGroupMember -Identity $ediscovery -Member $LabAdmin
}
Write-Host "`n== eDiscovery Manager =="
Get-RoleGroupMember -Identity $ediscovery | Format-Table Name
Disconnect-ExchangeOnline -Confirm:$false
