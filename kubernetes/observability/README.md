# K3s Observability

This directory contains the version-pinned and resource-tuned observability configuration for the three-server K3s homelab.

## Purpose

The monitoring stack provides cluster, node, and workload visibility using Prometheus, Grafana, Alertmanager, kube-state-metrics, and node-exporter.

This foundation will later support controlled incident testing and isolated, read-only AI-assisted incident analysis.

## Versions

- Kubernetes distribution: K3s `v1.36.2+k3s1`
- Helm CLI: `v4.2.4`
- kube-prometheus-stack chart: `88.3.0`
- Prometheus Operator: `v0.93.0`

## Architecture

```mermaid
flowchart TD
    Sources["Cluster metrics sources"]
    Node["node-exporter"]
    State["kube-state-metrics"]
    API["Kubernetes API + kubelet"]
    Prom["Prometheus"]
    Grafana["Grafana dashboards"]
    Alerts["Alertmanager"]

    Sources --> Node
    Sources --> State
    Sources --> API
    Node --> Prom
    State --> Prom
    API --> Prom
    Prom --> Grafana
    Prom --> Alerts

    classDef source fill:#F1F5F9,stroke:#475569,color:#111827,stroke-width:2px,font-size:16px
    classDef control fill:#DBEAFE,stroke:#2563EB,color:#111827,stroke-width:2px,font-size:16px
    classDef healthy fill:#DCFCE7,stroke:#16A34A,color:#111827,stroke-width:2px,font-size:16px
    classDef action fill:#FEF3C7,stroke:#D97706,color:#111827,stroke-width:2px,font-size:16px

    class Sources,Node,State,API source
    class Prom control
    class Grafana healthy
    class Alerts action
```

- **Prometheus** collects and stores time-series metrics.
- **Grafana** queries Prometheus and visualizes the results.
- **Alertmanager** manages active alerts, grouping, silences, and routing.
- **kube-state-metrics** exposes Kubernetes object state such as desired and available replicas.
- **node-exporter** exposes operating-system and hardware metrics from every K3s server.
- **Prometheus Operator** converts custom resources into managed Prometheus and Alertmanager workloads.

## Configuration

- `namespace.yaml` declaratively creates the `monitoring` namespace.
- `kube-prometheus-stack-values.yaml` contains resource limits, retention, storage, and K3s-specific monitoring decisions.
- Grafana credentials are stored in the separately managed `monitoring-grafana-admin` Kubernetes Secret.
- The checked-in webhook destinations use the reserved `.invalid` domain. Keep real destinations outside Git and rotate any previously published topic.

## Resource and Storage Plan

| Component | CPU request | CPU limit | Memory request | Memory limit | Storage |
|---|---:|---:|---:|---:|---:|
| Prometheus | 250m | 1 core | 512Mi | 1536Mi | 10Gi |
| Grafana | 100m | 500m | 128Mi | 512Mi | 2Gi |
| Alertmanager | 25m | 200m | 64Mi | 256Mi | 1Gi |
| Prometheus Operator | 100m | 500m | 128Mi | 256Mi | None |
| kube-state-metrics | 25m | 200m | 64Mi | 128Mi | None |
| node-exporter | 10m | 100m | 32Mi | 64Mi | None |

Prometheus retains metrics for seven days with an 8 GiB retention-size cap.

## K3s-Specific Decisions

Live socket inspection showed these endpoints were network-accessible:

- Kubernetes API server: `6443`
- Kubelet: `10250`

These metrics endpoints listened only on node loopback:

- Controller manager: `10257`
- Scheduler: `10259`
- Kube-proxy: `10249`
- Etcd metrics: `2381`

The loopback-only component monitors and their associated default rules are disabled. This prevents unreachable scrape targets and false alerts without weakening the K3s defaults by exposing additional ports.

## Validation

Render the pinned chart without changing the cluster:

```bash
helm template monitoring prometheus-community/kube-prometheus-stack \
  --version 88.3.0 \
  --namespace monitoring \
  --include-crds \
  --values kubernetes/observability/kube-prometheus-stack-values.yaml
```

For a live installation, supply a private Helm values file with the complete `alertmanager.config.receivers` list, including the quoted `"null"` receiver. Helm replaces lists as a unit. Replace all three placeholder URLs there and protect the file and rendered output. Set `PRIVATE_VALUES` to its path before using this example. The historical ConfigMap omits the Watchdog exclusion. Its former deployment script exits before contacting any system. Run `python3 scripts/check-alert-examples.py` from the repository root with PyYAML installed to verify the public receiver examples.

Deploy or upgrade the pinned stack with rollback on failure:

```bash
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \
  --version 88.3.0 \
  --namespace monitoring \
  --values kubernetes/observability/kube-prometheus-stack-values.yaml \
  --values "${PRIVATE_VALUES:?Specify a private values file}" \
  --atomic \
  --wait \
  --wait-for-jobs \
  --timeout 15m \
  --history-max 10
```

Inspect live resources:

```bash
sudo k3s kubectl -n monitoring get pods -o wide
sudo k3s kubectl -n monitoring get pvc -o wide
sudo k3s kubectl top nodes
sudo k3s kubectl -n monitoring top pods --containers
```

## Automated Validation

