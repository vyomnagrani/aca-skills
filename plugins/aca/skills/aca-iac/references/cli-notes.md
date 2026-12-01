# CLI
- `az containerapp` commands can be supplied by CLI core and/or the containerapp extension, depending on version. Record both; do not assume installing the extension is always required or sufficient.
- Read: `show`, `list`, `revision list`, `logs show`, `env show`. Write: `create`, `update`, `up`, `revision copy`, `ingress traffic set` (label as changes).
- YAML apply: `az containerapp create/update --yaml` replaces/merges per documented behavior; verify before advising.

Use [the CLI reference](https://learn.microsoft.com/en-us/cli/azure/containerapp) and installed `--help` together. Extension upgrades, preview opt-in and provider registration change the user's environment; do not perform them silently as part of read-only triage. Include an explicit subscription on resource operations rather than changing `az account set`.
