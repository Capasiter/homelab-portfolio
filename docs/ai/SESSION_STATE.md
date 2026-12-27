# Session state

**Last updated:** 2026-12-27 (America/Chicago)

## Current state

- `DOC` A controlled G1 notification reached the phone. Public receiver examples use placeholders. Current delivery requires separate verification.
- `DOC` On December 27, Lee reported that ntfy currently reaches his phone at about six notifications per day, which is acceptable after a much larger prior burst. This is an operator-reported delivery/volume observation, not a count of firing alerts or Alertmanager delivery attempts. The checkout has no Kubernetes current context, so live alerts, delivery failures, and installed route settings could not be inspected. No independent delivery path is established. No route was changed and no test notification was sent.
- `LIVE` On December 27, the Omarchy desktop identified both RTX 3060 GPUs and ran local inference through Hermes' existing Ollama provider (`qwen3-coder:30b`); a direct Ollama check with `homelab-qwen35:9b`, 2K context and thinking disabled also passed. The 30B model used about 22 GiB across both GPUs and was stopped afterward. LM Studio had previously occupied about 19 GiB and was unloaded by Lee. Keep one large model loaded at a time. Omarchy's default coding agent is Codex and `codex login status` reported ChatGPT login. Codex's separate Ollama open-source-provider smoke test with the 9B model failed on a model-template message-order error; the Hermes local path is verified. This shell has no local `k3s` binary and `kubectl config current-context` is unset; K3s health remains unknown.
- `DOC` The first G2 isolated etcd restore passed in the isolated restore VM on 2026-11-26. A repeat using the December 24 rolling snapshot also passed; see the [repeat-drill evidence](../etcd-restore-g2-evidence-2026-11-26.md#repeat-drill--2026-12-24).
- `CI` Historical G3 full-volume application backup implementation and PR #90's fresh-PVC restore passed checksum, UID, GID, and mode verification. The source was Unraid-hosted data; this is preserved as prior evidence, not current approved work under D-026-8.
- `CI` PR #91 adds a repeatable read-only application restore verifier with eight fixture outcomes.
- `CI` PR #92 records the bounded Hermes and K8sGPT evaluations with their human-adjudicated limits.
- `CI` Historical PR #93 records an unattended VM401 application backup: the timer fired, the service exited 0, artifact checksum and independent verification passed, and three rolling backups were retained. This does not establish current timer state or authorize further runs.
- `DOC` The initial read-only K8sGPT run produced unsafe ConfigMap advice without a captured exit code. A repeat scan exited 0 with no problems detected. Phase 6.5 still needs one controlled diagnostic finding with complete evidence.
- `DOC` Hermes reviewed the PR #91 staged diff with `qwen3.5-9b`. Human adjudication confirmed 0 of 4 claimed bugs; one claim prompted an additional regression fixture.
- `DOC` A corrected overnight Hermes audit completed 12 read-only tasks against pinned commit `7405c7b`. Human review found multiple false positives and contradictory claims; none were applied.
- `DOC` Historical application-volume backup evidence placed application data and its archive copies on one physical Unraid system; it does not establish the present archive contents or timer state.

- `DOC` The operating model was published in PR #94.
- `CI` PR #98 added the [offline diagnostics replay](../../labs/diagnostics/README.md). The 928 cases test reviewed rules against synthetic inputs.
- `CI` The offline diagnostics replay passes 24 age-regression checks and 928 synthetic cases: 60 expected alerts, 0 false alarms, and 0 missed alerts.
- `CI` The safe local demo (`./demo.sh`) runs the applied-learning checks and PVC validator without live-cluster access; current result is 6/6 checks passing and 14 fixture cases passing.
- `CI` Public Alertmanager receiver examples pass `python3 scripts/check-alert-examples.py`. This validates placeholders and configuration examples only; it does not prove current phone delivery.
- `DOC` The [December 20 workstation check](OMARCHY-WORKSTATION.md#encrypted-backup-check) records a scheduled encrypted export, an isolated restore and a manual follow-up. Independent workstation recovery remains untested.
- `DOC` On December 24, `./demo.sh` exited 0 (6/6 checks, 14 fixtures), `python3 -IB labs/diagnostics/check.py` exited 0 (928 synthetic cases, 24 age-regression checks), and `python3 scripts/validate-backup-artifacts.py --self-test` exited 0 (24 synthetic checks). These are local/offline results, not live-cluster evidence.
- `DOC` On December 25, `python3 -IB scripts/test_api_vip_probe.py -v` exited 0 with five offline tests. The suite uses a stub SSH command and checks the help path, invalid inputs, successful requests, preservation of existing output, and intermittent failures. The infrastructure validation workflow now runs the suite; this local change has not yet produced a GitHub Actions result.
- `DOC` On December 25, local Ansible validation passed for the example inventory graph, seven playbook syntax checks, `shellcheck` on the K3s backup script, and both localhost-only systemd template render checks. Template fixtures were written under `/tmp`. OpenTofu formatting could not run because the local `mise` shim has no OpenTofu version selected; `ansible-lint` is not installed. These checks do not replace the pinned GitHub workflow.
- `DOC` Offline K8sGPT preparation added a finding-evidence template and clarified the queue gate. It does not confirm a current cluster, namespace, or finding and authorizes no cluster query or change.
- `DOC` On December 25, Lee set the hard rule in [D-026-8](DECISIONS.md): never back up Unraid or data stored on it. Unraid may receive approved backups from other systems; Unraid-hosted data is not promised recoverable after loss of that host.
- `DOC` D-026-8 also supersedes the historical application-volume backup procedures in [STORAGE-RECOVERY-PLAN.md](STORAGE-RECOVERY-PLAN.md) and [g3-pvc-full-volume-design.md](../g3-pvc-full-volume-design.md). Earlier evidence records an unattended K3s application archive whose source data was on Unraid. This docs-only update did not inspect or stop any live timer; do not infer it is disabled. No further such backup run or live timer change is authorized by this documentation work.
- `DOC` A read-only status check for `k3s-app-backup.timer` could not be issued from this checkout: `ansible.cfg` expects a private `inventory/hosts.yml`, which is absent. No private SSH settings, credentials, or tokens were accessed, and no live query was run. Resume only from Lee's trusted management session.
- `DOC` Lee tried the documented bastion route from `wickedomarchy-asus`; public-key authentication was denied by the bastion for user `k3s-jump` before reaching `k3s-server-01`. The timer status remains unknown. No key material was inspected and no live service command or change occurred.
- `DOC` On December 25, the first read-only SSH attempt through `pve-k3s-bastion` stopped locally: the SSH client rejected `/etc/ssh/ssh_config.d/20-omarchy-keepalive.conf` with `Bad owner or permissions`; metadata showed owner/group `nobody:nobody`, mode `0644`. Using the existing per-user SSH config to bypass that system file reached the bastion, which returned `Permission denied (publickey)` for user `k3s-jump` before forwarding to `k3s-server-01`. No key material or credential contents were inspected, and no authentication settings or permissions were changed. The target was not reached and no timer/service query ran. Timer enabled/active state, last and next run times, and the latest run result remain unknown.
- `DOC` Repository configuration (not a live-state observation) defines `k3s-app-backup.service` as a root oneshot that archives `/mnt/k3s-app-data`, mounted from the Unraid application export, into `/mnt/k3s-backups/applications/storage-demo/rolling/`. Its timer template schedules daily at 03:45 with up to 10 minutes randomized delay. The latest run recorded in repository evidence is the historical December 11, 2026 run; it succeeded, but this does not establish the most recent live run. These source/destination settings describe the historical job and conflict with D-026-8; do not run or deploy them.
- `LIVE` On December 24, `local artifact-inventory script` exited 0 and saved a private read-only inventory. It found an etcd baseline plus three rolling snapshots, token-backup metadata, and an application baseline plus three rolling archives. All four etcd snapshot sidecars, all four application artifact sidecars, and all four application tar-list checks passed. Token contents were not read by the inventory; a separate root-client open check from `k3s-server-01` passed. The inventory alone did not test token integrity or restore correctness; the later isolated restore is recorded separately below.
- A temporary /32 address was assigned to the isolated guest's `eth0` at runtime so Flannel could start. Re-establish it after a guest reboot; this setting is not persistent.
- `LIVE` `journalctl --user` records three digest-verified encrypted Engineering/Homelab exports on the read-only NTFS recovery volume and a successful isolated restore of the latest workspace bundle. This supports workstation/repository recovery only; it does not prove recovery of K3s etcd or Unraid-backed application data.
- `LIVE` On December 25, the local `portable-backup --test` passed after a reviewed RECON-002 refresh. The encrypted workspace bundle was exported to Unraid and passed the current isolated recovery check: 1,163 Engineering files, queue integrity, 32 historical RECON-001 copies, Git integrity for both repositories, and 1,250 Homelab files. The decrypted export matched the latest local snapshots byte for byte. This validates the workstation/repository bundle stored on Unraid; independent recovery after losing Unraid remains unverified. The NTFS copy remains read-only and still contains the prior December 24 export.
- `DOC` One Unraid export attempt failed during local verification on December 23 at 00:40 CST; its output was not captured, so that cause remains unknown. The December 25 export failed because current Homelab HEAD no longer matched the older RECON-002 baseline. RECON-002 was refreshed after review, its prior manifest was preserved, and the local test, export, and current recovery check then passed.

## Recovery limits

The single-node etcd restore now has a December 24 repeat against a current rolling snapshot, but it did not test production failover or multi-node rejoin. The [fresh-PVC drill](../../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) verified application recovery from an available archive. Under D-026-8, Unraid and its stored data are never backed up, so recovery after loss of that host is outside the supported recovery claim. Independent workstation recovery remains a separate future test.

## Next tasks

See the [active queue](MORNING-QUEUE.md) for outstanding checks and the [roadmap](../roadmap.md) for acceptance criteria.

## Source documents

- `docs/ai/MORNING-QUEUE.md` — current queue
- `kubernetes/storage-demo/README.md` — application backup and restore evidence
- `docs/application-restore-verifier.md` — repeatable restore verification
- `docs/ai/local-ai-code-review-evaluation-2026-12-10.md` — Hermes evaluation and human adjudication
- `docs/ai/k8sgpt-local-model-evaluation-2026-12-10.md` — read-only K8sGPT evaluation and limits
- `docs/etcd-restore-g2-evidence-2026-11-26.md` — isolated etcd restore evidence

## Working rules

Read-only by default. Ask Lee before writes, deletes, resets, reboots, networking changes, installs, cloud applies, or production-cluster actions. Never expose tokens, keys, passwords, or kubeconfigs. Report commands, results, and limits.
