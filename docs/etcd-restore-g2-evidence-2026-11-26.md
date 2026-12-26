# G2 etcd restore drill evidence — 2026-11-26

## Result

**PASS for the isolated single-node restore-validation drill.** The isolated Proxmox restore target restored the selected etcd snapshot with K3s v1.36.5+k3s1, started successfully, and returned a Ready control-plane/etcd node. The VM remained isolated from the production cluster.

## Evidence captured

- Snapshot k3s-etcd-k3s-server-01-1795425327.zip from Unraid (private host address redacted); checksum verification returned OK.
- Restore target: isolated Proxmox VM running Ubuntu 24.04.4. Private guest and host addresses are redacted.
- K3s binary v1.36.5+k3s1; pinned download checksum returned OK.
- Restore log contained the expected completion message: Managed etcd cluster membership has been reset.
- Post-restore K3s service was active/running; /readyz returned ok.
- Restored namespaces k8s-learning and storage-demo were Active.
- Final restored node: isolated restore node Ready control-plane,etcd; private address redacted.
- Air-gapped system images and kube-vip were imported locally; kube-vip reached Ready.

## Scope and limits

This proves the isolated etcd restore path and basic control-plane recovery. It does not prove application-volume recovery, production-cluster health, multi-node rejoin, or live VIP failover.

## Follow-up

The [December 10 K8sGPT evaluation](ai/k8sgpt-local-model-evaluation-2026-12-10.md) records the subsequent read-only investigation and its limits.

## Evidence record format

The live session captured the following bounded checks without exposing credentials:

- **Command:** `ssh root@<Unraid-host> 'cd /mnt/user/k3s-backups/etcd/k3s-server-01/rolling && sha256sum -c k3s-etcd-k3s-server-01-1795425327.zip.sha256'`  
  **Output:** `k3s-etcd-k3s-server-01-1795425327.zip: OK`  
  **Exit code:** `0`  
  **Label:** `LIVE`
- **Command:** `qm guest exec 404 ...` restore invocation with the token supplied from the protected 0600 token file (credential omitted from this record).  
  **Output:** `Managed etcd cluster membership has been reset`  
  **Exit code:** `0`  
  **Label:** `LIVE`
- **Command:** `qm guest exec 404 -- /usr/local/bin/k3s kubectl --request-timeout=10s get nodes`  
  **Output:** `isolated-restore-node Ready control-plane,etcd ... v1.36.5+k3s1`  
  **Exit code:** `0`  
  **Label:** `LIVE`
- **Command:** `qm guest exec 404 -- /usr/local/bin/k3s kubectl --request-timeout=10s get namespaces`  
  **Output:** `k8s-learning Active`; `storage-demo Active`  
  **Exit code:** `0`  
  **Label:** `LIVE`

The restore command is intentionally represented without the token value to comply with the repository secret-handling rule.

## Repeat drill — 2026-12-24

**LIVE PASS for an isolated single-node restore from the latest rolling snapshot.** The target was an isolated Proxmox VM running Ubuntu 24.04.4. Its network interface remained disconnected throughout restore and validation; it had no default route.

- Selected snapshot: `k3s-etcd-k3s-server-01-1798104101.zip`, the December 24 rolling snapshot. Its Unraid sidecar check and the staged-copy check both returned `OK` (exit 0).
- K3s binary: `v1.36.5+k3s1`; SHA-256 matched the pinned release checksum `d73847bcd3c5fccef0115b372e2f9a91f3032dc84bbf71518a4617565294d313`.
- The matching token was staged as a root-owned `0600` file. A private equality check against the token from the prior lab restore passed; no token content or digest was printed. The staged token copy was removed after validation.
- The reset command exited 0. The prior lab state was preserved during the attempt and removed after the new restore passed.
- With the Proxmox link disconnected, the guest initially had no IPv4 address on `eth0`. K3s could not bind etcd on port 2380; Flannel also requires IPv4 on `eth0`. Assigning a temporary /32 address to `eth0` inside the guest, while retaining the disconnected interface and no default route, allowed the isolated server to start. This address assignment was runtime-only and is not persistent across a guest reboot.
- Final K3s service state: `active/running`, `NRestarts=0`. `/readyz` returned `ok` (exit 0). Final `get nodes -o wide` showed only the isolated restore node Ready with control-plane and etcd roles, running K3s `v1.36.5+k3s1`; its private address is redacted. The snapshot initially carried three old production Node objects; those objects were removed only inside the isolated restore after the lab node was Ready.
- Captured namespaces were Active: `app-restore-drill-20261211`, `argocd`, `default`, `k8s-lab`, `k8s-learning`, `kube-node-lease`, `kube-public`, `kube-system`, `monitoring`, and `storage-demo`.
- A temporary host-specific read-only NFS export entry for `the isolated guest address` was added to stage recovery files, then removed. The existing `.162` export remained. The staged restore directory and prior lab state were removed after validation.

This repeat validates restoration of current etcd state into one isolated K3s server. It does not validate production failover, multi-node rejoin, application-volume recovery, or recovery after Unraid loss. Because guest networking was temporary, a VM reboot will require re-establishing the isolated network configuration before K3s can start.
