# Open validation work

Check current worktree state with `git status --short --branch` before queueing changes.

Updated December 24, 2026. See [recorded results](SESSION_STATE.md) for prior work and the [roadmap](../roadmap.md) for the full test plan.

1. **Recovery coverage.** The December 24 repeat etcd restore passed in isolated VM 404 using the latest rolling snapshot; checksum, API readiness, and the single lab node were verified. The temporary Unraid export and staged token/snapshot copies were removed. The lab IP assignment is runtime-only; safe persistence across VM reboot remains open. Also open: recovery after Unraid loss (application data and backups share that host), independent workstation recovery, and independent key retrieval. Three encrypted Engineering/Homelab workspace exports are verified on read-only NTFS, but they do not prove K3s or application recovery. A human decision is still required before any NTFS remount or additional copy. One export-verifier failure on December 23 was followed by successful exports and restore; its cause is unknown.
2. **Alert quality.** Verify the installed receiver privately and review firing alerts, repeat intervals and delivery counts. The public examples pass, but current phone delivery and an independent path remain unverified. Obtain approval before changing a route or sending a test.
3. **Diagnostic evidence.** The synthetic replay is complete (928 cases, 0 false alarms, 0 missed alerts). Remaining work is one controlled live or isolated K8sGPT finding with complete command, output, exit status and independent operator explanation.

Cloud provisioning and changes to live systems require separate review and approval.
