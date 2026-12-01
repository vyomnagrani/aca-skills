# Ingress, custom domains, certificates
Checks: ingress enabled; external vs internal; target port; transport (auto/http/http2/tcp); allowInsecure; IP restrictions; CORS; client certificates; sticky sessions; request timeout (verify value).
Custom domains: DNS records required (CNAME/TXT validation; apex domains need different handling - verify), managed certificate prerequisites and limitations, bring-your-own certificate (Key Vault) behavior, binding status, certificate renewal.
Internal environments: default domain resolves to a private static IP; create private DNS zone + records (wildcard or per-app) linked to consumer VNets.

Inspect the effective ingress configuration and domain binding before proposing edits. Separate DNS ownership validation, certificate issuance, certificate binding and renewal: success in one does not prove the others. Never ask for a private key or print a certificate password.

Use the [ingress overview](https://learn.microsoft.com/en-us/azure/container-apps/ingress-overview) and [custom domains and certificates](https://learn.microsoft.com/en-us/azure/container-apps/custom-domains-certificates) as starting points, following the current managed-certificate/private-network guidance for the actual topology.
