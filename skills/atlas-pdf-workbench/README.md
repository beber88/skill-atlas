# Pdf Workbench

## Get the PDF's content and the page right.

A PDF may mix selectable text, scanned pages, forms, and images. This workflow chooses the right operation and verifies the visible result.

**Designed to deliver:** a usable PDF result or sourced extraction.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-pdf-workbench.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-pdf-workbench` · `0.1.0-alpha.2` · Documents · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Extract the tables from this mixed PDF with page references. Mark OCR uncertainty and inspect representative rendered pages.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Identify whether the PDF is text, scanned imagery, forms, or a mixture.
2. Choose extraction, OCR, rendering, or editing according to the requested result.
3. Perform the requested operation with page-level traceability.
4. Inspect representative rendered pages and verify content completeness.

## Choose it for this situation

The user needs PDF reading, creation, extraction, or page operations.

A neighboring request to route elsewhere: a request to edit the source Word document instead.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-pdf-workbench --dest ./local-skills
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

- Do not mistake OCR guesses for exact text.
- Do not claim a signature or form was preserved without checking.
- Keep original files intact.

## Keep the collection within reach

If Pdf Workbench belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [pdf](https://github.com/anthropics/skills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
