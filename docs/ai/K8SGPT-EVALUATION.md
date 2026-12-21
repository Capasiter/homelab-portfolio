# K8sGPT evaluation plan (historical)

The isolated restore drill provided a candidate environment for read-only testing. Confirm its current state and isolation before use.

## Sequence

1. Confirm the agent VM can reach the isolated API on port 6443 using the restored kubeconfig.
2. Run one read-only K8sGPT analysis against an observable condition in the isolated cluster.
3. Capture the model name, command, output, and exit code.
4. Verify that no write-capable or autonomous remediation is enabled.

This was the initial plan. See the [December 10 evaluation](k8sgpt-local-model-evaluation-2026-12-10.md) for the actual attempts, outcomes and remaining evidence gap.
