# Isolated K3s etcd restore evidence

> Historical evidence summary. This record preserves verified outcomes while omitting host and VM identifiers, backup artifact names, private paths, credential handling details, and executable commands.

## 2026-11-26 isolated restore

A K3s etcd snapshot was restored into a disposable isolated VM.

- The pinned K3s v1.36.5+k3s1 release checksum was verified.
- The restored K3s service was active, and the API `/readyz` endpoint returned `ok`.
- The isolated node reached `Ready` with control-plane and etcd roles.
- The expected `k8s-learning` and `storage-demo` namespaces were active.
- Required system images were imported locally, and kube-vip reached `Ready`.

## 2026-12-24 repeat restore

A more recent etcd snapshot was checksum-verified and restored into the isolated target.

- K3s v1.36.5+k3s1 started successfully; the pinned release checksum matched.
- The service was active with zero restarts, and `/readyz` returned `ok`.
- The restored node reached `Ready` with control-plane and etcd roles.
- Ten captured namespaces were active after restore.
- A temporary guest-local network adjustment was needed for etcd startup. It was limited to the disposable guest and did not change the lab network.
- The disposable restore environment and staged recovery materials were removed after validation.

## Scope and limits

These drills demonstrate etcd snapshot recovery and post-restore control-plane health checks in isolated disposable targets. They do not demonstrate application-volume recovery, uninterrupted service during a live VIP failover, physical-host high availability, or a production restore. No credential values, host addresses, VM identifiers, artifact names, private filesystem paths, or token-handling procedures are included.

For the separate application backup restore gap, see the [v0.10.0 release](https://github.com/Capasiter/homelab-portfolio/releases/tag/v0.10.0). For the bounded API VIP probe and its uncompleted live repeat, see the [VIP validation record](../ansible/docs/k3s-api-vip-validation.md).
