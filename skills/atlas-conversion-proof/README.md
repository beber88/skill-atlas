# Conversion Proof

**Prove that a conversion event means what the business thinks it means.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Growth · MIT.

## When it helps

The user needs conversion tracking implementation or debugging.

## What you get

An event specification and evidence of the tested path.

1. Define the real-world action, event name, deduplication key, and consent state.
2. Trace the event from browser or server to the target reporting system.
3. Run a controlled test and inspect payloads and reporting lag.
4. Reconcile duplicates, missing events, and attribution definitions.

## Try it

> Help me prove that a conversion event means what the business thinks it means.

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-conversion-proof --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Do not expose personal identifiers or tokens.
- Use synthetic test data when possible.
- A fired tag does not prove a reported attributable conversion.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [conversion-tracking](https://github.com/coreyhaines31/marketingskills). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
