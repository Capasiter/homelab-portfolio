# Investigating a K3s restore failure

A compressed etcd snapshot passed its integrity check and decompressed, but K3s failed during cluster reset. The [original incident record](portfolio-history-through-v0.7.md#restore-validation) describes a reproducible nil-pointer panic on `v1.36.2+k3s1`, including a clean installation.

## Working hypothesis

The investigation identified [K3s issue 14526](https://github.com/k3s-io/k3s/issues/14526) as a candidate explanation. That report describes a compressed restore path that joins a snapshot directory to an already absolute path. The result contains the directory twice. [Upstream change 14528](https://github.com/k3s-io/k3s/pull/14528) addresses the path handling.

The lab’s panic and the reported path error both involved compressed snapshots. The preserved lab evidence does not establish that the same code change caused the recovery. A controlled comparison changing only that patch would be needed for that conclusion.

## Retest and outcome

On November 26, 2026, I ran an isolated single-server drill using `v1.36.5+k3s1` and a checksummed ZIP snapshot. The reset completed, the API readiness endpoint returned `ok`, the node reached Ready and both application namespaces were Active.

[Read the command results](etcd-restore-g2-evidence-2026-11-26.md) or [review the drill procedure](etcd-restore-g2-runbook.md). The result covers a single restored server. Multi-node rejoin and application data recovery require separate tests.
