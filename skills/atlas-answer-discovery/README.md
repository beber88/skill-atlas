# Answer Discovery

## Write answers worth citing.

Content needs a clear answer and credible evidence to be useful in AI-assisted research. This workflow reviews both the answer itself and the access path.

**Designed to deliver:** an answer-discovery audit and edit backlog.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-answer-discovery.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-answer-discovery` · `0.1.0-alpha.2` · Growth · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Review this product guide for AI-search discoverability. Improve the direct answers and primary-source support, and separate guesses from observed citations.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Define the real questions and audiences the content should serve.
2. Audit crawl access, entity clarity, evidence, and answer structure.
3. Improve direct answers and primary-source support in owned content.
4. Measure observed citations separately from ordinary search traffic.

## Choose it for this situation

The user wants discoverability in answer engines or AI search.

A neighboring request to route elsewhere: a traditional keyword-only ranking report.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-answer-discovery --dest ./local-skills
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

- Do not promise inclusion or ranking.
- Do not fabricate citation measurements.
- Verify platform guidance when making crawler changes.

## Keep the collection within reach

If Answer Discovery belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [ai-seo](https://github.com/coreyhaines31/marketingskills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
