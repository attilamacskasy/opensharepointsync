## MVP Intent

The first goal is to experiment with what is feasible and vibe-code an MVP that works end-to-end in my lab environment. This phase is intentionally exploratory: validate assumptions quickly, prove out the core flows, and capture learnings for a more formal iteration later.

## Authentication Strategy

- Reuse lessons from [`openidsync`](https://github.com/attilamacskasy/openidsync) for Microsoft 365 authentication.
- Register a Service Principal with delegated permissions similar to the `openidsync` approach.
- Authorize Microsoft Graph access so the tooling can enumerate SharePoint sites, document libraries, and download files required for synchronization.

## Planned Capabilities

- Build a size estimator and network traffic calculator that projects copy duration based on available upload/download bandwidth.
- Add validation that compares a local UNC file share (Windows, Synology, Samba, etc.) with the remote SharePoint site to confirm the structures remain identical after sync operations.
- Provide optional helpers to copy or export credentials required for synchronizing services.
