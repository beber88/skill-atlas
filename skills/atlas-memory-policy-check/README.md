# Memory Policy Check

## Make the derived memory view explain its contents.

A memory cache should be reproducible from the records and rules that produced it. This workflow checks that relationship before proposing a correction.

**Designed to deliver:** a memory consistency report and correction plan.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-memory-policy-check.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-memory-policy-check` · `0.1.0-alpha.2` · Knowledge · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Audit this authorized memory view against its inclusion rules. Show unsupported entries, missing records, and a reversible rebuild plan.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Identify the authoritative records and the derived view being audited.
2. Write the inclusion and exclusion rules before inspecting differences.
3. Compare a bounded sample and record unsupported or missing entries.
4. Propose reversible corrections with a rebuild path.

## Choose it for this situation

The user requests alignment or consistency review of a memory cache.

A neighboring request to route elsewhere: general conversational memory search.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-memory-policy-check --dest ./local-skills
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

- Do not rewrite authoritative history.
- Do not infer permission to read other accounts.
- Do not persist private records in a public report.

## Keep the collection within reach

If Memory Policy Check belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [ccs-align](https://github.com/thedotmack/claude-mem). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
