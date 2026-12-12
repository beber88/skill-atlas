# Knowledge Workflow Design

## Build a knowledge assistant that can show its sources.

Retrieval is most useful when an answer can reveal its evidence and its gaps. This workflow designs that path from authorized documents to the user's question.

**Designed to deliver:** a knowledge workflow design or prototype with evaluation cases.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-knowledge-workflow-design.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-knowledge-workflow-design` · `0.1.0-alpha.2` · Knowledge · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Design a knowledge assistant over these authorized documents. Define freshness, permissions, retrieval, evidence display, and unsupported-answer tests.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Define the questions, users, source boundaries, and freshness needs.
2. Choose ingestion, indexing, retrieval, and evidence presentation behavior.
3. Specify evaluation questions and unsupported-answer behavior.
4. Build or document the smallest workflow that can be tested.

## Choose it for this situation

The user wants a knowledge assistant over authorized documents.

A neighboring request to route elsewhere: a one-off summary of one supplied document.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-knowledge-workflow-design --dest ./local-skills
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

- Do not upload documents to a new model provider implicitly.
- Do not treat retrieval scores as truth.
- Keep account and document permissions in the answer path.

## Keep the collection within reach

If Knowledge Workflow Design belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [knowledge-agent](https://github.com/thedotmack/claude-mem). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
