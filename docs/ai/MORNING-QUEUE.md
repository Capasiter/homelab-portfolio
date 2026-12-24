# Open validation work

Check current worktree state with `git status --short --branch` before queueing changes.

Updated December 21, 2026. See [recorded results](SESSION_STATE.md) for prior work and the [roadmap](../roadmap.md) for the full test plan.

1. **Recovery coverage.** Compare guest inventory with available backups. Test independent key retrieval and a separate-target restore. Retain local worktrees until their unpublished changes have been reconciled individually.
2. **Alert quality.** Verify the installed receiver privately and review firing alerts, repeat intervals and delivery counts. The public examples pass, but current phone delivery and an independent path remain unverified. Obtain approval before changing a route or sending a test.
3. **Diagnostic evidence.** The synthetic replay is complete (928 cases, 0 false alarms, 0 missed alerts). Remaining work is one controlled live or isolated K8sGPT finding with complete command, output, exit status and independent operator explanation.

Cloud provisioning and changes to live systems require separate review and approval.
