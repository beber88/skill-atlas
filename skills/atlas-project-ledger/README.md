# Project Ledger

**Make long work resumable through a small evidence ledger.**

An independently authored workflow package from [Skill Atlas](https://github.com/beber88/skill-atlas). Version `0.1.0-alpha.1` · Productivity · MIT.

## When it helps

The user needs a persistent plan for a multi-step project.

## What you get

Task, findings, and progress files with clear status.

1. Write the goal, owned scope, acceptance criteria, and current state.
2. Separate task sequence, discovered evidence, and progress receipts.
3. Update after a decision, completed step, or meaningful blocker.
4. Leave the next executable action and required context for resumption.

## Try it

> תשמור את התוכנית וההתקדמות בקבצים כדי שנוכל להמשיך

This is a usage brief, not a recorded successful run. Synthetic example: work on a small fictional project called Juniper, using only supplied files and clearly labeled sample data.

## Install this package

From a checked-out Skill Atlas repository:

```sh
python3 tools/atlas.py install atlas-project-ledger --dest ./local-skills
```

Review the package, then choose your agent's skill directory as `--dest` if you want to activate it. Existing destinations are never overwritten. The ZIP release also contains this package as one top-level directory.

## Automatic selection

The `SKILL.md` description defines the trigger and `agents/openai.yaml` permits implicit invocation. Hosts that support skill discovery can consider it without an exact-name command. Discovery, available tools, context, and the host determine actual routing; this package does not install global agent policy.

## Quality status

Alpha. Structure, file integrity, package boundaries, and installer behavior are checked by the repository validation tools. The four cases in `evals.json` are authored evaluation briefs; model routing, task success, and superiority over another skill have **not** been demonstrated. See [evaluation guidance](https://github.com/beber88/skill-atlas/blob/main/docs/EVALUATION.md).

## Limits

- Do not write to global memory without instruction.
- Do not mark unverified work complete.
- Do not turn routine tool calls into noisy diary entries.
- Tool-dependent work needs the relevant runtime or connector; this package provisions none.

## Provenance

New instruction text and evaluation briefs authored for Skill Atlas, maintained by [beber88](https://github.com/beber88). Capability inspiration: [planning-with-files](https://github.com/OthmanAdi/planning-with-files). No upstream instruction files, scripts, assets, logos, or private project data are included. This is not an upstream release or an endorsement by the original project.

## License

[MIT](LICENSE), covering the original files in this package. Third-party tools and services retain their own terms.
