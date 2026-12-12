# Launch Readiness

## Know what must be true before launch day.

A launch date creates urgency; readiness criteria make the decision usable. This workflow links dependencies, owners, and fallback actions.

**Designed to deliver:** a launch plan with readiness gates and fallback actions.

[Download this skill](https://github.com/beber88/skill-atlas/releases/download/v0.1.0-alpha.2/atlas-launch-readiness.zip) · [Find your next workflow](https://github.com/beber88/skill-atlas/blob/main/docs/CATALOG.md)

Skill Atlas · `atlas-launch-readiness` · `0.1.0-alpha.2` · Growth · MIT · Alpha

## Put it to work

Copy this brief into an agent that has the skill installed, then attach the relevant sources or target:

> Build a launch plan for the supplied date and timezone. Define owners, readiness gates, support coverage, and the first-week review.

The brief is illustrative. The output is a delivery contract, not a claim that this task has already been run.

## How the workflow approaches the job

1. Define who can use the release and what must work at launch.
2. Map product, messaging, distribution, support, and measurement dependencies.
3. Build a dated plan with owners and go or no-go criteria.
4. Prepare launch-day checks and a first-week feedback review.

## Choose it for this situation

The user needs a product or campaign launch plan.

A neighboring request to route elsewhere: a software-only version release with no market launch.

## Install one useful workflow

From a checked-out [Skill Atlas repository](https://github.com/beber88/skill-atlas):

```sh
python3 tools/atlas.py install atlas-launch-readiness --dest ./local-skills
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

- Do not treat planned assets as completed.
- Use the user's actual timezone.
- Keep launch publication within explicit scope.

## Keep the collection within reach

If Launch Readiness belongs in your work, [star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection. Tried it? Share a reproducible result with private data removed so the next revision can improve an actual task.

## Authorship and license

The instruction text, descriptions and evaluation briefs were newly authored for Skill Atlas with AI assistance, maintained by [beber88](https://github.com/beber88). Capability inspiration: [launch](https://github.com/coreyhaines31/marketingskills). No upstream instruction files, scripts, assets or logos are included. Original projects retain their authorship and brands; this is an independent collection.

[MIT](LICENSE) covers the original files in this package. Third-party tools and services retain their own terms.
