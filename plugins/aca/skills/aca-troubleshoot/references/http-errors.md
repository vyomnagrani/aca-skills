# 502 / 503 / 504 and latency

Distinguish:
- **No replica ready** (scale-to-zero cold start, startup probe not passed, min replicas 0): check replica count and probe status at the error time.
- **Wrong target port / app binding**: `targetPort` must match the listening port; bind 0.0.0.0.
- **App crash/restart during requests**: restart counts, console logs, memory.
- **Request timeout**: ACA ingress has a documented request timeout; verify the current value in the ingress doc before quoting; long operations need async patterns.
- **Upstream/edge**: Front Door/App Gateway health probe path, host header, private link origin.
- **Scaling lag**: HTTP scale rule thresholds, max replicas, quota.
- **Network path (internal environments)**: DNS, NSG, UDR.
Collect: sample timestamps, request IDs/headers if present, whether errors are from one revision or all.
