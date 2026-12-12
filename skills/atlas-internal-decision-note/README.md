# Internal Decision Note

## Make the internal message clear about what changes next.

An update is useful when people can distinguish facts, decisions, and their own next action. This workflow makes that structure explicit.

**Designed to deliver:** a ready-to-review internal communication.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-internal-decision-note.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-internal-decision-note` · `0.1.0-alpha.2` · Documents · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Draft an internal change announcement from these approved facts. Identify who is affected, what changes, the dates, owners, and required action.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Identify the audience, purpose, sensitivity, and required action.
2. Separate confirmed facts, decisions, rationale, and open questions.
3. Draft in the organization's supplied voice and format.
4. Review dates, owners, commitments, and possible misinterpretations.

## Choose it for this situation

The user needs an update, announcement, decision memo, or internal message.

A neighboring request to route elsewhere: a public marketing announcement.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-internal-decision-note --dest ./local-skills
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

- Do not invent approvals or commitments.
- Do not send messages without instruction.
- Keep internal-only details out of external drafts.

## Keep the collection within reach

If Internal Decision Note belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [internal-comms](https://github.com/anthropics/skills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
