## Context

See [proposal.md](./proposal.md) for motivation. Today the app is a single root `main.py` with a minimal `pyproject.toml` and no lockfile or test suite. OpenSpec and harness docs still reference the flat layout.

## Goals / Non-Goals

**Goals:**

- Adopt **src layout** with package name `ai_harness` (PEP 503 normalized from project name `ai-harness`).
- Use **uv** for lockfile + sync (`uv.lock` committed).
- Add **dev** dependency group: `pytest`, `ruff` (runtime deps stay empty unless needed later).
- Add **tests/** smoke test for greeting behavior.
- Update README, AGENTS.md, `openspec/config.yaml` context, and learning-path Step 7 after apply.

**Non-Goals:**

- New product features beyond preserving hello-world behavior.
- CI workflow (future harness step).
- Poetry/pip-tools/pipenv; standardize on uv only for this repo.
- Publishing to PyPI.

## Decisions

### 1. `src/` layout vs flat package at repo root

**Choice:** `src/ai_harness/`  
**Rationale:** Avoids accidental imports from repo root; matches PyPA guidance and scales to tests/CI.  
**Alternatives:** Keep flat `main.py` (rejected—does not meet layout goal); top-level `ai_harness/` without `src/` (acceptable but weaker for teaching).

### 2. Build backend

**Choice:** `[build-system]` with `hatchling` (common default with uv).  
**Rationale:** Minimal config for a pure Python package.  
**Alternatives:** setuptools (more boilerplate).

### 3. Dependency manager

**Choice:** **uv** with committed `uv.lock`.  
**Rationale:** Single tool for venv + lock + run; good fit for agent docs (`uv run pytest`).  
**Alternatives:** pip-tools (fine but two-step); Poetry (heavier).

### 4. Dev dependencies

**Choice:** `[dependency-groups] dev` (uv-native) containing `pytest`, `ruff`.  
**Rationale:** Clear separation from runtime `[project.dependencies]`.  
**Alternatives:** `[project.optional-dependencies] dev` (also valid; uv supports both).

### 5. Entrypoint

**Choice:** Move `main()` to `src/ai_harness/main.py`; `[project.scripts] ai-harness = "ai_harness.main:main"`; support `python -m ai_harness` via `__main__.py` or package `__init__` pattern.  
**Rationale:** One canonical function; script and `-m` both documented.

### 6. Stale local scaffolds

**Choice:** Delete untracked `backend/` and `frontend/` if present on disk during apply; do not reintroduce in git.  
**Rationale:** Reduces confusion for Vulture and agents.

## Risks / Trade-offs

- **[Risk] Contributors without uv** → Mitigation: README documents installing uv; `uv` is the single blessed path for this learning repo.
- **[Risk] Breaking muscle memory (`python main.py`)** → Mitigation: BREAKING called out in proposal; README shows `uv run ai-harness`.
- **[Risk] Lockfile churn** → Mitigation: commit lock only when deps change; use `uv lock` in tasks.

## Migration Plan

1. Add package tree and move hello-world logic.
2. Expand `pyproject.toml`; run `uv lock` / `uv sync`.
3. Remove root `main.py`.
4. Add tests; run `uv run pytest`.
5. Update docs and learning path; verify OpenSpec context.
6. Rollback: revert commit(s) restoring flat layout (no data migration).

## Open Questions

None—scope is fixed for this change.
