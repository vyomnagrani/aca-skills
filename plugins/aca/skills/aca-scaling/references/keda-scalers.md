# KEDA scalers on ACA
- Pick the scaler from the KEDA scaler catalog for the right metadata fields, then confirm ACA configuration and authentication on the [ACA scaling page](https://learn.microsoft.com/en-us/azure/container-apps/scale-app) and with an official sample.
- Auth: secretRef-based trigger auth or managed identity where documented; wrong secret name/permission is the most common failure.
- Common gotchas: queue length is a per-replica target; connection string vs identity auth metadata differ; Event Hubs checkpoint storage requirements; cron scaler timezone fields.
- Version skew: KEDA in ACA may lag upstream; check dated evidence in `aca-public-issue-triage`.
