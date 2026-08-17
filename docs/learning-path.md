# AI harness learning path

This document lists **only harness steps already implemented in this repo**, in the order they were built. Do not add planned or “next” steps here—when you finish the next layer of the harness, **append a new step** (and update the diagram below).

**What is an AI harness?** A thin layer of repo conventions—runnable app, human docs, agent docs, skills, and verification—so AI-assisted work stays aligned instead of ad-hoc prompting.

**Current status:** Steps 1–8 complete.

---

## Step 1 — Runnable baseline (human-first)

**Goal:** A tiny project that runs locally; README explains it for people, not agents.

| In this repo | Learning links |
|--------------|----------------|
| `main.py`, `pyproject.toml`, [README](../README.md) | [Python 3 documentation](https://docs.python.org/3/) |
| Run: `python main.py` | [Packaging user guide (pyproject.toml)](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) |

**Done when:** Anyone can clone, run one command, and see expected output.

---

## Step 2 — Agent operating manual (`AGENTS.md`)

**Goal:** Put build steps, style, tests, and git rules where agents expect them—without bloating the README.

| In this repo | Learning links |
|--------------|----------------|
| [AGENTS.md](../AGENTS.md) | [AGENTS.md open format](https://agents.md/) |
| README stays short for humans | [AGENTS.md FAQ (nested files, conflicts)](https://agents.md/#faq) |

**Done when:** `AGENTS.md` lists setup, how to verify changes, and workflow rules agents should follow.

---

## Step 3 — Semantic git history

**Goal:** Commits are scannable for humans and automation; agents use one consistent format.

| In this repo | Learning links |
|--------------|----------------|
| Commit format in [AGENTS.md](../AGENTS.md#commit-message-format) | [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) |

**Done when:** Messages look like `docs: explain learning path` or `feat: add dice roll helper`.

---

## Step 4 — Project skills (reusable agent procedures)

**Goal:** Encode repeatable workflows (slash commands, checklists, commands) as skills instead of one-off chat instructions.

| In this repo | Learning links |
|--------------|----------------|
| [.agents/skills/roll-dice/SKILL.md](../.agents/skills/roll-dice/SKILL.md) | [AGENTS.md — format for guiding agents](https://agents.md/) |
| Invoke in Cursor: `/roll-dice` | [Cursor Docs — Skills](https://cursor.com/docs/context/skills) |

**Done when:** At least one skill lives under `.agents/skills/<name>/SKILL.md` with clear triggers and steps.

---

## Step 5 — Curated marketplace skill (dead-code before cleanup)

**Goal:** Install a reviewed shared skill, record provenance, and use Vulture before blind Python cleanup.

| In this repo | Learning links |
|--------------|----------------|
| [skills-lock.json](../skills-lock.json) | [Agent Skill Exchange](https://agentskillexchange.com/) |
| [Vulture skill](../.agents/skills/find-unused-python-code-before-cleanup-refactors-with-vulture/SKILL.md) | [Skill listing: Vulture dead-code pass](https://agentskillexchange.com/skills/find-unused-python-code-before-cleanup-refactors-with-vulture/) |
| Source repo on GitHub | [github.com/agentskillexchange/skills](https://github.com/agentskillexchange/skills) |
| Run: `python3 -m pip install vulture` then `python3 -m vulture .` | [Vulture (upstream)](https://github.com/jendrikseipp/vulture), [PyPI](https://pypi.org/project/vulture/) |

**Install example (Cursor CLI):**

```bash
npx --yes skills add agentskillexchange/skills \
  -s "Find unused Python code before cleanup refactors with Vulture" \
  -y -a cursor
```

**Done when:** Skill is under `.agents/skills/`, `skills-lock.json` is updated, and Vulture is available for pre-refactor scans (triage false positives before deleting code).

---

## Step 6 — OpenSpec (spec-driven planning)

**Goal:** Keep requirements and change plans in the repo so agents and humans align before and during implementation.

| In this repo | Learning links |
|--------------|----------------|
| [openspec/config.yaml](../openspec/config.yaml) | [OpenSpec](https://openspec.dev/) |
| `openspec/specs/` (capabilities), `openspec/changes/` (proposals) | [Getting started](https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md) |
| Cursor: `/opsx-propose`, `/opsx-apply`, `/opsx-archive` (see `.cursor/commands/`) | [How commands work](https://github.com/Fission-AI/OpenSpec/blob/main/docs/how-commands-work.md) |
| Refresh after CLI upgrade: `openspec update` | [OpenSpec on GitHub](https://github.com/Fission-AI/OpenSpec/) |

**Initialize (already done in this repo):**

```bash
npx --yes @fission-ai/openspec@latest init --tools cursor --no-animation --force
```

**Done when:** `openspec/` exists, Cursor OpenSpec commands/skills are present, and new features start from a change under `openspec/changes/` when scope is non-trivial.

---

## Step 7 — Python package layout and uv

**Goal:** Standard `src/` package, locked dependencies, and automated smoke tests so the repo scales beyond a single root script.

| In this repo | Learning links |
|--------------|----------------|
| `src/ai_harness/`, `uv.lock`, [pyproject.toml](../pyproject.toml) | [uv documentation](https://docs.astral.sh/uv/) |
| Run: `uv sync --all-groups`, `uv run ai-harness` | [src layout vs flat](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) |
| Test/lint: `uv run pytest`, `uv run ruff check` | [pytest docs](https://docs.pytest.org/en/stable/) |
| Change that introduced layout: `openspec/changes/archive/2026-08-16-add-python-package-layout/` | [Hatchling](https://hatch.pypa.io/latest/) |

**Done when:** No root `main.py`; package installs via uv; tests pass; README and AGENTS.md document uv commands.

---

## Step 8 — APM (agent package manager)

**Goal:** Declare agent context dependencies in a portable manifest with a lockfile, aligned with Cursor and local `.agents/skills/`.

| In this repo | Learning links |
|--------------|----------------|
| [apm.yml](../apm.yml), [apm.lock.yaml](../apm.lock.yaml) | [APM](https://microsoft.github.io/apm/) |
| Target: `cursor` · `includes: auto` | [Quickstart](https://microsoft.github.io/apm/quickstart/) |
| After clone: `apm install` | [Install APM CLI](https://microsoft.github.io/apm/) (`aka.ms/apm-unix`) |
| Local skills under `.agents/skills/` | [Package anatomy](https://microsoft.github.io/apm/) (manifest schema) |

**Initialize (already done in this repo):**

```bash
apm init -y --target cursor
apm lock
```

**Done when:** `apm.yml` and `apm.lock.yaml` are committed, `apm_modules/` is gitignored, and README/AGENTS.md document `apm install`.

---

## Progress (implemented steps)

```mermaid
flowchart LR
  A[Step 1 Baseline] --> B[Step 2 AGENTS.md]
  B --> C[Step 3 Commits]
  C --> D[Step 4 Project skills]
  D --> E[Step 5 Marketplace + Vulture]
  E --> F[Step 6 OpenSpec]
  F --> G[Step 7 Package + uv]
  G --> H[Step 8 APM]
```

---

## After you implement the next step

1. Ship the change in the repo (code, config, skills, etc.).
2. Update [README](../README.md) and [AGENTS.md](../AGENTS.md) as needed.
3. **Append** a new “Step N — …” section to this file with goal, “In this repo” pointers, learning links, and “Done when”.
4. Update **Current status** at the top and extend the mermaid diagram.

Do not maintain a separate backlog in this file—only completed steps.
