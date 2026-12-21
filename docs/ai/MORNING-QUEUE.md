# Open validation work

Updated December 20, 2026. See [recorded results](SESSION_STATE.md) for prior work and the [roadmap](../roadmap.md) for the full test plan.

File counts re-derived via `git status`: **0 modified + 0 untracked = 0**.

1. **Recovery coverage.** Compare guest inventory with available backups. Test independent key retrieval and a separate-target restore. Retain local worktrees until their unpublished changes have been reconciled individually.
2. **Alert quality.** Verify receiver configuration privately and review firing alerts, repeat intervals and delivery counts. Obtain approval before changing a route or sending a test.
3. **Diagnostic evidence.** Capture one controlled K8sGPT finding in isolation with command, output, exit status and an independent explanation. Keep live workloads out of fault injection tests.

Cloud provisioning and changes to live systems require separate review and approval.
