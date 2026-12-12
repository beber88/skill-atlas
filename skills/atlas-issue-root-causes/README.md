# Issue Root Causes

## Find the few causes hiding inside the issue backlog.

Different reports can share one trigger, while similar titles can hide distinct failures. This workflow groups issues using reproduction and code ownership.

**Designed to deliver:** a root-cause backlog map and prioritized repair queue.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-issue-root-causes.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-issue-root-causes` · `0.1.0-alpha.2` · Engineering · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Cluster these authorized issues by supported root cause. Mark confirmed duplicates, retain distinct failures, and propose a repair order.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Read the authorized issues and record their current status.
2. Group reports by shared trigger, owning code, and likely cause.
3. Separate confirmed duplicates from related but distinct failures.
4. Recommend a repair order with representative reproduction cases.

## Choose it for this situation

The user wants issue triage or backlog clustering.

A neighboring request to route elsewhere: implementing one already reproduced bug.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-issue-root-causes --dest ./local-skills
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

- Do not close issues without instruction.
- Do not infer shared cause from similar titles alone.
- Keep customer-specific details private.

## Keep the collection within reach

If Issue Root Causes belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [oh-my-issues](https://github.com/thedotmack/claude-mem). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
