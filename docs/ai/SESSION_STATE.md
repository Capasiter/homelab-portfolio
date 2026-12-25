# Session state

**Last updated:** 2026-12-25 (America/Chicago)

## Current state

- `DOC` A controlled G1 notification reached the phone. Public receiver examples use placeholders. Current delivery requires separate verification.
- `DOC` The first G2 isolated etcd restore passed in VM 404 on 2026-11-26. A repeat using the December 24 rolling snapshot also passed; see the [repeat-drill evidence](../etcd-restore-g2-evidence-2026-11-26.md#repeat-drill--2026-12-24).
- `CI` G3 full-volume application backup is implemented. PR #90 records a successful restore into a fresh PVC with pod-level checksum, UID, GID, and mode verification.
- `CI` PR #91 adds a repeatable read-only application restore verifier with eight fixture outcomes.
- `CI` PR #92 records the bounded Hermes and K8sGPT evaluations with their human-adjudicated limits.
- `CI` PR #93 records the first unattended VM401 application backup. The timer fired automatically, the service exited 0, the artifact checksum passed, the independent verifier exited 0, and three rolling backups were retained.
- `DOC` The initial read-only K8sGPT run produced unsafe ConfigMap advice without a captured exit code. A repeat scan exited 0 with no problems detected. Phase 6.5 still needs one controlled diagnostic finding with complete evidence.
- `DOC` Hermes reviewed the PR #91 staged diff with `qwen3.5-9b`. Human adjudication confirmed 0 of 4 claimed bugs; one claim prompted an additional regression fixture.
- `DOC` A corrected overnight Hermes audit completed 12 read-only tasks against pinned commit `7405c7b`. Human review found multiple false positives and contradictory claims; none were applied.
- `DOC` Live application data and current backup copies still share one physical Unraid system.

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
- `LIVE` On December 24, `~/Work/local-ai/bin/unraid-artifact-inventory.sh` exited 0 and saved a private read-only inventory. It found an etcd baseline plus three rolling snapshots, token-backup metadata, and an application baseline plus three rolling archives. All four etcd snapshot sidecars, all four application artifact sidecars, and all four application tar-list checks passed. Token contents were not read by the inventory; a separate root-client open check from `k3s-server-01` passed. The inventory alone did not test token integrity or restore correctness; the later VM404 restore is recorded separately below.
- `LIVE` On December 24, VM 404 restored snapshot `k3s-etcd-k3s-server-01-1798104101.zip` from the latest rolling set. Source and staged-copy checksum checks passed; K3s v1.36.5+k3s1 started from the restored state, `/readyz` returned `ok`, the isolated lab node was Ready, all captured namespaces were Active, and K3s reported zero restarts. Three stale production Node objects from the snapshot were removed only inside VM 404. Its Proxmox NIC remains `link_down=1` with no default route. The staged token/snapshot directory and pre-restore lab state were removed after validation; the temporary read-only Unraid export entry was removed. The guest's `192.168.0.182/32` address was assigned to `eth0` at runtime to let Flannel start, so it will need to be re-established after a guest reboot.
- `LIVE` `journalctl --user` records three digest-verified encrypted Engineering/Homelab exports on the read-only NTFS recovery volume and a successful isolated restore of the latest workspace bundle. This supports workstation/repository recovery only; it does not prove recovery of K3s etcd or Unraid-backed application data.
- `LIVE` On December 25, the local `portable-backup --test` passed after a reviewed RECON-002 refresh. The encrypted workspace bundle was exported to Unraid and passed the current isolated recovery check: 1,163 Engineering files, queue integrity, 32 historical RECON-001 copies, Git integrity for both repositories, and 1,250 Homelab files. The decrypted export matched the latest local snapshots byte for byte. This validates the workstation/repository bundle stored on Unraid; independent recovery after losing Unraid remains unverified. The NTFS copy remains read-only and still contains the prior December 24 export.
- `DOC` One Unraid export attempt failed during local verification on December 23 at 00:40 CST; its output was not captured, so that cause remains unknown. The December 25 export failed because current Homelab HEAD no longer matched the older RECON-002 baseline. RECON-002 was refreshed after review, its prior manifest was preserved, and the local test, export, and current recovery check then passed.

## Recovery limits

The single-node etcd restore now has a December 24 repeat against a current rolling snapshot, but it did not test production failover, multi-node rejoin, or application-volume recovery. The [fresh-PVC drill](../../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) required an available archive. Both application data and its archive reside on Unraid, so recovery after loss of that host remains unverified. Independent workstation recovery remains open.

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
