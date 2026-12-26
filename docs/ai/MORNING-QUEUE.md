# Open validation work

Check current worktree state with `git status --short --branch` before queueing changes.

Updated December 25, 2026. See [recorded results](SESSION_STATE.md) for prior work and the [roadmap](../roadmap.md) for the full test plan.

1. **Recovery coverage.** The December 24 repeat etcd restore passed in the isolated restore target. On December 25, the reviewed RECON-002 refresh, local backup test, encrypted Unraid export, and current isolated recovery check all passed. The refreshed export matched the latest local Engineering and Homelab snapshots. Open work: independent workstation recovery and key retrieval, recovery after Unraid loss (application data and its backups share that host), and reboot-persistent networking for the isolated restore target. The December 23 export-verifier failure remains unexplained because its output was not captured.
2. **Alert quality.** Verify the installed receiver privately and review firing alerts, repeat intervals and delivery counts. The public examples pass, but current phone delivery and an independent path remain unverified. Obtain approval before changing a route or sending a test.
3. **Diagnostic evidence.** The synthetic replay is complete (928 cases, 0 false alarms, 0 missed alerts). An offline [K8sGPT finding template](K8SGPT-EVALUATION.md#finding-evidence-template) is prepared. Remaining work is one finding from an explicitly approved target with complete command, output, exit status and independent operator explanation. Do not assume the historical namespace still exists or create a condition without separate authorization.

Cloud provisioning and changes to live systems require separate review and approval.