[GitHub Actions run 20](https://github.com/Capasiter/homelab-portfolio/actions/runs/32668970647) completed successfully on August 23, 2026. The OpenTofu validation, Ansible validation, and Kubernetes observability validation jobs all passed. The observability job validated the pinned Helm configuration and Kubernetes manifests without using live-cluster credentials.

## Initial Live Validation

Validated on August 16, 2026:

- Helm release `monitoring` deployed successfully at revision 1.
- All monitoring containers became Ready.
- No monitoring pod restarts were observed.
- One node-exporter pod ran on each K3s server.
- Prometheus, Grafana, and Alertmanager PVCs were Bound.
- Cluster CPU utilization remained approximately 2–3%.
- Node memory utilization remained approximately 53–57%.
- Grafana displayed live cluster, namespace, and workload metrics.
- PromQL `min(up)` returned `1`, confirming all discovered targets were healthy.
- `web-demo` desired replicas returned `3`.
- `web-demo` available replicas returned `3`.

## Learning Queries

Confirm scrape health:

```promql
up
```

Confirm that every discovered target is healthy:

```promql
min(up)
```

Show desired `web-demo` replicas:

```promql
kube_deployment_spec_replicas{namespace="k8s-learning", deployment="web-demo"}
```

Show available `web-demo` replicas:

```promql
kube_deployment_status_replicas_available{namespace="k8s-learning", deployment="web-demo"}
```

A difference between desired and available replicas indicates that Kubernetes has not yet reached the declared state.

## Black-box Application Monitoring

`blackbox-exporter.yaml` deploys the version-pinned Blackbox Exporter, its HTTP probing configuration, and an internal ClusterIP service in the `monitoring` namespace.

`web-demo-availability.yaml` defines a Prometheus Operator `Probe` and `PrometheusRule`. Prometheus runs the `http_2xx` probe every 30 seconds against the internal `web-demo` service. The `WebDemoUnavailable` alert enters the firing state after one continuous minute of failed probes.

The exporter is limited to 100m CPU and 128Mi memory, runs as a non-root user, drops all Linux capabilities, uses a read-only root filesystem, and does not mount a Kubernetes service-account token.

### Controlled Availability Test

Validated on August 23, 2026:

| Stage | Desired replicas | Probe HTTP status | `probe_success` | Alert state |
|---|---:|---:|---:|---|
| Healthy baseline | 3 | 200 | 1 | Inactive |
| Controlled outage | 0 | 0 (no response) | 0 | Pending, then firing |
| Recovered | 3 | 200 | 1 | Inactive |

- Blackbox Exporter successfully resolved and probed `web-demo.k8s-learning.svc.cluster.local`.
- Scaling `web-demo` from three replicas to zero caused subsequent black-box probes to fail.
- `WebDemoUnavailable` transitioned from inactive to pending and then firing after its one-minute hold period.
- The Prometheus rule remained healthy with no evaluation errors.
- Restoring three replicas scheduled one Ready pod on each K3s server with zero restarts.
- Prometheus observed `probe_success = 1` after recovery.
- The alert returned to inactive with no active alert instances.

## Current Limitations

- Prometheus, Grafana, and Alertmanager each run as a single replica.
- Persistent storage uses node-local `local-path` volumes.
- Local-path volumes cannot be expanded and are unavailable if their assigned node is offline.
- Loopback-only K3s component metrics are intentionally not collected.
- Grafana is accessed through a local SSH tunnel rather than a public ingress.
- Alert delivery is tiered by severity and sends to a single ntfy topic; there is no redundant delivery path, acknowledgement workflow, or on-call escalation yet.
- Blackbox Exporter currently runs as a single replica.
- Availability probing currently covers only the internal `web-demo` service.

## Alert Delivery (ntfy)

Alertmanager routes alerts to an [ntfy](https://ntfy.sh) topic by severity, using `webhook_configs` (Alertmanager POSTs the alert JSON to the topic URL; ntfy renders the push). The topic name is a random string and is treated like a password.

| Severity | Receiver | repeat_interval | Notes |
|---|---|---|---|
| `critical` | `ntfy-critical` | 1h | 10s group wait |
| `warning` | `ntfy-warning` | 8h | Batched, lower urgency |
| Other, including `info` | `ntfy-default` | 4h | Fallback after a 30s group wait |
| `Watchdog` | `"null"` | — | Always-firing pipeline self-test; routed to a no-op receiver so it does not page |

The first route sends **Watchdog** to a quoted `"null"` receiver with no webhook. An unquoted YAML null is not a receiver name. The remaining routes change grouping and repeat intervals. They do not set phone priority or bypass Do Not Disturb.

A historical test alert reached the phone. On December 27, Lee reported current ntfy phone delivery at about six notifications per day, an acceptable volume after a much larger prior burst. This is an operator-reported observation, not a live alert inventory or delivery-counter check. To investigate notification volume, compare the installed route order with the Helm values, then check firing alerts by name and severity. Unmatched alerts reach the default webhook, and all three webhooks send resolved notifications. These are possible sources of volume. A running Alertmanager pod alone cannot confirm delivery or the cause of a notification burst.

## Next Steps

1. Add acknowledgement and on-call escalation for `critical` alerts.
2. Evaluate Blackbox Exporter redundancy and alert when the expected probe time series disappears.
3. Expand controlled testing to partial replica loss, node and network failure, slow responses, and intermittent errors.
4. Capture timestamped evidence to measure detection, firing, notification, and recovery latency.
