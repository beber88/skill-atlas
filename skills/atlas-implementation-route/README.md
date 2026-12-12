# Implementation Route

## Give the implementation a route someone can execute.

A plan becomes actionable when each step has an owner, dependency, and acceptance check. This workflow grounds those steps in the existing code.

**Designed to deliver:** an implementation plan ready for execution.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-implementation-route.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-implementation-route` · `0.1.0-alpha.2` · Engineering · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Plan this feature against the current repository. Identify owning files, design choices, dependencies, validation, and proportionate rollout needs.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Inspect the current code, constraints, and observable target behavior.
2. Resolve architecture choices that materially affect the plan.
3. Break work into steps with owners, dependencies, and validation.
4. Identify migration, rollout, and unresolved decisions proportional to risk.

## Choose it for this situation

The user requests an implementation plan.

A neighboring request to route elsewhere: executing a plan already approved.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-implementation-route --dest ./local-skills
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

- Do not invent file locations.
- Avoid steps that merely restate the goal.
- Do not start external publication while planning.

## Keep the collection within reach

If Implementation Route belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [make-plan](https://github.com/thedotmack/claude-mem). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
