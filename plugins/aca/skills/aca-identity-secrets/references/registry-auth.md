# Registry authentication
- ACR with managed identity: verify the registry's permission mode before choosing a data-plane role; do not prescribe `AcrPull` for every registry. Match the pull identity in the app/job `registries` entry (system or user-assigned resource ID), not merely an identity attached to the app.
- Identity must exist on the app before registry config references it in some flows (system-assigned bootstrapping); verify current guidance and ordering in docs.
- ACR admin user/password: stored as secret; discouraged; rotate.
- Check the documented ACR ARM-audience token prerequisite. Read its setting first; enabling it is a registry configuration change requiring approval.
- Private ACR: distinguish authentication from registry/data endpoint reachability, private DNS and firewall rules. A trusted-services setting is not a universal network bypass; verify the exact supported scenario.
- Non-ACR registries: username/password secret; check registry rate limits and server name format.

Fetch [managed identity image pulls](https://learn.microsoft.com/en-us/azure/container-apps/managed-identity-image-pull) and the [ACR roles reference](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-rbac-built-in-roles-directory-reference). Resolve any mismatch between older pull examples and the registry's current RBAC/ABAC mode before assigning a role. Do not fetch registry passwords or access tokens as a diagnostic shortcut.
