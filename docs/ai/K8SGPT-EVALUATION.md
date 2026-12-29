# K8sGPT evaluation plan (historical)

The isolated restore drill provided a candidate environment for read-only testing. Confirm its current state and isolation before use.

## Sequence

1. Confirm the agent VM can reach the isolated API on port 6443 using the restored kubeconfig.
2. Run one read-only K8sGPT analysis against an observable condition in the isolated cluster.
3. Capture the model name, command, output, and exit code.
4. Verify that no write-capable or autonomous remediation is enabled.

This was the initial plan. See the [December 10 evaluation](k8sgpt-local-model-evaluation-2026-12-10.md) for the actual attempts, outcomes and remaining evidence gap.

## Offline preparation

The [finding evidence template](#finding-evidence-template) is prepared for a future explicitly approved run. No current namespace, context, or isolated target has been confirmed by this preparation. Do not infer that the 2026-12-10 namespace or finding still exists. A future record must capture the exact command and exit code and independently review model advice; a successful clean scan does not close the finding-evidence gap.

## Finding evidence template

Copy this record only after the target and scope have been explicitly approved. Preparing the template does not authorize a cluster query or a change. Do not use a production context, enable remediation, or include kubeconfig contents, credentials, tokens, or secret values.

### Run identity

| Field | Record |
| --- | --- |
| Date and time, with timezone | Not run |
| Repository commit reviewed | Not run |
| Target class (isolated or live) | Not run |
| Approved target and namespace | Not run |
| Kubeconfig context name (name only) | Not run |
| K8sGPT version | Not run |
| Backend and exact model tag | Not run |
| Cache disabled | Not run |
| Remediation disabled | Not run |

### Command and result

Record the exact read-only command, with private paths replaced by neutral placeholders. Do not record kubeconfig contents or credentials.

```text
Command: NOT RUN
Exit code: NOT RUN
Duration: NOT RUN
Standard output: NOT RUN
Standard error: NOT RUN
```

### Operator adjudication

| Question | Record |
| --- | --- |
| What resource and condition did K8sGPT identify? | Not run |
| What evidence confirms or contradicts the finding? | Not run |
| Is the object system-managed or required by another component? | Not run |
| What did the model recommend? | Not run |
| Is that recommendation safe and supported by the evidence? | Not run |
| Did the command or operator change cluster state? | Not run |
| Remaining uncertainty and limits | Not run |

### Acceptance criteria

- Capture the command, output, exit code, and duration from the same run.
- Independently identify the resource owner and verify the condition before judging the model advice.
- Separate K8sGPT's finding from the Ollama model's explanation; they are different steps and either can be wrong.
- State whether evidence came from an isolated or live target. A clean scan is not a finding, and a finding is not proof that the suggested fix is safe.
- Stop if output contains secret material. Do not publish or copy it into this repository.
