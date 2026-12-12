# Security and trust boundaries

Skills are instructions that can shape agent behavior. Review them before activation. The host's permissions, source boundaries, and user authorization remain authoritative.

The local installer does not execute package code or make network calls. It checks manifests, rejects traversal and symlinks, and refuses existing destinations. Package manifests and release checksums are publisher-provided integrity records, not third-party attestations.

For a vulnerability, share a minimal synthetic reproduction through the repository's private vulnerability reporting feature if available. If unavailable, open an issue describing only the affected component and request a private reporting channel. Do not publish credentials, exploitable private data, or customer records in an issue.

No claim is made that every package is safe or behaviorally validated. Runtime integrations and dependencies must be evaluated in the environment where they are used.
