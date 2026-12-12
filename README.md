# Skill Atlas

### Tell your agent the job. Give it a workflow worth following.

**129 independently authored skill packages for coding, growth, research, design, documents, and focused work.**

[Browse the catalog](docs/CATALOG.md) · [עברית](README.he.md) · [Download individual packages](https://github.com/beber88/skill-atlas/releases) · [Quality & evaluation](docs/EVALUATION.md)

A good skill should help an agent recognize the task, make the right domain decisions, and show what actually worked. Skill Atlas gives each workflow a specific trigger, a nearby task it should not own, a concrete output contract, and evidence checks.

This is an **alpha workflow library**. It is not a new agent runtime. The packages use the tools available in your host. Local structural validation and installer tests are available; model routing quality and task performance remain unmeasured.

## Start with the job you have

| Your task | Start here | The result |
|---|---|---|
| Understand unfamiliar code | [Repository Map](skills/atlas-repository-map) | Architecture and execution paths grounded in files |
| Improve a weak prompt | [Prompt Contract](skills/atlas-prompt-contract) | A copyable brief with acceptance criteria |
| Plan a real marketing effort | [Marketing Operating Plan](skills/atlas-marketing-operating-plan) | Positioning, channel bets, budget assumptions, ownership |
| Check an Excel model | [Spreadsheet Workbench](skills/atlas-spreadsheet-workbench) | A workbook with formula and assumption checks |
| Explain a risky diff | [Change Impact Map](skills/atlas-change-impact-map) | Trigger-based impact analysis with precise references |
| Make an overwhelming task startable | [Focus Steps](skills/atlas-focus-steps) | A short action ladder and a clear completion condition |
| Test a user journey | [Browser Verification](skills/atlas-browser-verification) | A reproducible browser verification receipt |
| Create your own skill | [Skill Engineering](skills/atlas-skill-engineering) | A focused package with routing and behavior cases |

## Install one skill

Requires Python **3.10+** for the local tooling. No third-party Python dependencies and no network calls from the installer.

```sh
git clone https://github.com/beber88/skill-atlas.git
cd skill-atlas
python3 tools/atlas.py search "spreadsheet formulas"
python3 tools/atlas.py show atlas-spreadsheet-workbench
```

Review the package, then choose your agent's skill directory explicitly:

```sh
# Codex: use a project-specific directory from your project,
# or choose the user-level directory explicitly.
python3 tools/atlas.py install atlas-spreadsheet-workbench --dest ~/.codex/skills
```

The installer verifies the package, refuses existing destinations, rejects package symlinks and path traversal, stages a copy, and checks its bytes again before completing the installation. It does not execute package scripts or configure services.

Each package is also a separate ZIP release asset. See [installation and verification](docs/INSTALL.md). Other agents may read the same `SKILL.md` format; discovery and metadata compatibility must be checked in that host.

## What is inside every package?

- **A discriminating description:** when the workflow helps and a neighboring task it should not take over.
- **Four domain steps:** written for that capability, with a specific deliverable.
- **Evidence checks:** what to inspect before claiming success.
- **Discovery metadata:** `agents/openai.yaml` allows implicit selection in hosts that support it.
- **A package README, MIT license, file hashes, and four evaluation briefs.**

English names are not commands you must memorize. An agent with skill discovery can select from descriptions based on the conversation. Actual selection depends on the host, context, and available catalog. Local `search` is a simple keyword helper, including selected Hebrew examples; it is not the agent's routing engine.

## Browse by work

| Category | Packages | Examples |
|---|---:|---|
| Growth | 53 | Experiments, positioning, conversion, pricing, retention |
| Engineering | 28 | Code understanding, implementation, testing, release, MCP |
| Knowledge | 16 | Notes, evidence maps, source retrieval, learning paths |
| Productivity | 15 | Focus, planning, handoffs, progress, communication |
| Design | 7 | Interfaces, brand application, visual composition, themes |
| Documents | 7 | Word, PDF, spreadsheets, slides, coauthoring |
| Media | 3 | Demo stories and chat animation |

The 129 packages cover **124 workflow families**: the project ledger has six language variants. [See every package →](docs/CATALOG.md)

## Check the release yourself

```sh
python3 tools/validate.py
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

These commands check file integrity, package boundaries, discovery metadata, ZIP contents, and installer behavior. The **516 authored evaluation cases are not 516 passed model tests**. We publish that distinction because a clean package is only the beginning of a useful skill.

[Evaluation method](docs/EVALUATION.md) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md)

## Authorship and inspiration

The workflow instructions, package descriptions, evaluation briefs, catalog tooling, and installer in this repository were newly authored for this project with AI assistance, under the stewardship of [beber88](https://github.com/beber88). No upstream instruction files, scripts, assets, or logos are vendored.

The capability inventory was inspired by public projects including `i-have-adhd`, `prompt-master`, `unslop`, `obsidian-skills`, `marketingskills`, `brag`, `Understand-Anything`, `planning-with-files`, `claude-mem`, and `anthropics/skills`. See the [capability-origin map](docs/capability-origins.json). These projects retain their authorship and brands; this collection is independently maintained and is not endorsed by them. Inspiration mapping does not establish feature parity or comparative quality.

## Help make the workflows better

Try one skill on a real task. Share a reproducible result with private data removed, especially a case where it selected the wrong workflow, made an unsupported claim, or failed its delivery contract. Evidence-backed improvements are more useful than another generic instruction.

If the collection is useful, a star helps others find it. The project makes no promise about star counts or rankings.

## License

[MIT](LICENSE) for the original materials in this repository. Third-party software, services, and brands retain their own licenses and terms.
