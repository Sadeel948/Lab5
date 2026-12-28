# Estimated monthly cost on AKS (North Europe, pay-as-you-go, 730 hours)

| Item | Calculation | USD/month |
|---|---|---|
| 2 x Standard_B2s_v2 nodes (2 vCPU, 8 GiB) | 2 x 0.10 x 730 | 146 |
| 2 x OS disks | estimate | 19 |
| Standard load balancer | estimate | 18 |
| Public IP | estimate | 4 |
| AKS control plane (Free tier) | no charge | 0 |
| **Total** | | **about 187** |

With the Standard tier (uptime SLA), add about 73, for about 260.

## Assumptions
- Two nodes run all month, hosting the API (2 to 6 pods), Argo CD, Envoy Gateway, Prometheus and Grafana.
- The HPA adds pods, not nodes. More nodes would need the cluster autoscaler.
- Excludes data transfer, log ingestion, persistent volumes and taxes. The image stays on GHCR.

## Trade-offs
- Burstable nodes are cheap, but sustained load can use up CPU credits and raise latency.
- One node would save about 83, but a node failure would stop the service.
