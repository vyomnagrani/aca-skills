# Source hierarchy (strongest to weakest)

1. Current official ACA Microsoft Learn articles; REST/Bicep/ARM reference; pricing, SLA, regions, quotas pages.
2. Official tool references (Azure CLI + `containerapp` extension, Terraform AzureRM/AzAPI, REST specs, Azure Verified Modules). Authoritative for THAT tool/version/schema only, not for every ACA capability. A missing provider field can be provider lag.
3. Public `microsoft/azure-container-apps` issues, discussions, release notes. Dated evidence, not a roadmap.
4. Azure-Samples and other sample repos. Examples, not production guarantees.
5. Version-matched KEDA and Dapr upstream docs. Explain concepts; ACA may not expose every upstream API/CRD.
6. Community posts, blogs, vendor marketing. Leads or corroboration only.

When sources conflict: say so, prefer the newer official doc, and note the date of each.
