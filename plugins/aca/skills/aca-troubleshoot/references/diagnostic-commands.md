# Read-only diagnostic commands

Confirm flags with `az containerapp <cmd> -h` for the installed extension version; some are version-dependent. Use the user's authorized subscription, never change the global default. These examples are Bash, not PowerShell; replace all placeholders before use.

Select metadata rather than dumping live configuration: literal environment variables and environment logging/storage settings can contain credentials. Review bounded logs privately and redact before sharing; read-only does not mean safe to publish.

```bash
SUB="<subscription-id>"
RG="<resource-group>"
APP="<app-name>"
ENV_NAME="<environment-name>"
REVISION="<revision-name>"
JOB="<job-name>"
az containerapp show -g "$RG" -n "$APP" --subscription "$SUB" --query '{state:properties.provisioningState,latest:properties.latestRevisionName,ready:properties.latestReadyRevisionName,mode:properties.configuration.activeRevisionsMode,ingress:properties.configuration.ingress}' -o json
az containerapp revision list -g "$RG" -n "$APP" --subscription "$SUB" -o table
az containerapp revision show -g "$RG" -n "$APP" --revision "$REVISION" --subscription "$SUB" --query '{name:name,active:properties.active,health:properties.healthState,provisioning:properties.provisioningState,replicas:properties.replicas}' -o json
az containerapp logs show -g "$RG" -n "$APP" --subscription "$SUB" --type console --tail 100
az containerapp logs show -g "$RG" -n "$APP" --subscription "$SUB" --type system --tail 100
az containerapp env show -g "$RG" -n "$ENV_NAME" --subscription "$SUB" --query '{state:properties.provisioningState,domain:properties.defaultDomain,ip:properties.staticIp,vnet:properties.vnetConfiguration}' -o json
az containerapp job execution list -g "$RG" -n "$JOB" --subscription "$SUB" -o table
az extension list -o table   # check containerapp extension version
az version
```

For console logs, select revision/replica/container explicitly when the installed command supports them. A default stream can miss the failing replica. Streaming shows recent output, not necessarily the historical incident window. Use Log Analytics for that window.

Log Analytics (verify table/column names for your destination mode first; see aca-observability):
```kusto
ContainerAppSystemLogs_CL
| where TimeGenerated between (datetime(<startUTC>) .. datetime(<endUTC>))
| where ContainerAppName_s == "<app>"
| where EnvironmentName_s == "<environment>"
| project TimeGenerated, RevisionName_s, Reason_s, Log_s
| order by TimeGenerated asc
| take 100
```

Verify the environment discriminator with the actual schema before running; use resource ID filtering if available. The same app name may occur in multiple environments.
