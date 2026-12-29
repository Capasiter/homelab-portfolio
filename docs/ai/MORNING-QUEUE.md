# Open validation work

Check current worktree state with `git status --short --branch` before queueing changes.

Updated December 27, 2026. See [recorded results](SESSION_STATE.md) for prior work and the [roadmap](../roadmap.md) for the full test plan.

1. **Daily-driver setup and management access.** On December 27, the Omarchy desktop's Hermes default (`qwen3-coder:30b` through local Ollama) and a separate 9B Ollama check both passed. Codex is the default Omarchy agent and its ChatGPT login is present. Keep one large model loaded at a time. The three desktop roles are Omarchy workstation/local AI, Proxmox/K3s host, and Unraid/NFS; map exact access paths before using live services. This Omarchy shell has no `k3s` command or kubectl current context. Restore access through Lee's trusted management route; do not copy cluster credentials into this checkout or ChatGPT. The two laptops remain deferred. Per [D-026-8](DECISIONS.md), never back up Unraid or data stored on it.
2. **Alert quality.** Lee reports that ntfy currently reaches his phone at about six notifications per day, an acceptable volume after a much larger prior burst. This is operator-reported delivery and volume, not an alert inventory or delivery-counter check. Review live firing alerts, route order, and delivery attempts/failures in an authorized management session. The checked-in repeat intervals are examples, not verified live settings. No independent delivery path is established. Do not change a route or send a test without specific approval.
3. **Diagnostic evidence.** The synthetic replay is complete (928 cases, 0 false alarms, 0 missed alerts). An offline [K8sGPT finding template](K8SGPT-EVALUATION.md#finding-evidence-template) is prepared. Remaining work is one finding from an explicitly approved target with complete command, output, exit status and independent operator explanation. Do not assume the historical namespace still exists or create a condition without separate authorization.

Cloud provisioning and changes to live systems require separate review and approval.
