# Isolated K3s control-plane recovery drill

The [November 26, 2026 drill](etcd-restore-g2-evidence-2026-11-26.md) passed on one isolated VM using K3s `v1.36.5+k3s1`. The [failure investigation](etcd-restore-g2-diagnosis.md) explains why the test used a compressed snapshot.

## Preconditions and stop conditions

1. Obtain approval for a disposable restore target. Confirm its identity from the virtualization console. Stop if any bridge, route, disk or cluster identity could connect it to the running cluster during recovery.
2. Check the [restore environment](../proxmox/opentofu/environments/restore-lab/README.md) and [staging constraints](../ansible/docs/k3s-restore-lab.md). Verify inputs before clearing any state. The historical fresh-start playbook has destructive steps and requires explicit confirmation plus a selected snapshot.
3. Stage the approved K3s binary, required offline images, a compressed snapshot and its sidecar. Check the binary version and both checksums. Verify the matching server token is present as an owner-only regular file. Never put its contents in a command, log, terminal transcript or issue.
4. Disconnect the lab NIC for the offline phase. Confirm the K3s service is stopped. Record VM identity, snapshot date and version privately. Stop on a mismatch.

## Reset and restart

Only an authorized operator may reset the disposable node. Use the version-matched recovery procedure with the staged snapshot and protected token file. Do not combine cluster reset with cluster initialization. Preserve the reset completion message and exit code. A successful decompression alone is insufficient.

After a successful reset, start the isolated server normally with reset options removed. Keep it isolated through validation. If reset fails, preserve sanitized diagnostics and stop before retrying.

## Read-only validation on the restored server

```sh
sudo systemctl is-active k3s
sudo k3s kubectl --request-timeout=10s get --raw=/readyz
sudo k3s kubectl --request-timeout=10s get nodes
sudo k3s kubectl --request-timeout=10s get namespaces
```

Require an active service, a ready API, exactly the expected lab node in Ready state and the expected namespaces. Record each exit code and any missing offline dependencies. A restored namespace alone cannot verify persistent files. Use the [separate volume procedure](application-restore-verifier.md) for those.

## Closeout

Keep the VM isolated. With explicit approval, stop the restored service and dispose of staged secrets and recovery artifacts according to the operator’s retention policy. Record the final NIC and VM state. Never rejoin this test instance to the live cluster.
