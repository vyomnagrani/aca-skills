# Key Vault secret references
- App secret of type Key Vault reference: `keyVaultUrl` + `identity`.
- Identity needs data-plane permission (RBAC `Key Vault Secrets User` or legacy access policy depending on vault permission model).
- Vault firewall/private endpoint must allow the environment's outbound path.
- Versionless vs versioned URI behavior and refresh timing: fetch the secrets doc; do not assume instant propagation.
- Troubleshoot: system logs for secret resolution errors; `az keyvault` role checks (read-only).
