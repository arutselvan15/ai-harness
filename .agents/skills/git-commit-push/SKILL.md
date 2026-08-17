---
name: git-commit-push
description: >-
  Commit and push repository changes using this project's Conventional Commits
  rules and git safety checks. Use when the user asks to commit, push, or
  commit and push to main (or the current branch).
---

# Git commit and push

Use this skill when the user explicitly asks to **commit**, **push**, or **commit and push**.

## Rules (this repo)

- **Only commit when the user asks** — never commit proactively.
- **Do not force-push** to `main` (warn if requested).
- **Do not** stage secrets (`.env`, credentials, tokens) or local env dirs (`.venv/`, `__pycache__/`).
- **Do not** change git config.

## Commit message format

Conventional Commits (see [AGENTS.md](../../../AGENTS.md)):

```text
type: message
```

Types: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `ci`, `build`, `perf`, `style`, `revert`.

Message: imperative, short, focused on **why**; optional body after a blank line.

Examples:

```text
docs: add OpenSpec change for python package layout
feat: adopt src layout and uv dependency management
chore: add git-commit-push skill
```

## Workflow

1. Inspect (run in parallel when possible):
   - `git status`
   - `git diff` and `git diff --staged`
   - `git log -3 --oneline` (match recent style)

2. Stage only files that belong to the requested work.

3. Commit with a HEREDOC message:

```bash
git commit -m "$(cat <<'EOF'
type: short summary

Optional body with context.
EOF
)"
```

4. Push (default branch is usually `main`):

```bash
git push origin main
```

If the branch tracks another remote branch, use `git push -u origin HEAD` when needed.

5. Report: commit hash, summary of files, push result, final `git status`.

## Learning-friendly splits

When the user is demonstrating harness workflow, prefer **separate commits** for:

- OpenSpec planning only (`openspec/changes/...`) → often `docs: ...`
- Implementation apply → often `feat: ...` or `chore: ...`

Do not combine unrelated planning and code unless the user asks for one commit.

## If commit fails

- Hook rejected the commit: fix the issue and create a **new** commit (do not amend unless user explicitly asked and amend rules apply).
- Nothing to commit: say so; do not create an empty commit.
