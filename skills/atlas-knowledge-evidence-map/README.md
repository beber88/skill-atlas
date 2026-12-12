# Knowledge Evidence Map

## Keep the relationships and the evidence together.

A synthesis becomes hard to audit when its claims lose their source locations. This workflow maps entities and relationships while preserving contradictions.

**Designed to deliver:** a knowledge map with claim-level provenance.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-knowledge-evidence-map.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-knowledge-evidence-map` · `0.1.0-alpha.2` · Knowledge · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Connect the claims in these five documents into a knowledge map. Attach source locations and retain conflicting dates or statements.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Define the question and the authorized source set.
2. Extract entities and claims with source locations.
3. Connect relationships while preserving contradictions and dates.
4. Deliver a browsable map or structured graph with evidence links.

## Choose it for this situation

The user wants a knowledge graph or synthesis across supplied documents.

A neighboring request to route elsewhere: a code dependency graph without document claims.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-knowledge-evidence-map --dest ./local-skills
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

- Do not merge similar names without evidence.
- Do not present a model inference as a quoted fact.
- Do not silently discard conflicting sources.

## Keep the collection within reach

If Knowledge Evidence Map belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [understand-knowledge](https://github.com/Egonex-AI/Understand-Anything). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
