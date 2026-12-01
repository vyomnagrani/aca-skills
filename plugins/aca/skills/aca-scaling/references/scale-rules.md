# Scale rules
- HTTP: concurrentRequests target; TCP: concurrentConnections; custom: `type` + `metadata` + `auth` (secretRef or identity).
- minReplicas 0 permits scale to zero where the profile supports it; a valid activation source is still needed. CPU/memory-only rules cannot activate from zero. Verify profile-specific constraints; minReplicas>=1 is a configuration target, not an availability guarantee.
- Multiple rules: replica count follows the highest desired count (verify in docs).
- Revision-scoped: changing scale rules creates a new revision (verify revision-scope list in revisions doc).

Source: [Scaling in ACA](https://learn.microsoft.com/en-us/azure/container-apps/scale-app). Fetch before selecting metadata, limits, defaults or identity settings. Do not copy upstream ScaledObject/TriggerAuthentication resources into an ACA template.
