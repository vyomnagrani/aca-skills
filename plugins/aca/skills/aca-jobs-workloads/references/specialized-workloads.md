# Specialized workloads
- GPU: workload profile availability by region, quota requests, driver/runtime expectations, cost.
- Dynamic sessions: session pools, identifiers, lifecycle/cooldown, isolation model, SDK/API usage.
- Functions on ACA and MCP hosting: distinguish application code/protocol needs from platform features. Fetch the exact current product documentation; do not infer a supported SKU or isolation guarantee from a marketing term such as "sandbox".
- Init/sidecar containers: ordering, shared volumes/network, per-container resource accounting.
- AI/inference: GPU vs CPU, model size/storage, cold-start and min replicas.

For dynamic sessions, establish pool management versus session data-plane permissions, identifier/lifecycle handling, ingress/egress policy and the supported code-execution/container mode. Do not execute user-provided code to demonstrate isolation or promise that a session removes the need for application authorization.

For GPU inference, inventory model weights/license, startup/download path, accelerator/runtime compatibility, concurrency and latency target. Check regional availability and capacity before recommending a profile. Route replica and profile sizing to `aca-performance-capacity`.

Sources to fetch: [jobs](https://learn.microsoft.com/en-us/azure/container-apps/jobs), [dynamic sessions](https://learn.microsoft.com/en-us/azure/container-apps/sessions), [workload profiles](https://learn.microsoft.com/en-us/azure/container-apps/workload-profiles-overview). Follow current links for the specific GPU/Functions feature before asserting support.
