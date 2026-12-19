# G2 etcd restore drill evidence — 2026-11-26

## Result

**PASS for the isolated single-node restore-validation drill.** VM 404 (k3s-restore-lab-01) restored the selected etcd snapshot with K3s v1.36.5+k3s1, started successfully, and returned a Ready control-plane/etcd node. The VM remained isolated from the production cluster.

## Evidence captured

- Snapshot k3s-etcd-k3s-server-01-1795425327.zip from Unraid 192.168.0.102; checksum verification returned OK.
- Restore VM: Proxmox VM 404, Ubuntu 24.04.4, guest address 192.168.0.182; Proxmox host 192.168.0.202.
- K3s binary v1.36.5+k3s1; pinned download checksum returned OK.
- Restore log contained the expected completion message: Managed etcd cluster membership has been reset.
- Post-restore K3s service was active/running; /readyz returned ok.
- Restored namespaces k8s-learning and storage-demo were Active.
- Final restored node: k3s-restore-lab-01 Ready control-plane,etcd with internal IP 192.168.0.182.
- Air-gapped system images and kube-vip were imported locally; kube-vip reached Ready.

## Scope and limits

This proves the isolated etcd restore path and basic control-plane recovery. It does not prove application-volume recovery, production-cluster health, multi-node rejoin, or live VIP failover.

## Next step

Proceed to one read-only K8sGPT evaluation against the isolated restored cluster. Do not permit autonomous live-cluster changes.

**Update (2026-12-03, DOC):** Basic K8sGPT scan completed against this cluster (40 problems, no execution errors). Explain mode interrupted (exit 130). See `docs/ai/K8SGPT-EVALUATION.md` for the full record.

## Evidence record format

The live session captured the following bounded checks without exposing credentials:

- **Command:** `ssh root@192.168.0.102 'cd /mnt/user/k3s-backups/etcd/k3s-server-01/rolling && sha256sum -c k3s-etcd-k3s-server-01-1795425327.zip.sha256'`  
  **Output:** `k3s-etcd-k3s-server-01-1795425327.zip: OK`  
  **Exit code:** `0`  
  **Label:** `LIVE`
- **Command:** `qm guest exec 404 ...` restore invocation with the token supplied from the protected 0600 token file (credential omitted from this record).  
  **Output:** `Managed etcd cluster membership has been reset`  
  **Exit code:** `0`  
  **Label:** `LIVE`
- **Command:** `qm guest exec 404 -- /usr/local/bin/k3s kubectl --request-timeout=10s get nodes`  
  **Output:** `k3s-restore-lab-01 Ready control-plane,etcd ... v1.36.5+k3s1`  
  **Exit code:** `0`  
  **Label:** `LIVE`
- **Command:** `qm guest exec 404 -- /usr/local/bin/k3s kubectl --request-timeout=10s get namespaces`  
  **Output:** `k8s-learning Active`; `storage-demo Active`  
  **Exit code:** `0`  
  **Label:** `LIVE`

The restore command is intentionally represented without the token value to comply with the repository secret-handling rule.
