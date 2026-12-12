# Focus Steps

## Find the first step you can actually take.

When a task feels too large to start, a longer plan can add to the load. Focus Steps narrows the work to a visible next action and a manageable sequence.

**Designed to deliver:** a short action ladder with a visible completion condition.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-focus-steps.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-focus-steps` · `0.1.0-alpha.2` · Productivity · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> I have three unfinished tasks and 25 minutes. Help me choose one, define done, and get started.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Name the actual outcome in one sentence.
2. Separate necessary actions from optional work.
3. Choose a first action that fits the available energy and time.
4. Present up to five visible steps and retain the remaining backlog.

## Choose it for this situation

The user feels stuck, requests lower cognitive load, or wants clear next actions.

A neighboring request to route elsewhere: a detailed technical reference that requires complete coverage.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-focus-steps --dest ./local-skills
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

- Do not infer a diagnosis.
- Do not invent precise time estimates.
- Apply this style only while it helps the current request.

## Keep the collection within reach

If Focus Steps belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [i-have-adhd](https://github.com/ayghri/i-have-adhd). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
