# KQL starters

First identify the actual destination/table from the [monitoring documentation](https://learn.microsoft.com/en-us/azure/container-apps/observability). Use `<table> | getschema` on that table; do not query a guessed legacy and resource-specific name together and suppress missing-table errors. Confirm the environment/resource discriminator before using these legacy examples.

```kusto
// Legacy custom tables
ContainerAppConsoleLogs_CL
| where TimeGenerated > ago(1h) and ContainerAppName_s == "<app>"
| where EnvironmentName_s == "<environment>"
| project TimeGenerated, RevisionName_s, ContainerName_s, Log_s
| order by TimeGenerated desc | take 100

ContainerAppSystemLogs_CL
| where TimeGenerated > ago(1h) and ContainerAppName_s == "<app>"
| where EnvironmentName_s == "<environment>"
| project TimeGenerated, RevisionName_s, Reason_s, Log_s
| order by TimeGenerated desc | take 100

// Restart/probe/pull events: filter Reason_s or Log_s with contains "Probe", "Pull", "Terminated"
```
For an incident, replace `ago(1h)` with the requested bounded UTC interval. `take 100` bounds returned rows, not query scan cost. Time and resource predicates must precede sorting/aggregation.

For a discovered resource-specific table, adapt its actual names/types rather than removing `_s` blindly. Keep job execution, revision and container dimensions only if the schema contains them. Do not equate absence in console logs with absence of a platform event.
