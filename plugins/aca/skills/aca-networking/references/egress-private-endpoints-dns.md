# Egress, private endpoints, DNS
- Default outbound vs controlled egress: UDR to firewall/NVA requires allowing documented platform FQDNs/service tags (fetch current list); NAT gateway for stable outbound IP (verify support per environment type).
- Private endpoints to Azure PaaS: need private DNS zone linked to the environment VNet; verify resolution from inside the container (`nslookup` via console exec if permitted) vs expected private IP.
- Private endpoint to the environment itself (inbound private access): verify current feature status and prerequisites.
- Custom DNS servers: forward Azure private zones and keep platform names resolvable.
- Symptom hypotheses, not conclusions: timeout may involve route/firewall, unreachable service or application saturation; NXDOMAIN may involve missing records/forwarding; an unexpected public IP may indicate split-DNS configuration; TLS errors may involve SNI, trust, time or interception. Correlate each with the actual path and error.

Read [networking](https://learn.microsoft.com/en-us/azure/container-apps/networking) for the current supported environment and egress options. Draw inbound private access and outbound dependency access separately. Inspect DNS answers from the failing source network and account for custom resolvers, forwarding and zone links. Exec from a container needs approval; use already-authorized network evidence when possible.
