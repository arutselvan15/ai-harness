## 1. Package layout

- [x] 1.1 Create `src/ai_harness/` with `__init__.py` and move hello-world `main()` into `src/ai_harness/main.py`
- [x] 1.2 Add `src/ai_harness/__main__.py` so `python -m ai_harness` invokes `main()`
- [x] 1.3 Remove root `main.py` after entrypoints work

## 2. Packaging and uv

- [x] 2.1 Configure `[build-system]` (hatchling) and `[tool.hatch.build.targets.wheel]` `packages = ["src/ai_harness"]` or equivalent src layout
- [x] 2.2 Set `[project.scripts] ai-harness = "ai_harness.main:main"`
- [x] 2.3 Add `[dependency-groups] dev` with pytest and ruff; keep runtime dependencies empty unless required
- [x] 2.4 Run `uv lock` and commit `uv.lock`
- [x] 2.5 Verify `uv sync` and `uv run ai-harness` print `Hello, world!`

## 3. Tests and quality

- [x] 3.1 Add `tests/test_main.py` smoke test (subprocess or import + call `main()`)
- [x] 3.2 Document and run `uv run pytest`
- [x] 3.3 Run `uv run ruff check` (fix or minimal config if needed)

## 4. Documentation and harness

- [x] 4.1 Update `README.md` with uv install/sync/run/test commands
- [x] 4.2 Update `AGENTS.md` setup and verification sections for new layout
- [x] 4.3 Update `openspec/config.yaml` context (package path, uv commands)
- [x] 4.4 Append **Step 7** to `docs/learning-path.md` and refresh status/diagram
- [x] 4.5 Update `.gitignore` for `.venv` / uv artifacts if missing

## 5. Cleanup

- [x] 5.1 Remove stale local `backend/` and `frontend/` directories if they exist and are not tracked
- [x] 5.2 Run `python3 -m vulture .` (or documented equivalent) and triage any new findings

## 6. Validation

- [x] 6.1 Run `openspec validate add-python-package-layout --strict` before archive (after apply)
- [x] 6.2 Confirm all tasks above checked off before `/opsx-apply` completion review
