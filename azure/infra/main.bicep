// Contact form backend for www.bpitconsulting.be
// Azure Function (Flex Consumption, Node.js) with a managed identity that sends mail
// through Microsoft Graph. No secrets: storage and Graph use the managed identity.

@description('Azure region. Flex Consumption must be available there.')
param location string = resourceGroup().location

@description('Name of the Function App, becomes <name>.azurewebsites.net. Must be globally unique.')
param functionAppName string = 'func-bpitconsulting-contact'

@description('Primary address of the mailbox that sends the mail (hello@bpitconsulting.be is an alias of it).')
param mailFrom string = 'hello@bpit.consulting'

@description('Where the form submissions go.')
param mailTo string = 'hello@bpitconsulting.be'

@description('Websites allowed to post to the form (CORS and origin check).')
param allowedOrigins array = [
  'https://www.bpitconsulting.be'
  'https://bpitconsulting.be'
  'https://bpitconsulting.github.io'
]

@description('Maximum number of instances: keeps the cost bounded if the form is flooded.')
@minValue(1)
param maximumInstanceCount int = 40

param tags object = {
  project: 'bpitconsulting-website'
  component: 'contact-form'
}

var suffix = uniqueString(resourceGroup().id)
var storageName = take('stbpitcontact${suffix}', 24)
var deploymentContainer = 'app-package'

resource storage 'Microsoft.Storage/storageAccounts@2023-05-01' = {
  name: storageName
  location: location
  tags: tags
  kind: 'StorageV2'
  sku: { name: 'Standard_LRS' }
  properties: {
    minimumTlsVersion: 'TLS1_2'
    allowBlobPublicAccess: false
    allowSharedKeyAccess: false
    supportsHttpsTrafficOnly: true
    defaultToOAuthAuthentication: true
  }
}

resource blobService 'Microsoft.Storage/storageAccounts/blobServices@2023-05-01' = {
  parent: storage
  name: 'default'
}

resource container 'Microsoft.Storage/storageAccounts/blobServices/containers@2023-05-01' = {
  parent: blobService
  name: deploymentContainer
}

resource workspace 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'log-${functionAppName}'
  location: location
  tags: tags
  properties: {
    sku: { name: 'PerGB2018' }
    retentionInDays: 30
    workspaceCapping: { dailyQuotaGb: json('0.1') }
  }
}

resource insights 'Microsoft.Insights/components@2020-02-02' = {
  name: 'appi-${functionAppName}'
  location: location
  tags: tags
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: workspace.id
  }
}

resource plan 'Microsoft.Web/serverfarms@2024-04-01' = {
  name: 'plan-${functionAppName}'
  location: location
  tags: tags
  kind: 'functionapp'
  sku: { tier: 'FlexConsumption', name: 'FC1' }
  properties: { reserved: true }
}

resource site 'Microsoft.Web/sites@2024-04-01' = {
  name: functionAppName
  location: location
  tags: tags
  kind: 'functionapp,linux'
  identity: { type: 'SystemAssigned' }
  properties: {
    serverFarmId: plan.id
    httpsOnly: true
    siteConfig: {
      minTlsVersion: '1.2'
      ftpsState: 'Disabled'
      http20Enabled: true
      appSettings: [
        { name: 'AzureWebJobsStorage__accountName', value: storage.name }
        { name: 'AzureWebJobsStorage__credential', value: 'managedidentity' }
        { name: 'APPLICATIONINSIGHTS_CONNECTION_STRING', value: insights.properties.ConnectionString }
        { name: 'MAIL_FROM', value: mailFrom }
        { name: 'MAIL_TO', value: mailTo }
        { name: 'ALLOWED_ORIGINS', value: join(allowedOrigins, ',') }
      ]
    }
    functionAppConfig: {
      deployment: {
        storage: {
          type: 'blobContainer'
          value: '${storage.properties.primaryEndpoints.blob}${deploymentContainer}'
          authentication: { type: 'SystemAssignedIdentity' }
        }
      }
      scaleAndConcurrency: {
        maximumInstanceCount: maximumInstanceCount
        instanceMemoryMB: 512
      }
      runtime: { name: 'node', version: '22' }
    }
  }
}

// The Function App reads and writes its own storage (host state and the deployment package).
var storageBlobDataOwner = 'b7e6dc6d-f1e8-4753-8033-0f276bb0955b'
resource blobRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: storage
  name: guid(storage.id, site.id, storageBlobDataOwner)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', storageBlobDataOwner)
    principalId: site.identity.principalId
    principalType: 'ServicePrincipal'
  }
}

output functionAppName string = site.name
output endpoint string = 'https://${site.properties.defaultHostName}/api/contact'
@description('Object id of the managed identity: needed for Exchange RBAC (setup-mail.ps1).')
output principalId string = site.identity.principalId
