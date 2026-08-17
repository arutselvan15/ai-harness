# project-layout Specification

## Purpose
Define how the AI Harness application is packaged, installed, and run so humans and agents use one standard Python layout and reproducible dependencies.

## Requirements

### Requirement: Source layout

The repository SHALL place importable application code under `src/ai_harness/` as an installable Python package. The repository SHALL NOT keep application logic in a root-level `main.py` after this change is applied.

#### Scenario: Package import path

- **WHEN** the project is installed in editable or normal mode
- **THEN** `import ai_harness` succeeds and exposes the application entry module

### Requirement: Application entrypoint

The system SHALL provide a console script named `ai-harness` that runs the same behavior as the current hello-world demo. The system SHALL support module execution via `python -m ai_harness`.

#### Scenario: Console script output

- **WHEN** a user runs the documented console script after install/sync
- **THEN** the process prints `Hello, world!` to standard output and exits successfully

#### Scenario: Module execution

- **WHEN** a user runs `python -m ai_harness` from a synced environment
- **THEN** the process prints `Hello, world!` to standard output and exits successfully

### Requirement: Reproducible dependency management

The project SHALL declare Python version bounds and dependencies in `pyproject.toml`. The project SHALL include a committed lockfile produced by `uv` so `uv sync` reproduces the same dependency set on a clean machine.

#### Scenario: Clean environment sync

- **WHEN** a developer clones the repository and runs the documented `uv sync` command
- **THEN** a virtual environment is populated with locked dependencies without manual pip installs

### Requirement: Development dependencies

The project SHALL declare development-only tools (at minimum pytest and ruff) separately from runtime dependencies. Runtime dependencies MAY remain empty for the hello-world phase.

#### Scenario: Dev tools available after sync

- **WHEN** a developer runs `uv sync` including dev dependencies
- **THEN** pytest and ruff are available in the project environment

### Requirement: Automated smoke verification

The project SHALL include at least one automated test under `tests/` that verifies the hello-world entry behavior.

#### Scenario: Test suite passes

- **WHEN** a developer runs the documented test command
- **THEN** all tests pass and confirm expected greeting output or exit code

### Requirement: Harness documentation alignment

After implementation, human and agent documentation SHALL describe the new install, run, and test commands. The learning path SHALL gain a new completed step documenting this layout.

#### Scenario: README run instructions

- **WHEN** a reader follows README install/run steps
- **THEN** instructions reference `uv` and the `ai_harness` package rather than root `python main.py` alone

#### Scenario: Agent instructions

- **WHEN** a coding agent reads AGENTS.md and OpenSpec project context
- **THEN** entrypoint and verification commands match the `src/ai_harness` layout
