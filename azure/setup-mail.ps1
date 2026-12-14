<#
  Lets the Function App's managed identity send mail from ONE mailbox only, with
  Exchange Online RBAC for Applications. No Entra ID API permission is needed:
  do NOT grant Mail.Send in Entra ID, that would allow every mailbox.

  Run in a NEW Azure Cloud Shell PowerShell session as an Exchange administrator
  (the Az module and the Exchange module clash when both are loaded in one session):
    ./setup-mail.ps1 -PrincipalId <principalId> -AppId <appId> -Mailbox hello@bpitconsulting.be
  deploy.sh prints both ids. The app id also comes from Bash:
    az ad sp show --id <principalId> --query appId -o tsv
  In Cloud Shell, start it with: pwsh -NoProfile (the default profile loads Az, which
  clashes with the Exchange module). Add -Device if signing in does not work.
  Add -CreateSharedMailbox to create the shared mailbox if it does not exist yet.
  Running it again is safe.
#>
param(
  [Parameter(Mandatory)] [string] $PrincipalId,
  [Parameter(Mandatory)] [string] $AppId,
  [string] $Mailbox = 'hello@bpitconsulting.be',
  [string] $DisplayName = 'Contact form bpitconsulting.be',
  [switch] $CreateSharedMailbox,
  [switch] $Device
)
$ErrorActionPreference = 'Stop'

$appId = $AppId
Write-Host "Managed identity: app id $appId, object id $PrincipalId"

if ($Device) { Connect-ExchangeOnline -Device -ShowBanner:$false } else { Connect-ExchangeOnline -ShowBanner:$false }

$mbx = Get-EXOMailbox -Identity $Mailbox -ErrorAction SilentlyContinue
if (-not $mbx) {
  if (-not $CreateSharedMailbox) { throw "Mailbox $Mailbox does not exist. Run again with -CreateSharedMailbox, or create it in the Exchange admin center." }
  Write-Host "Creating shared mailbox $Mailbox"
  $mbx = New-Mailbox -Shared -Name 'BP IT Consulting' -DisplayName 'BP IT Consulting' -PrimarySmtpAddress $Mailbox
}
if ($mbx.RecipientTypeDetails -ne 'SharedMailbox') {
  Write-Warning "$Mailbox is a $($mbx.RecipientTypeDetails), not a shared mailbox. The function will be able to send as this mailbox only."
}
$primary = $mbx.PrimarySmtpAddress.ToString()
if ($primary -ne $Mailbox) {
  Write-Warning "$Mailbox is an alias of $primary. Set MAIL_FROM to $primary (deploy.sh: MAIL=$primary)."
}

# 1. Make the managed identity (or app registration) known to Exchange.
if (-not (Get-ServicePrincipal -Identity $appId -ErrorAction SilentlyContinue)) {
  New-ServicePrincipal -AppId $appId -ObjectId $PrincipalId -DisplayName "$DisplayName ($appId)" | Out-Null
}

# 2. A scope that contains only this mailbox.
$scopeName = "Contact form - $primary"
$filter = "PrimarySmtpAddress -eq '$primary'"
if (Get-ManagementScope -Identity $scopeName -ErrorAction SilentlyContinue) {
  Set-ManagementScope -Identity $scopeName -RecipientRestrictionFilter $filter -WarningAction SilentlyContinue
} else {
  New-ManagementScope -Name $scopeName -RecipientRestrictionFilter $filter | Out-Null
}

# 3. Allow Mail.Send within that scope only (one assignment per app).
$assignment = "ContactForm-MailSend-$appId"   # max. 64 characters
if (-not (Get-ManagementRoleAssignment -Identity $assignment -ErrorAction SilentlyContinue)) {
  New-ManagementRoleAssignment -Name $assignment -App $appId -Role 'Application Mail.Send' -CustomResourceScope $scopeName | Out-Null
}

Write-Host "`nCheck (InScope must be True for the mailbox, False for any other):"
$check = Test-ServicePrincipalAuthorization -Identity $appId -Resource $primary
if (-not $check) { throw "No Mail.Send assignment found for app $appId." }
$check | Format-Table RoleName, GrantedPermissions, InScope
Write-Host "Permissions can take up to an hour to apply (usually a few minutes)."
