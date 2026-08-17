# AGENTS.md

Instructions for coding agents working on this repository.

## Project overview

AI Harness is a learning repo for applying an “AI harness” methodology step by step. The codebase is intentionally small: a single Python entrypoint at the repo root. Prefer minimal, focused changes that match the current scope unless the user asks to expand the project.

Human-oriented context lives in `README.md`. This file holds agent-specific setup, conventions, and workflow.

## Setup commands

- Requires Python **3.11+** (see `pyproject.toml`).
- Run the app: `python main.py`
- Optional editable install: `pip install -e .` then `ai-harness` (console script maps to `main:main`).

No virtualenv or dependency install is required today (`dependencies` is empty).

## Code style

- Python 3.11+ with type hints on public functions (e.g. `main() -> None`).
- Keep `main.py` as the primary entrypoint unless the layout is deliberately changed.
- Match existing formatting: simple functions, no unnecessary abstractions for a learning/demo repo.
- Do not add dependencies to `pyproject.toml` without an explicit user request.

## Testing instructions

- There is no test suite yet. After adding tests, document the run command here (e.g. `pytest`).
- Before finishing a task that changes behavior, run `python main.py` and confirm expected output (`Hello, world!` until the app evolves).

## Security and secrets

- Never commit credentials, API keys, or `.env` files with secrets.
- Use environment variables or a secrets manager when external services are added later.

## Git workflow

- Create commits only when the user asks.
- Do not force-push to `main`.
- Keep commit messages short and focused on **why**, not a file list.

## When expanding the project

- Update `README.md` for humans (what/why/how to run).
- Update this file with new commands, layout, and test steps so agents stay aligned.
