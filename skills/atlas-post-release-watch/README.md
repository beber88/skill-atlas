# Post Release Watch

**Verify a new release under real operating conditions.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Engineering · MIT.

## When it helps

The user asks to watch a release after deployment.

## What you get

A post-release verification receipt.

1. Identify the exact release, expected signals, and monitoring window.
2. Compare health and user-visible behavior against a pre-release baseline.
3. Investigate a meaningful deviation with logs and scoped reproduction.
4. Report stability or the required corrective action at the stopping point.

## Try it

> Help me verify a new release under real operating conditions.

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-post-release-watch --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Do not claim uptime for unobserved periods.
- Do not roll back without authorization.
- Keep monitoring within the requested duration.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [childhood](https://github.com/thedotmack/claude-mem). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
