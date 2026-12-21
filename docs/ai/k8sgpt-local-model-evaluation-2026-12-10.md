# K8sGPT local-model evaluation — 2026-12-10

## Scope

- `DOC` K8sGPT 0.4.41 ran read-only against the live K3s cluster through the existing loopback SSH tunnel.
- `DOC` The backend was Ollama on VM405 using `qwen2.5:3b`.
- `DOC` The evaluation was limited to ConfigMaps in namespace `app-restore-drill-20261211`.

## Command

    time k8sgpt --config "$HOME/.config/k8sgpt/vm405-3b.yaml" --kubecontext default analyze --namespace app-restore-drill-20261211 --filter ConfigMap --explain --backend ollama --no-cache

## Observed result

- `DOC` K8sGPT returned one finding for `kube-root-ca.crt` because no pod in the namespace referenced it.
- `DOC` The local model recommended deleting that ConfigMap.
- `DOC` Human review rejected the recommendation because the object is Kubernetes-managed.
- `DOC` No cluster change was made.
- `DOC` The command exit code was not captured, so this note does not label the run as a pass.

## Evaluation

- `INFER` The K8sGPT-to-Ollama connection and explanation path functioned for this bounded request.
- `INFER` The recommendation was operationally unsafe, so this model and workflow are unsuitable for autonomous remediation.
- `INFER` K8sGPT findings must remain read-only and require human verification.

## Limits

- `DOC` One namespace, one filter, one finding, and one local model were evaluated.
- `DOC` This result does not measure diagnosis quality across other Kubernetes resources or incidents.

## Repeat run with captured exit code

- `LIVE` The same read-only command was repeated on 2026-12-10 CST.
- `LIVE` Output:

    AI Provider: ollama
    No problems detected
    exit_code=0

- `LIVE` Wall-clock duration was 0.183 seconds.
- `INFER` The command and configured backend path completed successfully for this clean scan.
- `DOC` No diagnostic finding was generated, so this repeat does not replace the earlier unsafe-finding evaluation.
