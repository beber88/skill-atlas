# Skill Atlas

### Give your AI agent a clear definition of done.

**129 focused workflows with copyable task briefs, concrete outputs, and checks before calling the work finished.**

Pick the job in front of you: understand unfamiliar code, review a spreadsheet, plan a launch, improve a page, or finish a document. Open the workflow, see what it should deliver, and install the package you need.

[Find your workflow](docs/CATALOG.md) · [Download a skill](https://github.com/beber88/skill-atlas/releases/tag/v0.1.0-alpha.2) · [Star Skill Atlas](https://github.com/beber88/skill-atlas) · [עברית](README.he.md)

**Open source · MIT · 129 separate ZIPs · Python installer with no third-party dependencies**

Alpha release. Package integrity and installer behavior are checked. Real-task performance and model routing remain unmeasured. [See exactly what is tested](docs/EVALUATION.md).

## Find yourself in the work

| The job you need to finish | Start here | The delivery contract |
|---|---|---|
| “I need to change code I don't understand yet.” | [Repository Map](skills/atlas-repository-map) | Entry points, a traced execution path, and file-backed architecture |
| “My agent keeps guessing what I mean.” | [Prompt Contract](skills/atlas-prompt-contract) | A copyable brief with inputs, constraints, and acceptance checks |
| “The spreadsheet balances, but can I explain the numbers?” | [Spreadsheet Workbench](skills/atlas-spreadsheet-workbench) | Formula checks, source traceability, and explicit assumptions |
| “This diff is small. What else could it affect?” | [Change Impact Map](skills/atlas-change-impact-map) | Affected callers, contracts, triggering conditions, and focused checks |
| “We have a marketing budget. What do we do next?” | [Marketing Operating Plan](skills/atlas-marketing-operating-plan) | Positioning, channel bets, budget scenarios, and owned next steps |
| “I need to prove the user journey works.” | [Browser Verification](skills/atlas-browser-verification) | Observed browser results and reproducible failures |
| “The task feels too large to start.” | [Focus Steps](skills/atlas-focus-steps) | A manageable sequence and a first action you can take |
| “I need a deck someone can edit and present.” | [Slide Workbench](skills/atlas-slide-workbench) | An editable file with a story and rendered-layout checks |

[Browse all 129 packages →](docs/CATALOG.md)

## Try one useful workflow

Clone the collection, find a task, and read the brief. Local tooling requires **Python 3.10+**.

```sh
git clone https://github.com/beber88/skill-atlas.git
cd skill-atlas
python3 tools/atlas.py search "code architecture"
python3 tools/atlas.py show atlas-repository-map
```

After reviewing the files, choose your agent's skill directory explicitly:

```sh
python3 tools/atlas.py install atlas-repository-map --dest ~/.codex/skills
```

The installer checks package bytes, refuses existing destinations, and rejects unexpected files, symlinks, and path traversal. It makes no network calls and does not configure services. You can also [download one ZIP](https://github.com/beber88/skill-atlas/releases/tag/v0.1.0-alpha.2) and inspect it first. [Installation details](docs/INSTALL.md).

## Know what to ask for and what should come back

**Example brief for Repository Map**

> Map this repository for a new contributor. Trace one request from entrypoint to persistence and link every major claim to code.

**The requested delivery**

A repository map with the actual entrypoints, the modules on that path, file references supporting the explanation, and a clear account of uninspected areas.

That is an illustrative task brief and delivery shape, not a recorded benchmark result. Every package has its own brief and task-specific checks, so you can evaluate a workflow on work that matters to you.

## Built to be inspected

| Inside the package | Why it is there |
|---|---|
| A specific trigger and a neighboring non-trigger | Help the agent choose the right kind of work |
| Four domain steps and a delivery contract | Make the expected result concrete |
| Evidence checks | Keep proposed work separate from verified results |
| `SKILL.md` and discovery metadata | Let supporting hosts consider a skill from the conversation |
| README, MIT license, file manifest, and four evaluation briefs | Make the package reviewable and its limits visible |

You do not need to remember exact skill names in a host that supports discovery. Selection depends on that host, its catalog, and the conversation. The local search command is a keyword helper, with selected Hebrew examples; it is not the host's routing engine.

## Choose your area

| Work | Packages | What you can explore |
|---|---:|---|
| Growth | 53 | Positioning, copy, experiments, pricing, conversion, retention |
| Engineering | 28 | Code understanding, implementation, browser tests, release, MCP |
| Knowledge | 16 | Notes, source evidence, retrieval, learning paths |
| Productivity | 15 | Focus, project ledgers, handoffs, progress, communication |
| Design | 7 | Interfaces, brand application, visual composition, themes |
| Documents | 7 | Word, PDF, spreadsheets, slides, coauthoring |
| Media | 3 | Project showcases, short demos, chat animation |

The 129 packages cover 124 workflow families; the project ledger has six language variants.

## Check the parts we can prove today

```sh
python3 tools/validate.py
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

Validation checks file manifests, discovery metadata, package boundaries, and ZIP contents. Tests cover installer behavior and reproducible builds. The **516 authored evaluation cases still need model runs**; they are not presented as passed behavioral tests.

Tool-dependent work needs the relevant runtime or connector in your host. The packages do not install those dependencies. [Evaluation](docs/EVALUATION.md) · [Static review](docs/STATIC-REVIEW.md) · [Roadmap](docs/ROADMAP.md).

## Keep the useful workflows close

If you found a workflow you want to try, **[star Skill Atlas](https://github.com/beber88/skill-atlas) to bookmark the collection**. Then try one package on a real task. A reproducible result with private data removed helps us improve the next revision.

Contributions are welcome when they improve a specific task outcome. [Share a workflow result](https://github.com/beber88/skill-atlas/issues/new?template=workflow-result.md) · [Contribution guide](CONTRIBUTING.md).

## Authorship and license

The workflow instructions, copy, evaluation briefs, and local tooling were newly authored for Skill Atlas with AI assistance, under the stewardship of [beber88](https://github.com/beber88).

Public projects including `i-have-adhd`, `prompt-master`, `unslop`, `obsidian-skills`, `marketingskills`, `brag`, `Understand-Anything`, `planning-with-files`, `claude-mem`, and `anthropics/skills` inspired the capability inventory. Their authorship and brands remain theirs. No upstream instruction files, scripts, assets, or logos are vendored. [Capability-origin map](docs/capability-origins.json).

[MIT](LICENSE) covers the original materials here. Third-party tools and services retain their own licenses and terms. This is an independently maintained collection; comparative quality has not been established.
