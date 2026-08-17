# AGENTS.md

Instructions for coding agents working on this repository.

## Project overview

AI Harness is a learning repo for applying an “AI harness” methodology step by step. Application code lives in `src/ai_harness/`. Prefer minimal, focused changes that match the current scope unless the user asks to expand the project.

Human-oriented context lives in `README.md`. This file holds agent-specific setup, conventions, and workflow.

## Setup commands

- Requires Python **3.11+** (see `pyproject.toml`).
- Install [uv](https://docs.astral.sh/uv/); sync: `uv sync --all-groups`
- Run the app: `uv run ai-harness` or `uv run python -m ai_harness`
- Tests: `uv run pytest` · Lint: `uv run ruff check`

Runtime `[project.dependencies]` may stay empty; dev tools live in `[dependency-groups] dev`. Add runtime deps only when the user or an approved OpenSpec change requires them.

## OpenSpec

Spec-driven planning lives under `openspec/` ([OpenSpec](https://openspec.dev/)). Config: `openspec/config.yaml`.

- **Before sizable features:** use Cursor `/opsx-propose` (or `/opsx-explore` when requirements are unclear) to create proposal, tasks, design, and spec deltas under `openspec/changes/`.
- **Implement:** `/opsx-apply` · **Verify:** `/opsx-verify` · **Finish:** `/opsx-archive`
- **Refresh slash commands/skills after CLI upgrade:** `openspec update` (requires `@fission-ai/openspec` globally or via `npx`).
- Checked-in capabilities go in `openspec/specs/<capability>/spec.md` as they are defined.

Do not skip spec alignment for multi-step or behavioral changes unless the user explicitly wants a quick one-off edit.

## APM (agent package manager)

Declare and install shared agent primitives via [APM](https://microsoft.github.io/apm/). Manifest: `apm.yml`, lockfile: `apm.lock.yaml`, target: **cursor**.

- After changing dependencies: `apm install` (commit `apm.yml` + `apm.lock.yaml`; do not commit `apm_modules/`).
- Local project skills live in `.agents/skills/`; remote packages deploy per target when listed under `dependencies.apm`.
- Optional MCP entries under `dependencies.mcp` are policy-checked at install time.

## Code style

- Python 3.11+ with type hints on public functions (e.g. `main() -> None`).
- Package entrypoint: `src/ai_harness/main.py` (`ai_harness.main:main`).
- Match existing formatting: simple functions, no unnecessary abstractions for a learning/demo repo.

## Testing instructions

- Run `uv run pytest` before finishing tasks that change behavior.
- Run `uv run ai-harness` and confirm expected output (`Hello, world!` until the app evolves).
- Optional dead-code scan: `python3 -m vulture src tests` when vulture is installed.

## Security and secrets

- Never commit credentials, API keys, or `.env` files with secrets.
- Use environment variables or a secrets manager when external services are added later.

## Git workflow

- Create commits only when the user asks.
- When the user asks to **commit** or **push**, follow [.agents/skills/git-commit-push/SKILL.md](.agents/skills/git-commit-push/SKILL.md) (Conventional Commits rules below still apply).
- Do not force-push to `main`.
- Keep commit messages short and focused on **why**, not a file list.

### Commit message format

Use [Conventional Commits](https://www.conventionalcommits.org/) style:

```text
type: message
```

- **type** — lowercase tag describing the change (pick one):
  - `feat` — new behavior or capability
  - `fix` — bug fix
  - `docs` — documentation only (`README.md`, `AGENTS.md`, comments)
  - `chore` — maintenance (deps, tooling, `.gitignore`) without product behavior change
  - `refactor` — code change that neither fixes a bug nor adds a feature
  - `test` — adding or updating tests
  - `ci` — CI/CD configuration
  - `build` — build system or packaging (`pyproject.toml` scripts/metadata)
  - `perf` — performance improvement
  - `style` — formatting, no logic change
  - `revert` — revert a prior commit
- **message** — imperative, concise summary (no period at the end); optional body after a blank line for context.

Examples:

```text
feat: add roll-dice skill under .agents/skills
docs: document semantic commit format in AGENTS.md
fix: handle invalid die sides in main
chore: ignore local .venv directory
```

## When expanding the project

- Update `README.md` for humans (what/why/how to run).
- Update this file with new commands, layout, and test steps so agents stay aligned.
- After completing a new harness layer, append that step to [docs/learning-path.md](docs/learning-path.md) and update README / this file as needed.
