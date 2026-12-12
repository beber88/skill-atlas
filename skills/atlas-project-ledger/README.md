# Project Ledger

## Leave the project ready for the next work session.

Long tasks accumulate decisions that are easy to lose. Project Ledger keeps the current state, evidence, and next action in a small set of files.

**Designed to deliver:** task, findings, and progress files with clear status.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-project-ledger.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-project-ledger` · `0.1.0-alpha.2` · Productivity · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Create task, findings, and progress files for this project. Record acceptance criteria and leave the next executable step after each meaningful milestone.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Write the goal, owned scope, acceptance criteria, and current state.
2. Separate task sequence, discovered evidence, and progress receipts.
3. Update after a decision, completed step, or meaningful blocker.
4. Leave the next executable action and required context for resumption.

## Choose it for this situation

The user needs a persistent plan for a multi-step project.

A neighboring request to route elsewhere: a simple answer with no multi-step work.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-project-ledger --dest ./local-skills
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

- Do not write to global memory without instruction.
- Do not mark unverified work complete.
- Do not turn routine tool calls into noisy diary entries.

## Keep the collection within reach

If Project Ledger belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [planning-with-files](https://github.com/OthmanAdi/planning-with-files). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
