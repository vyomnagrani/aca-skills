# Image pull failures

Check in order:
1. Image reference: registry, repo, tag/digest exist; architecture is linux/amd64 (or as supported); tag not overwritten unexpectedly.
2. Credentials: registry configured on the app; selected pull identity has the data-plane role required for the registry's actual RBAC/ABAC permission mode; role propagation and ARM-audience token prerequisite. See the `aca-identity-secrets` registry reference; attaching an identity alone does not select it for pulls.
3. Registry network: ACR firewall/private endpoint; private DNS zone linked to the VNet; required outbound access from the environment (UDR/firewall rules).
4. Non-ACR registries: credentials stored as secret, correct server name, rate limits (e.g. public registries).
5. System logs for the exact pull error (unauthorized vs not found vs timeout vs TLS) - each points to a different branch.
Fetch the current "image pull failures" troubleshooting page before quoting messages.
