# Offline MCP and LangGraph Example

Demonstrate an actual framework-to-tool exchange without LLM inference or external application connections.

## Demonstrated contribution

Official FastMCP/MCP in-memory transport and LangGraph with traversal/unknown-tool/step-limit controls. Offline profile is process-local; not a general OS sandbox.

This repository packages an existing locally implemented Agent Learning Lab educational workflow, closes its portable source/test/fixture dependencies and retains its actual acceptance boundaries. Shared engines are attributed in source provenance; this is not a claim of an independently trained model or exclusive ownership of all included material.

## Setup and example

Python 3.14.9 and already-installed FastMCP 4.1.6, LangGraph 1.2.20 and MCP 2.3.0. Exact hashed requirements are in requirements.lock; dependency installation is a separate explicit operation and was not performed here. See OFFLINE-REPRODUCE.md and THIRD-PARTY-DEPENDENCIES.json. An optional final SDK site-packages argument is supported when using a base interpreter.

Run from this directory, preferably in a fresh scratch copy:

```sh
python -B offline_profile.py . controls
python -B offline_profile.py . test
python -B offline_profile.py . example
```

## Tests

```sh
python -B offline_profile.py . test
```

The frozen archive passed **1 test methods** and **1 CLI smoke checks**. These are known retained fictional-fixture results, not independent generalization or production accuracy. The original 55-package archive run had 171 unique project-qualified tests and 94 CLI checks; those catalogue totals are not this repository’s individual test count. P066 additionally has eleven denial controls.

## Demo

[Actual retained CLI output](DEMO.md). No graphical interface or fabricated screenshot is implied.

## Limitations and privacy

Official FastMCP/MCP in-memory transport and LangGraph with traversal/unknown-tool/step-limit controls. Offline profile is process-local; not a general OS sandbox. Only explicitly fictional/owned fixtures are included. Do not load private messages, real health/person data or credentials. No old workspace history, account profiles, model weights, downloaded SDK implementation or actual customer data is bundled. Native resource-supervisor results are host-specific evidence, not protection automatically installed for every clone.

## Attribution and licences

Original identity: **P066**. See the retained source provenance and [NOTICE.md](NOTICE.md). Existing Agent Learning Lab contributor MIT notices remain unchanged; owned synthetic fixtures retain their recorded CC0 terms. Dependencies retain their own licences and are not relicensed. New identified release-only documentation/adapters use the scoped MIT grant in RELEASE-CONTRIBUTIONS-LICENSE.txt under the owner’s delegated choice. GitHub catalogue search links are discovery links, not inspected upstream code or ownership proof.

Historical package documentation is retained in [docs/ORIGINAL-PACKAGE-README.md](docs/ORIGINAL-PACKAGE-README.md). Local publication authorisation is not evidence that a remote repository already exists.
