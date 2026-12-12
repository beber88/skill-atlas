# Project Story Film

**Turn a real project into a short, evidence-backed showcase.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Media · MIT.

## When it helps

The user wants a project demo or showcase video.

## What you get

A showcase storyboard or rendered video when tooling is available.

1. Inspect actual project screens and identify the user-visible transformation.
2. Choose a narrative arc with verifiable before and after states.
3. Build or brief a timed sequence from authorized assets.
4. Check pacing, legibility, factual claims, and export requirements.

## Try it

> Help me turn a real project into a short, evidence-backed showcase.

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-project-story-film --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Do not fabricate product behavior.
- Do not expose private screens or records.
- A storyboard is not a rendered video.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [brag](https://github.com/latent-spaces/brag). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
