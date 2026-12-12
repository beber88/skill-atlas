# Project Ledger Zht

## 讓下一次繼續工作時有據可循。

長專案容易遺失決策、證據和待辦事項。這套流程用繁體中文記錄目標、目前狀態和下一步可執行操作。

**Designed to deliver:** a Traditional Chinese ledger with task, findings, and progress files.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-project-ledger-zht.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-project-ledger-zht` · `0.1.0-alpha.2` · Productivity · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> 請為這個專案建立繁體中文工作紀錄，包含驗收標準、任務、決策、證據、阻礙和下一步操作。

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Write the goal and acceptance criteria in Traditional Chinese.
2. Track the active step, decisions, evidence, and blockers in separate sections.
3. Update the ledger after meaningful changes rather than every tool call.
4. End with the exact next executable action.

## Choose it for this situation

The user requests Traditional Chinese planning files for a multi-step task.

A neighboring request to route elsewhere: a one-step question that needs no persistent plan.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-project-ledger-zht --dest ./local-skills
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

- Do not write to global memory without instruction.
- Do not mark unverified work complete.
- Keep dates and owners explicit.

## Keep the collection within reach

If Project Ledger Zht belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [planning-with-files-zht](https://github.com/OthmanAdi/planning-with-files). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
