# Microsoft.App resource map (confirm names/API versions in the Bicep reference)
- `managedEnvironments`: `workloadProfiles` is an environment property; `storages`, `daprComponents`, `certificates` and `managedCertificates` are child resource types, not interchangeable inline properties.
- `containerApps` (template: containers, initContainers, scale, volumes; configuration: ingress, secrets, registries, activeRevisionsMode, dapr)
- `jobs`
- `sessionPools`/other newer types: check reference for current preview/GA API version.
Prefer a recent stable API version unless a feature needs a preview version; state which.

Start at the [Microsoft.App template reference](https://learn.microsoft.com/en-us/azure/templates/microsoft.app/). Follow the exact type and API version, not a similarly named Kubernetes object. Environment IDs, identity IDs and storage names belong to different references; resolve them symbolically in IaC where possible.
