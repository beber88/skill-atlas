# Vault Sync Check

**Diagnose a headless vault workflow without conflating local and synced state.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Knowledge · MIT.

## When it helps

The user needs headless Obsidian sync setup, status, or troubleshooting.

## What you get

A sync diagnosis or verified configuration change.

1. Inspect the supported headless tool and authorized vault target.
2. Separate local files, remote sync status, credentials, and service state.
3. Identify the smallest corrective operation supported by current documentation.
4. Verify both local state and remote status when accessible.

## Try it

> Help me diagnose a headless vault workflow without conflating local and synced state.

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-vault-sync-check --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Do not expose tokens in output.
- Local file presence does not prove remote sync.
- Use existing account boundaries.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [obsidian-headless](https://github.com/obsidianmd/obsidian-skills). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
