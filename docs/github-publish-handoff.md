# GitHub Publish Handoff

This repository is structurally ready for a first public push.

## Repository target

Confirmed GitHub repository:

- `https://github.com/davidliuzhibo/clawdaydayup`

If you decide to use a different slug later, update the following files:

- `pyproject.toml`
  - `Homepage`
  - `Repository`
  - `Issues`
  - `Documentation`

## Final review list

1. Confirm repository slug
- recommended slug: `clawdaydayup`

2. Confirm public naming
- English: `ClawDayDayUp`
- Chinese: `龙虾天天向上`
- subtitle: `Daily Evolution Engine for OpenClaw and ServerClaw`

3. Confirm public package naming
- package name: `clawdaydayup`
- primary CLI: `clawdaydayup`
- compatibility CLI: `serverclaw-evolution-matrix`

4. Confirm files to keep in first public release
- `README.md`
- `README.zh-CN.md`
- `SKILL.md`
- `skill.py`
- `pyproject.toml`
- `examples/`
- `docs/`
- `tests/`
- `.github/`

## Suggested first push flow

```bash
git init
git checkout -b codex/clawdaydayup-release
git add .
git commit -m "Prepare ClawDayDayUp v0.1.0"
git remote add origin https://github.com/davidliuzhibo/clawdaydayup.git
git push -u origin codex/clawdaydayup-release
```

## Suggested release headline

`ClawDayDayUp is a daily evolution engine for OpenClaw and ServerClaw, focused on explainable multi-source skill discovery, adaptive install budgeting, and safe long-term improvement.`
