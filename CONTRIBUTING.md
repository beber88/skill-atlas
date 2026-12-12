# Contributing

Improve an actual task outcome. Describe the user request, what failed, the relevant source fixture, and the expected result. Remove private data, credentials, and identifying customer details.

Definitions live in `tools/definitions.txt`. Each row has nine fields: capability origin key, package slug, category, promise, trigger, four semicolon-separated domain steps, output contract, semicolon-separated checks, and a neighboring non-trigger. Public package copy lives in `tools/editorial.txt`: one row per package slug with a headline, a concrete audience problem, and a copyable example brief. These fields must stay consistent with the actual workflow and must not imply measured results that do not exist.

Update the relevant source and run `python3 tools/build.py`; the package files, catalog and ZIPs are generated. Do not manually change generated package hashes or ZIP archives.

For behavior changes, add a reproducible evaluation record and label whether it has been run. Preserve the distinction between structural validation and model behavior. Do not add borrowed instructions, scripts, or assets without documenting their source and license.

Before a pull request:

```sh
python3 tools/build.py
python3 tools/validate.py
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

Use focused changes. State what user behavior improves, how it was checked, and what remains untested. Do not claim performance or safety from an unexecuted scenario.
