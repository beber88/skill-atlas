# Conversion Copy

**Write a persuasive page around a clear promise and proof.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Growth · MIT.

## When it helps

The user wants marketing copy for a page, offer, or campaign.

## What you get

A ready-to-review copy draft with a claim checklist.

1. Identify the buyer, desired outcome, and decision barrier.
2. Organize the message as promise, explanation, evidence, and action.
3. Write concrete copy matching the channel and awareness level.
4. Review each claim against supplied proof and remove friction.

## Try it

> תכתוב עמוד מכירה עם מסר ברור והוכחות אמיתיות

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-conversion-copy --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Do not invent testimonials or scarcity.
- Use specific benefits without guaranteed outcomes.
- Keep the next action clear.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [copywriting](https://github.com/coreyhaines31/marketingskills). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
