targetScope = 'resourceGroup'

@minLength(1)
@maxLength(64)
@description('AZD environment name; used as a resource name suffix.')
param environmentName string

@minLength(1)
@description('Primary Azure region (defaults to the resource group location).')
param location string = resourceGroup().location

@description('Object id of the user/principal running azd up; used to grant local dev RBAC. Optional.')
param principalId string = ''

@description('Foundry project endpoint URL consumed by the agent at runtime.')
param foundryProjectEndpoint string

@description('Foundry model deployment name.')
param foundryModel string = 'gpt-4.1-mini'

var tags = {
  'azd-env-name': environmentName
}

module resources 'resources.bicep' = {
  name: 'resources'
  params: {
    location: location
    environmentName: environmentName
    tags: tags
    principalId: principalId
    foundryProjectEndpoint: foundryProjectEndpoint
    foundryModel: foundryModel
  }
}

output AZURE_LOCATION string = location
output AZURE_RESOURCE_GROUP string = resourceGroup().name
output AZURE_CONTAINER_REGISTRY_ENDPOINT string = resources.outputs.AZURE_CONTAINER_REGISTRY_ENDPOINT
output AZURE_CONTAINER_REGISTRY_NAME string = resources.outputs.AZURE_CONTAINER_REGISTRY_NAME
output AZURE_CONTAINER_APPS_ENVIRONMENT_NAME string = resources.outputs.AZURE_CONTAINER_APPS_ENVIRONMENT_NAME
output SERVICE_AGENT_NAME string = resources.outputs.SERVICE_AGENT_NAME
output SERVICE_AGENT_URI string = resources.outputs.SERVICE_AGENT_URI
output SERVICE_AGENT_IDENTITY_PRINCIPAL_ID string = resources.outputs.SERVICE_AGENT_IDENTITY_PRINCIPAL_ID
output SERVICE_AGENT_IDENTITY_CLIENT_ID string = resources.outputs.SERVICE_AGENT_IDENTITY_CLIENT_ID
output FOUNDRY_PROJECT_ENDPOINT string = foundryProjectEndpoint
output FOUNDRY_MODEL string = foundryModel
