# What has actually been evaluated?

## Alpha coverage

- Package file manifests and ZIP members are checked against the files on disk.
- Discovery descriptions and implicit-invocation metadata are checked structurally.
- Installer tests exercise corruption, symlinks, traversal, unknown names, unexpected files, existing targets, verified installation, and a Hebrew catalog search.
- Each package has four authored evaluation briefs: a positive trigger, a neighboring non-trigger, missing evidence, and a missing tool.
- Model routing, generated task quality, runtime integration, performance, and improvement over upstream have not been evaluated. The local validator does not run a model.

## How to run a meaningful behavioral evaluation

Choose the host, model, model settings, available tools, source fixtures, and the exact package revision. Never use private customer data in public test records. Read the evaluation cases, then create representative task fixtures rather than a prompt that simply repeats the skill name.

For each workflow family, compare a baseline without the package and the same task with the package, using identical tools and inputs. Randomize presentation order when having a reviewer score outputs. Record attempts that fail; do not report only polished examples.

Score trigger fit, completion of the delivery contract, factual support, constraint compliance, and recovery from missing tools or data. Use task-specific checks, such as recalculated formulas for spreadsheets or a real browser path for UI verification. Report denominators, model settings, cost and runtime when measured, and the unresolved limitations.

A useful minimum public record contains:

```json
{
  "skill": "atlas-prompt-contract",
  "package_revision": "<commit>",
  "host": "<host and version>",
  "model": "<actual model>",
  "fixture": "<public reproducible fixture>",
  "baseline_result": "<artifact or receipt>",
  "with_skill_result": "<artifact or receipt>",
  "checks": [{"criterion": "<domain-specific criterion>", "passed": false}],
  "limitations": ["<what this test does not establish>"]
}
```

Do not describe package validation as behavioral success, a static scan as a safety guarantee, or one successful task as universal superiority.
