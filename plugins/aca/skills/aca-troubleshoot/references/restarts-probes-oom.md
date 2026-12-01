# Restarts, probes, exit codes, OOM

- 137 = SIGKILL (OOM kill, failed liveness kill, or eviction). Needs correlation: memory working-set metric near limit? system log reason? probe failures just before?
- 139 = segfault; 1/other = application error: read console logs.
- Probes: startup vs liveness vs readiness; check path/port/scheme, timeoutSeconds, periodSeconds, failureThreshold, initialDelaySeconds. Slow-starting apps need a startup probe (verify current probe options in the health-probes doc).
- Resource limits: CPU/memory combinations allowed per profile; verify current table in docs.
- Graceful shutdown: SIGTERM handling and termination grace period (verify default in docs).
- Memory leak suspicion: trend memory over time across restarts; recommend profiling in a non-prod replica; do not claim leak from a single restart.
