# Project Ledger Zht

**Keep a resumable project plan in Traditional Chinese.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Productivity · MIT.

## When it helps

The user requests Traditional Chinese planning files for a multi-step task.

## What you get

A Traditional Chinese ledger with task, findings, and progress files.

1. Write the goal and acceptance criteria in Traditional Chinese.
2. Track the active step, decisions, evidence, and blockers in separate sections.
3. Update the ledger after meaningful changes rather than every tool call.
4. End with the exact next executable action.

## Try it

> Help me keep a resumable project plan in Traditional Chinese.

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-project-ledger-zht --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Do not write to global memory without instruction.
- Do not mark unverified work complete.
- Keep dates and owners explicit.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [planning-with-files-zht](https://github.com/OthmanAdi/planning-with-files). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
