# Isolated K3s Restore Lab Staging

> Historical record. Results and limitations describe this stage of the build. See the [Ansible overview](../README.md) for subsequent validation and recovery evidence.

The [staging playbook](../playbooks/k3s_restore_lab_stage.yml) checks the lab VM hostname and address before installing K3s. The command below describes the earlier v1.36.4 staging exercise. The [successful isolated drill](../../docs/etcd-restore-g2-evidence-2026-11-26.md) used v1.36.5 and a different snapshot from the historical reset example.

**Destructive example.** The separate [fresh-start playbook](../playbooks/k3s_restore_lab_fresh_start_v1365.yml) defaults to refusing a reset. On an approved, independently isolated disposable target, it requires an explicit `confirm_disposable_reset` decision and a `restore_snapshot` basename. Preflight checks the private recovery directory, token metadata and snapshot checksum before stopping K3s. It cannot confirm the token belongs to the snapshot. The installer is fetched at runtime and the installed binary is checked afterward. A failed installation can leave the disposable VM without K3s. It does not copy backups or restore the cluster. Review the [recovery runbook](../../docs/etcd-restore-g2-runbook.md) and confirm target identity, network isolation and recovery inputs independently before planning a drill.

## Target

- VM: k3s-restore-lab-01 (Proxmox VM 404)
- Temporary staging address: DHCP on vmbr0
- Restore network state: NIC disconnected before the restore command
- K3s version: v1.36.4+k3s1
- K3s state during staging: installed and checksum-verified, but stopped

## Safety Sequence

1. Run the staging playbook only while the VM is on the temporary vmbr0 staging network.
2. Copy the selected production snapshot and matching server-token backup to the VM.
3. Disconnect the VM NIC through the restore-lab OpenTofu environment.
4. Use the Proxmox console for the restore command and verification.
5. Do not connect the restored VM to vmbr1.

## Staging Command

~~~bash
ANSIBLE_HOST_KEY_CHECKING=True ansible-playbook \
  -i '192.168.0.182,' \
  -u ansible \
  --private-key ~/.ssh/homelab_ansible_ed25519 \
  ansible/playbooks/k3s_restore_lab_stage.yml
~~~
