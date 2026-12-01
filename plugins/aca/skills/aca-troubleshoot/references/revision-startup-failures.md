# Revision provisioning / startup failures

Branches:
1. Validation error on create/update: read the exact message; check secret/identity/volume/registry references exist, names match, resource combinations valid for the profile.
2. Provisioned but never Ready: probes failing (startup probe path/port), app listens on wrong port or 127.0.0.1, app crashes on boot (console logs).
3. "Stuck" Provisioning: image pull (see image-pull-failures), quota/capacity, subnet exhaustion or delegation issues, storage mount failures.
4. Previously working, now failing: diff the revision templates (`revision show` of good vs bad), check secret rotation, identity role changes, registry changes, network/DNS changes.
5. Environment-level problem: other apps in the same environment failing too? Check environment provisioning state, VNet/NSG/UDR changes.

Verify current quota and subnet requirements in docs (see aca-cost-quotas, aca-networking) before stating numbers.
