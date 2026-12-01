# Runtime identity inside the container
- SDKs (e.g. DefaultAzureCredential) use the identity endpoint exposed to the container; for user-assigned identity pass the client ID explicitly.
- Multiple identities: set which one the SDK uses; avoid ambiguity.
- 401/403 from Azure services: confirm token audience, role assignment scope, and propagation; test with a minimal call.
- Federated credentials (workload identity federation for external IdPs/CI) are a separate pattern; verify current support.
