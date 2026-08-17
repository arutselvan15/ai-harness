## Why

The repo still uses a flat `main.py` at the root with no dependency or dev-tooling story. That was fine for the first harness steps, but it does not scale for tests, locked dependencies, or agent-friendly conventions. Moving to a standard `src/` package layout and explicit dependency management makes the next learning steps (tests, CI, features) reproducible for humans and coding agents.

## What Changes

- Introduce installable package **`ai_harness`** under `src/ai_harness/` with the current hello-world behavior.
- **BREAKING:** Remove root `main.py`; entry becomes `ai_harness.main:main` via `[project.scripts]` and `python -m ai_harness`.
- Add **`uv`**-based workflow: `pyproject.toml` as source of truth, `uv.lock` for reproducible installs, `[dependency-groups]` or optional dev deps for pytest and ruff.
- Add `tests/` with a minimal smoke test.
- Update human and agent docs (`README.md`, `AGENTS.md`, `openspec/config.yaml` context) and append **Step 7** to `docs/learning-path.md` after implementation.
- Ignore or remove stale local scaffold dirs (`backend/`, `frontend/`) if present—they are not part of the tracked layout.

## Capabilities

### New Capabilities

- `project-layout`: Standard Python `src` layout, package entrypoint, documented run/install commands, and alignment with harness documentation.

### Modified Capabilities

<!-- none - openspec/specs/ had no prior capabilities -->

## Impact

- **Runtime:** Same user-visible behavior (`Hello, world!`) via new entry paths.
- **Developers:** Install/sync with `uv sync`; run via `uv run ai-harness` or `uv run python -m ai_harness`.
- **Agents:** AGENTS.md and OpenSpec `context` must reference the package layout, not root `main.py`.
- **CI (future):** Can run `uv run pytest` without ad hoc pip installs.
