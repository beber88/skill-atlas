# Install and verify

Read the chosen package's README and `SKILL.md` before activation. Skill text can influence an agent's future behavior. Install only packages relevant to your work.

The local installer requires Python 3.10+ and a checked-out repository. It has no package-manager dependencies and makes no network calls. `--dest` is required; nothing is installed globally by default.

```sh
python3 tools/atlas.py list
python3 tools/atlas.py search "code architecture"
python3 tools/atlas.py verify atlas-repository-map
python3 tools/atlas.py install atlas-repository-map --dest ./reviewed-skills
```

Choose the destination expected by your agent when ready. For a user-level Codex skill installation, a typical destination is `~/.codex/skills`. Check the current host documentation if your installation uses another directory. Start a new turn or refresh the host's discovery view when needed.

The installer refuses to overwrite an existing package. Review a new version separately before manually replacing an old one. It verifies a file manifest before copying and again in staging. It rejects symlinks and paths outside the package, including unexpected extra files. A manifest detects accidental changes relative to itself; it is not an independent signature or proof that the publisher is trustworthy.

## ZIP assets

Each release ZIP contains one package directory. Compare the downloaded archive's SHA-256 digest with `SHA256SUMS` from the same release, inspect its contents, and extract the chosen package to a review directory before installing. Checksums from the same publisher detect corruption, not a compromised publisher. Never extract an uninspected third-party archive over your live skill directory.

## Tool dependencies

These are workflow instructions. The document workbenches need a compatible document tool or library; browser workflows need a browser tool; knowledge workflows need authorized sources; media workflows need rendering tools. Packages do not download, enable, authenticate, or pay for these dependencies. When tools are missing, the workflow must say what remains unverified.

No changes to your global agent instructions, accounts, background observers, or memory services are included.
