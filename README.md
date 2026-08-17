# AI Harness

“AI harness” is increasingly being used to describe a methodology/pattern for building AI projects.

This project is to use the methodology step by step and demonstrate and document for learning purpose.

## Documentation

Step-by-step record of **completed** harness steps (updated as you implement more): **[docs/learning-path.md](docs/learning-path.md)**  
Index: [docs/README.md](docs/README.md)

## Setup

Install [uv](https://docs.astral.sh/uv/), then sync the environment (includes dev tools):

```bash
uv sync --all-groups
```

## Run

```bash
uv run ai-harness
```

Or:

```bash
uv run python -m ai_harness
```

Expected output: `Hello, world!`

## Test

```bash
uv run pytest
uv run ruff check
```

## OpenSpec (spec-driven planning)

This repo uses [OpenSpec](https://openspec.dev/) for lightweight specs and change proposals in `openspec/`.

- **Explore / propose:** in Cursor, `/opsx-explore` or `/opsx-propose "your idea"`
- **CLI (Node 20+):** `npx @fission-ai/openspec@latest init` (already done) · refresh agent files with `openspec update`
- **Layout:** `openspec/specs/` (capabilities), `openspec/changes/` (in-flight work)

See [OpenSpec getting started](https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md).

## APM (agent dependencies)

This repo uses [APM](https://microsoft.github.io/apm/) — a manifest for agent skills, prompts, and MCP servers (like npm for agent context).

- **Manifest:** [apm.yml](apm.yml) · **Lockfile:** [apm.lock.yaml](apm.lock.yaml)
- **Install CLI:** [APM quickstart](https://microsoft.github.io/apm/quickstart/) (`curl -sSL https://aka.ms/apm-unix | sh`)
- **After clone:** `apm install` (deploys pinned packages to supported harnesses; this repo targets **Cursor**)
- **Local skills:** `.agents/skills/` (project-authored; listed in `apm.yml` comments)

Example — add a remote package:

```bash
apm install microsoft/apm-sample-package
```
