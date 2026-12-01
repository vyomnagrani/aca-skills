# Dapr components and delivery checks
- Enable per app: appId, appPort, appProtocol, sidecar options. Components are environment-level with `scopes` to apps.
- Verify supported Dapr versions, building blocks and components in the ACA Dapr docs (subset of upstream).
- Component secrets: secretRef or Key Vault; identity needs data-plane access.
- Failures: component not scoped, metadata typo, wrong appPort, sidecar logs show init errors (check system/console logs for `daprd`).

For pub/sub, compare the app's subscription discovery response, topic/component names, consumer-group settings, callback route and acknowledgement behavior. A healthy broker does not prove the subscriber registered. Retries can duplicate delivery; handlers need idempotency and a deliberate dead-letter strategy.

For state/actors, check the exact component's capabilities, key/partition strategy, identity and network reachability. Verify actor state-store requirements and reminder/minimum-replica guidance; do not assume every upstream workflow or actor SDK is supported.

Changing an environment component may affect every app in scope. List those consumers and review rollout and rollback before applying a change.

Fetch [Dapr overview](https://learn.microsoft.com/en-us/azure/container-apps/dapr-overview), then follow its current component and enablement references for the chosen feature.
