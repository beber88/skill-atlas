# Retention Rescue

## Find the losses you have a chance to prevent.

Churn is an outcome with several possible causes. This workflow separates failed value delivery, billing problems, and poor fit before choosing an intervention.

**Designed to deliver:** a retention diagnosis and intervention plan.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-retention-rescue.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-retention-rescue` · `0.1.0-alpha.2` · Growth · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Analyze these cancellation reasons and cohort exports. Propose targeted retention actions and show how we would measure retained value.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Choose the customer cohort and distinguish logo, revenue, and involuntary churn.
2. Trace cancellations to product use, value realization, billing, and expectations.
3. Design targeted interventions for the strongest supported causes.
4. Measure retained value and customer outcomes over mature cohorts.

## Choose it for this situation

The user wants to diagnose cancellations or improve retention.

A neighboring request to route elsewhere: a new-customer onboarding sequence without churn evidence.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-retention-rescue --dest ./local-skills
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

- Do not call delayed cancellation a retention win.
- Keep discounts and product fixes separate.
- Do not contact customers without instruction.

## Keep the collection within reach

If Retention Rescue belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [churn-prevention](https://github.com/coreyhaines31/marketingskills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
