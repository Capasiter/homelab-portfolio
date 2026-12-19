# Omarchy workstation • 2026-12-18

First approved target. This is a point-in-time assessment. The new monitoring suite is disabled pending alarm tests and delivery verification.

## Workstation observations

Intel i7-11700K, 16 logical CPUs, 62 GiB RAM (51 available), two RTX 3060 cards with 12 GiB each. Linux home had 75 GiB available. Additional drives include NTFS partitions. No SMART, sustained load or external log delivery test was performed. Both Homelab repositories passed git fsck. The portfolio has outstanding edits. Preserve them.

## Existing Work application

The user timer runs local-ai/desk/station.py health every 15 minutes after completion. The worker runs every two minutes. Job search and wall timers are scheduled for 07:30 and 09:00 respectively. No failed system or user units appeared during assessment.

The existing code checks for two GPUs below 85 C, two model names in Ollama, at least 10 GiB free, failed units and a nonempty archive under 36 hours old with an active timer and successful service result. These are observed settings, not new alert decisions. See [recovery](WORKSTATION-RECOVERY.md).

It replaces health.txt and sends notify-send for a newly flagged category. Missing coverage includes CPU and RAM pressure, archive integrity during routine checks, drive health, actual inference, independently detected missed checks and verified phone delivery. The service has no overall start timeout. No remote systems checked.

## Local AI

Hermes 0.21.1 points to the loopback Ollama /v1 API with qwen3-coder:30b. A synthetic summary returned through /v1/chat/completions. Herdr 0.9.5 is installed. No end-to-end agent session or LM Studio inference verified. Keep LM Studio available for GUI use.

Synthetic Ollama /api/chat trial, temperature 0, context 4096, no tools. Both models returned UNAVAILABLE for missing data. For readings 11,14,2,7 the correct sum of positive consecutive changes is 8. The 9B returned 20 and the 30B returned 34. With the exact formula and readings 8,12,17,20 both returned 10 instead of 12. These small trials justify deterministic arithmetic and independent checks before relying on generated text. No model output was executed.
