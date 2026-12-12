# Site Navigation Map

**Organize pages around user journeys and maintainable ownership.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Growth · MIT.

## When it helps

The user needs a sitemap, navigation, or website information architecture.

## What you get

A sitemap and navigation rationale.

1. Inventory actual content and the tasks users come to finish.
2. Group pages by meaning and journey rather than internal departments.
3. Design navigation, URL patterns, cross-links, and redirect needs.
4. Test findability with representative tasks and orphan-page checks.

## Try it

> Help me organize pages around user journeys and maintainable ownership.

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-site-navigation-map --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Preserve valuable URLs or plan redirects.
- Do not invent existing content.
- Keep public and authenticated areas distinct.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [site-architecture](https://github.com/coreyhaines31/marketingskills). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
