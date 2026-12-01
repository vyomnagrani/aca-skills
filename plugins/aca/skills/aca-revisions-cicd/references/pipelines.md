# Pipelines
- GitHub Actions: container-apps deploy action with OIDC federated credentials; check the action's current inputs/version in its official repo/docs before quoting.
- Azure DevOps: Azure CLI task or the container apps task; service connection with federated/managed identity; role scoped to the resource group.
- CLI: `az containerapp up`, `update`, `github-action add` (confirm flags with `-h`; extension versions differ).
- Auth failures: federated credential subject/claims mismatch, missing role (e.g. Contributor on the app scope; ACR push for builds), extension missing.
- Provisioning failure after deploy: use aca-troubleshoot.
