# Spreadsheet Workbench

## Open the model with the formulas and assumptions in view.

A useful spreadsheet makes its numbers traceable and its missing data understandable. This workflow checks calculation and meaning together.

**Designed to deliver:** a usable workbook with calculation checks and assumption notes.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-spreadsheet-workbench.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-spreadsheet-workbench` · `0.1.0-alpha.2` · Documents · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Audit this workbook's formulas and cash-flow assumptions. Recalculate sample cases, explain blanks, and separate cash movement from recognized profit.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Inspect the workbook structure, source data, and financial or operational meanings.
2. Define inputs, formulas, units, dates, and missing-data behavior.
3. Implement the requested model or edits with source traceability.
4. Recalculate and check representative formulas, totals, error cells, and presentation.

## Choose it for this situation

The user needs spreadsheet creation, analysis, editing, or repair.

A neighboring request to route elsewhere: a database task with no spreadsheet input or output.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-spreadsheet-workbench --dest ./local-skills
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

- Do not turn blanks into zero without a rule.
- Distinguish profit, inventory consumption, and cash movement.
- Do not call formula checks an accounting audit.

## Keep the collection within reach

If Spreadsheet Workbench belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [xlsx](https://github.com/anthropics/skills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
