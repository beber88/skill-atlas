# Notes Tooling Bridge

## Use the note integration you actually have.

A plausible command is little help if your integration does not support it. This workflow checks the available tool before mapping your note task to an operation.

**Designed to deliver:** a tool-specific operation plan or verified note change.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-notes-tooling-bridge.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-notes-tooling-bridge` · `0.1.0-alpha.2` · Knowledge · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Check my available Knap integration and prepare the supported operation to find notes tagged research. Do not invent flags.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Identify the actual installed integration and inspect its advertised capabilities.
2. Map the note task to supported read and write operations.
3. Prepare the smallest command or connector call with explicit targets.
4. Verify the requested note result through readback.

## Choose it for this situation

The user asks to use Knap or a named note automation integration.

A neighboring request to route elsewhere: general note-writing without a named integration.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-notes-tooling-bridge --dest ./local-skills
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

- Do not invent CLI flags.
- Report a missing integration before promising execution.
- Do not install an integration merely because the skill was selected.

## Keep the collection within reach

If Notes Tooling Bridge belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [knap](https://github.com/obsidianmd/obsidian-skills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
