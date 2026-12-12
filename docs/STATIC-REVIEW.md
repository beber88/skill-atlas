# Static review record

Initial scope: `v0.1.0-alpha.1`. Date: 2026-12-12. Tool: SkillSpector, static mode (`--no-llm`).

Scanned 129 package folders. Scanner execution produced a report for every package. Coverage statuses: {'partial': 129}. The scanner emitted 21 findings across 7 packages; the same wording appears in instruction, README and evaluation files.

The flagged lines were inspected in context. Credential-related matches referred to instructions **not** to expose tokens. The message-sending match referred to a prohibition on sending without instruction. Remaining matches referred to requirements to verify rendering or preservation before claiming success. They do not instruct those prohibited actions. Findings were not suppressed or treated as permission to ignore future runtime risk.

No package contains an executable helper. Shared repository tooling consists of independently authored Python catalog, build, validation and local-installation scripts. Those tools were checked separately through code inspection and installer tests.

These facts do not establish safety or model quality. Static findings, completeness, runtime dependencies, and model behavior are different questions. Raw scanner reports from the development workspace contain local paths and are not published.

## Copy revision: v0.1.0-alpha.2

All 129 updated package folders were rescanned with `--no-llm`. Reports were produced for every package. The scanner again emitted 21 findings across the same 7 packages, on defensive instructions about exposing tokens, message authorization, and verification before claims. The flagged wording was reviewed in context. This is a static review, not a safety or performance guarantee. Raw reports remain outside the public repository because they contain local workspace paths.
