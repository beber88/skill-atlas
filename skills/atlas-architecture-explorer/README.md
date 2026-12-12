# Architecture Explorer

## Explore the architecture through the questions you need to answer.

A graph is useful when it helps you find a boundary, dependency, or execution path. This workflow builds those exploration tasks into the viewer.

**Designed to deliver:** a usable map viewer or a clear viewer specification.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-architecture-explorer.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-architecture-explorer` · `0.1.0-alpha.2` · Engineering · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Turn this repository graph into a local exploration interface. Support module lookup, dependency tracing, and readable labels without exposing it publicly.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Confirm the graph data, viewer tool, and desired exploration tasks.
2. Choose useful module, dependency, and execution-path views.
3. Build or open the authorized viewer using supported local tooling.
4. Check navigation, readable labels, and correct graph endpoints.

## Choose it for this situation

The user wants to view or build an interactive repository map.

A neighboring request to route elsewhere: a business KPI dashboard.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-architecture-explorer --dest ./local-skills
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

- Do not expose a local viewer publicly by default.
- Do not print access tokens.
- Do not claim a running service from generated markup alone.

## Keep the collection within reach

If Architecture Explorer belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [understand-dashboard](https://github.com/Egonex-AI/Understand-Anything). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
