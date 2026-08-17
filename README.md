# AI Harness

“AI harness” is increasingly being used to describe a methodology/pattern for building AI projects.

This project is to use the methodology step by step and demonstrate and document for learning purpose.

## Documentation

Step-by-step record of **completed** harness steps (updated as you implement more): **[docs/learning-path.md](docs/learning-path.md)**  
Index: [docs/README.md](docs/README.md)

## Run

```bash
python main.py
```

Expected output: `Hello, world!`

## OpenSpec (spec-driven planning)

This repo uses [OpenSpec](https://openspec.dev/) for lightweight specs and change proposals in `openspec/`.

- **Explore / propose:** in Cursor, `/opsx-explore` or `/opsx-propose "your idea"`
- **CLI (Node 20+):** `npx @fission-ai/openspec@latest init` (already done) · refresh agent files with `openspec update`
- **Layout:** `openspec/specs/` (capabilities), `openspec/changes/` (in-flight work)

See [OpenSpec getting started](https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md).
