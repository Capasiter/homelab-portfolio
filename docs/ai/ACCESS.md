# Infrastructure access boundaries

Run [offline checks](../../README.md#run-a-check-locally) from a local checkout. They require no access to the lab. The public [example inventory](../../ansible/inventory/hosts.example.yml) illustrates the host groups used by the playbooks.

## Live inspection

| Scope | Evidence to collect | Keep private |
| --- | --- | --- |
| Virtualization host | Guest inventory, job outcomes and backup dates | Management routes, credentials and session data |
| Kubernetes | Readiness, resource conditions and events | Kubeconfig, tokens and unfiltered logs |
| Storage | Archive age, checksums and file metadata | Backup contents, keys and access details |
| Monitoring | Alert counts, severity and delivery failures | Receiver URLs and notification payloads |

Connection commands and host-specific troubleshooting belong in the operator’s private runbook. Use a trusted management session and verify host identities before collecting evidence. A failed connection from one workstation cannot establish a service outage.

## Credentials

- When a **sudo or SSH password/passphrase prompt** appears, the agent **stops and tells Lee exactly
  which prompt is waiting**. **Lee types it at the keyboard.**
- **Never** ask Lee to paste, dictate, save, print, or place a credential in chat, a command, a
  report, or a handoff.
- **Never** read, print, hash, copy, or expose the real K3s token or kubeconfig credentials.

## Change control

Live inspection defaults to read-only. Applying manifests, restarting workloads, sending test alerts, changing network settings or creating backups requires specific authorization.
