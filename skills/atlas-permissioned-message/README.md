# Permissioned Message

## Give the short message a clear purpose and a clear exit.

SMS reaches a personal surface with little room for context. This workflow makes the value, timing, permission, and opt-out rules explicit.

**Designed to deliver:** an SMS draft and send-rule specification.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-permissioned-message.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-permissioned-message` · `0.1.0-alpha.2` · Growth · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Draft three SMS messages for this customer state. Include send timing, suppression, opt-out handling, and the local requirements to verify.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Define the recipient relationship, purpose, locale, and permission state.
2. Choose a short message with one clear action.
3. Specify timing, frequency, suppression, and opt-out handling.
4. Check current local requirements and measure real responses.

## Choose it for this situation

The user requests business SMS copy or a messaging flow.

A neighboring request to route elsewhere: a long-form email newsletter.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-permissioned-message --dest ./local-skills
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

- Do not send messages without instruction.
- Verify current carrier and legal constraints.
- Avoid sensitive personal information in message bodies.

## Keep the collection within reach

If Permissioned Message belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [sms](https://github.com/coreyhaines31/marketingskills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
