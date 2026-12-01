# Environment types and subnets
Fetch: networking doc. Confirm: environment types (Consumption-only vs workload profiles), whether VNet is supplied at creation, minimum subnet size and delegation (differs by environment type), reserved IP behavior, public network access setting, whether subnets can be changed later.
Common failures: subnet too small or wrong delegation, NSG/UDR blocking platform traffic, overlapping address spaces, using a subnet shared with other services.
Diagnostics: `az containerapp env show` (vnetConfiguration, static IP, default domain), subnet and NSG/route table read commands.
