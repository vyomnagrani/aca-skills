# Hardening checklist (starting point; verify each item against current docs)
- Ingress: external only when required; IP restrictions; HTTPS only; client certs where needed.
- Identity: managed identities, least-privilege roles, no admin registry credentials, secrets in Key Vault references.
- Network: VNet/internal environment, private endpoints for data services, controlled egress, WAF at the edge.
- Easy Auth on apps that need user sign-in; validate redirect URIs and token handling in the app.
- Images: pinned tags/digests, scanning, minimal base images, non-root user.
- Monitoring: diagnostic settings to Log Analytics, alerts on auth failures and restarts, Defender for Cloud enabled.
- Governance: Azure Policy for allowed configurations, tags, RBAC separation for deployers vs operators.
