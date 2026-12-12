# Skill Engineering

## Give your skill a task it can own and a result you can check.

A skill becomes useful through its trigger, decisions, and delivery contract. This workflow makes those explicit and separates packaging checks from behavioral evidence.

**Designed to deliver:** a self-contained skill package with evaluation cases.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-skill-engineering.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-skill-engineering` · `0.1.0-alpha.2` · Engineering · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Build a skill for this narrow workflow. Include a positive trigger, neighboring non-trigger, domain checks, and representative behavior cases.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Define the task, relevant trigger, nearby non-trigger, and required output.
2. Write concise instructions with domain-specific decisions and evidence checks.
3. Add only scripts or references that materially improve repeatability.
4. Test routing and representative behavior separately and label the actual coverage.

## Choose it for this situation

The user wants to create, revise, package, or evaluate an agent skill.

A neighboring request to route elsewhere: executing a task using an already suitable skill.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-skill-engineering --dest ./local-skills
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

- Do not claim quality from a syntactic check alone.
- Do not broaden a skill to unrelated requests.
- Preserve upstream licenses for reused material.

## Keep the collection within reach

If Skill Engineering belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [skill-creator](https://github.com/anthropics/skills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
