# Phase 1, lab-admin to PIM, step 4: make six Entra roles eligible for lab-admin.
# The owner runs this, signed in as lab-admin (still Global Administrator until step 7).
# Changes the tenant: adds permanent eligible role assignments. Nothing else.
#
# Side effect: the first Connect-MgGraph in a tenant asks to consent to the
# "Microsoft Graph Command Line Tools" app. That adds an app consent grant by
# lab-admin. Record its time: it is expected noise for the step 3 (OAuth) hunt.
#
# Usage: ./phase1-pim-eligible.ps1 -LabAdmin <lab-admin sign-in name>

param(
    [Parameter(Mandatory)] [string] $LabAdmin
)

$ErrorActionPreference = 'Stop'

$roles = @(
    'User Administrator'
    'Exchange Administrator'
    'Cloud Application Administrator'
    'Privileged Role Administrator'
    'Conditional Access Administrator'
    'Authentication Policy Administrator'
)

foreach ($m in 'Microsoft.Graph.Authentication', 'Microsoft.Graph.Users', 'Microsoft.Graph.Identity.Governance') {
    if (-not (Get-Module -ListAvailable -Name $m)) {
        Install-Module $m -Scope CurrentUser
    }
}

Connect-MgGraph -NoWelcome -Scopes 'RoleEligibilitySchedule.ReadWrite.Directory', 'RoleManagement.Read.Directory', 'User.Read.All'

$user = Get-MgUser -UserId $LabAdmin

# Roles lab-admin is already eligible for, so a re-run skips them.
$existing = Get-MgRoleManagementDirectoryRoleEligibilitySchedule -All -Filter "principalId eq '$($user.Id)'" |
    Select-Object -ExpandProperty RoleDefinitionId

foreach ($name in $roles) {
    $role = Get-MgRoleManagementDirectoryRoleDefinition -Filter "displayName eq '$name'"
    if ($existing -contains $role.Id) {
        Write-Host "Already eligible: $name"
        continue
    }
    $body = @{
        action           = 'adminAssign'
        justification    = 'lab daily work'
        roleDefinitionId = $role.Id
        directoryScopeId = '/'
        principalId      = $user.Id
        scheduleInfo     = @{
            startDateTime = (Get-Date).ToUniversalTime().ToString('o')
            expiration    = @{ type = 'noExpiration' }
        }
    }
    $req = New-MgRoleManagementDirectoryRoleEligibilityScheduleRequest -BodyParameter $body
    Write-Host "$name : $($req.Status)"
}

# Result check: every eligible role for lab-admin.
Start-Sleep -Seconds 10
$defs = @{}
Get-MgRoleManagementDirectoryRoleDefinition -All | ForEach-Object { $defs[$_.Id] = $_.DisplayName }
Get-MgRoleManagementDirectoryRoleEligibilitySchedule -All -Filter "principalId eq '$($user.Id)'" |
    ForEach-Object { [pscustomobject]@{ Role = $defs[$_.RoleDefinitionId]; Status = $_.Status; Expires = $_.ScheduleInfo.Expiration.Type } } |
    Sort-Object Role | Format-Table -AutoSize

Disconnect-MgGraph | Out-Null
