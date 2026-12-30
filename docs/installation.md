# Installation and runtime prerequisites

## Current offline pattern

The event-normalization example uses a bundled offline fixture and Python standard-library code. It does not require SpiderFoot, credentials, network access, or a running service.

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional SpiderFoot service

The README identifies SpiderFoot 4.0.0 for future live-tool work. This repository does not provide a pinned deployment manifest or a validated service startup procedure.

Use the official [SpiderFoot project documentation](https://www.spiderfoot.net/) and release-specific installation instructions. Keep the service bound to loopback or an isolated private network, protect the UI with authentication, and store module API keys in a secret manager or local untracked configuration. Do not commit API keys or expose a scan service publicly.

Use only passive collection modules and targets within an explicitly authorized scope. The bundled fixture is synthetic and is not a live scan result.

**Status: offline fixture runnable; SpiderFoot 4.0.0 service install and live passive scans remain unimplemented and unverified.**
