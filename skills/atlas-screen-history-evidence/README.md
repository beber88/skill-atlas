# Screen History Evidence

## Find the moment in the history without opening everything.

A useful screen-history answer has a bounded question and a timestamped source. This workflow searches only the authorized context needed.

**Designed to deliver:** a bounded history answer with timestamps.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-screen-history-evidence.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-screen-history-evidence` · `0.1.0-alpha.2` · Knowledge · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Search the recorded screen history for this app during the stated hour. Find the relevant action and report timestamps with OCR uncertainty.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Confirm the relevant time range, application, and question.
2. Use the available authorized history tool to find matching records.
3. Read only the context needed and distinguish OCR from visible content.
4. Answer with timestamped evidence and uncertainty.

## Choose it for this situation

The user explicitly asks to search recorded screen or audio history.

A neighboring request to route elsewhere: a request to control the current browser.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-screen-history-evidence --dest ./local-skills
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

- Do not monitor unrelated activity.
- Do not expose credentials or other people's private information.
- Do not claim a recording exists without a tool result.

## Keep the collection within reach

If Screen History Evidence belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [screenpipe](https://github.com/thedotmack/claude-mem). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
