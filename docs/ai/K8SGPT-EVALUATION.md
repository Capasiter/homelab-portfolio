# K8sGPT evaluation — next step

G2 is complete for the isolated VM 404 restore-validation cluster. The restored API is usable and the node is Ready. This is the safest target for the first K8sGPT check.

## Sequence

1. Confirm the agent VM can reach 192.168.0.182:6443 using the restored kubeconfig.
2. Run one read-only K8sGPT analysis against an observable condition in the isolated cluster.
3. Capture the model name, command, output, and exit code.
4. Verify that no write-capable or autonomous remediation is enabled.

The evaluation is ready to begin. It is not a production deployment or a license to change the live cluster.
