# Isolated K3s control-plane recovery drill

The November 26 drill and the December 24 repeat passed on one isolated VM using K3s `v1.36.5+k3s1`; see the [recorded evidence](etcd-restore-g2-evidence-2026-11-26.md). The [failure investigation](etcd-restore-g2-diagnosis.md) explains why the earlier test used a compressed snapshot.

## Preconditions and stop conditions

1. Obtain approval for a disposable restore target. Confirm its identity from the virtualization console. Stop if any bridge, route, disk or cluster identity could connect it to the running cluster during recovery.
2. Check the [restore environment](../proxmox/opentofu/environments/restore-lab/README.md) and [staging constraints](../ansible/docs/k3s-restore-lab.md). Verify inputs before clearing any state. The historical fresh-start playbook has destructive steps and requires explicit confirmation plus a selected snapshot.
3. Stage the approved K3s binary, required offline images, a compressed snapshot and its sidecar. Check the binary version and both checksums. Verify the matching server token is present as an owner-only regular file. Never print, log, hash, or commit token contents. If Unraid NFS access must be opened for staging, use a separately approved host-specific read-only export entry, then remove it after staging and verify the original export client remains.
4. Disconnect the lab NIC for the offline phase. Confirm the Proxmox configuration says `link_down=1`, the guest has no default route, and K3s is stopped. The restore target must retain its expected IPv4 address on `eth0`: Flannel fails if the address disappears when the hypervisor link is disconnected. Assign the lab address locally to `eth0` while the Proxmox link remains down, then verify the guest still has no default route. Record VM identity, snapshot date and version privately. Stop on a mismatch.

## Reset and restart

Only an authorized operator may reset the disposable node. Stop K3s and preserve the old lab state under a dated path before resetting. Use the version-matched recovery procedure with the staged snapshot and protected token file; pass the token through a protected file/environment substitution, never as literal text. Do not combine cluster reset with cluster initialization. Preserve the reset exit code. A successful decompression alone is insufficient.

After a successful reset, start the isolated server normally with reset options removed. Keep it isolated through validation. If startup fails, inspect the current service log before retrying. A missing IPv4 address on `eth0` can prevent etcd from binding to the lab IP and prevent Flannel from starting. If old production nodes appear from snapshot state, remove only those stale Node objects inside the verified isolated copy; [K3s restore guidance](https://docs.k3s.io/cli/etcd-snapshot) notes that old nodes may need manual removal when restoring to a new host. If reset fails, preserve sanitized diagnostics and stop before retrying.

## Read-only validation on the restored server

```sh
sudo systemctl is-active k3s
sudo k3s kubectl --request-timeout=10s get --raw=/readyz
sudo k3s kubectl --request-timeout=10s get nodes
sudo k3s kubectl --request-timeout=10s get namespaces
```

Require an active service, a ready API, exactly the expected lab node in Ready state, the expected namespaces, and no default route. Record each exit code and any missing offline dependencies. A restored namespace alone cannot verify persistent files. Use the [separate volume procedure](application-restore-verifier.md) for those.

## Closeout

Keep the VM isolated. After validation, remove staged token/snapshot copies and any preserved pre-restore lab state according to the approved retention plan. Record the final NIC and guest IP state. A manually assigned guest address is runtime-only unless separately made persistent; after reboot, re-establish it while the Proxmox NIC remains disconnected. Never rejoin this test instance to the live cluster.
