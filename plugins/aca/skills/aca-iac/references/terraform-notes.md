# Terraform
- azurerm: `azurerm_container_app_environment`, `azurerm_container_app`, `azurerm_container_app_job` (confirm current names and arguments in the provider docs for the pinned version).
- azapi: arbitrary `Microsoft.App` types with a chosen API version; body mirrors ARM JSON.
- AVM: `Azure/terraform-azurerm-avm-res-app-containerapp` (Terraform) and `avm/res/app/*` (Bicep); read module README for inputs.
- Typical issues: replacing the app on change, secrets in state, revision mode drift, ingress/traffic block semantics, provider lag.
