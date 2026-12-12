# Design Code Contract

## Turn the design reference into implementation decisions.

A visual design leaves some behaviors unstated. This workflow separates what is visible from what the code still needs to decide.

**Designed to deliver:** a design-to-code contract with verified references.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-design-code-contract.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-design-code-contract` · `0.1.0-alpha.2` · Engineering · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Read this authorized Figma frame and compare it with our components. Specify layout, states, assets, responsive intent, and unresolved interactions.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Retrieve the specified design through an available authorized tool.
2. Extract layout, states, assets, type roles, and responsive intent.
3. Map the design to existing components and missing behavior.
4. Produce an implementation brief or a grounded mismatch report.

## Choose it for this situation

The user wants to connect a Figma design to code or compare implementation.

A neighboring request to route elsewhere: a generic UI critique with no design reference.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-design-code-contract --dest ./local-skills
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

- Do not invent design access or node contents.
- Do not expose personal access tokens.
- Separate visible design from unspecified interactions.

## Keep the collection within reach

If Design Code Contract belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [understand-figma](https://github.com/Egonex-AI/Understand-Anything). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
