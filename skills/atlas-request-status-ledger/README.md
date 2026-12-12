# Request Status Ledger

## Show progress in outcomes the user recognizes.

Activity logs can look busy while the requested outcome remains unfinished. This workflow links status to artifacts, checks, and accepted scope.

**Designed to deliver:** a concise outcome-status report with receipts.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-request-status-ledger.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-request-status-ledger` · `0.1.0-alpha.2` · Productivity · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Report progress on this request by outcome. Link completed work to receipts and separate drafts, publications, blockers, and pending decisions.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Recover the actual requested outcomes and accepted scope changes.
2. Link each outcome to artifacts, checks, and current blockers.
3. Classify completion using evidence rather than optimistic status text.
4. Report the next meaningful action and any decision the user must make.

## Choose it for this situation

The user asks what is done across a request or project.

A neighboring request to route elsewhere: a cost or token-usage report.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-request-status-ledger --dest ./local-skills
```

Review the files, then choose the skill directory used by your host as `--dest`. The installer verifies package bytes and refuses existing destinations. The download above contains this package as one top-level directory; see [installation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/INSTALL.md) before activating it.

## Know what is checked

| Included | Current status |
|---|---|
| Trigger, domain steps and delivery contract | Written for this workflow |
| File integrity, discovery metadata and ZIP structure | Checked by repository validation |
| Model routing and real-task success | Not yet behaviorally evaluated |
| Four cases in `evals.json` | Authored evaluation briefs |
| External runtime or connector | Supplied by your host when available |

The description helps a supporting agent consider this workflow from the conversation, without an exact-name command. Actual selection depends on the host, its available catalog, and context. [See the evaluation method](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Checks that matter for this task

- Do not label a draft as published.
- Do not infer inactivity from missing logs.
- Keep separate projects and source boundaries intact.

## Keep the collection within reach

If Request Status Ledger belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [request-progress](https://github.com/thedotmack/claude-mem). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
