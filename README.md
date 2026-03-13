# ClawDayDayUp

Daily Evolution Engine for OpenClaw and ServerClaw.

[中文说明](./README.zh-CN.md)

`ClawDayDayUp` is the public/project name.  
`龙虾天天向上` is the Chinese brand name.

Confirmed repository:

- `https://github.com/davidliuzhibo/clawdaydayup`

This is an installable OpenClaw/ServerClaw companion project for daily skill discovery, scoring, adaptive install budgeting, and policy bootstrap.

This repo is designed to be:

1. a standalone Python package
2. a skill-style runtime package
3. a reusable policy bootstrapper for OpenClaw-style projects

## What it adds

- multi-source intake:
  - OpenClaw usecases
  - Awesome OpenClaw Skills
  - ClawHub
  - EvoMap
  - Tencent SkillHub
  - local seed skills
  - failure-driven draft skills
- deterministic scoring with explainable factors
- adaptive daily install budgets
- safe-domain gating
- strategic-focus bonuses for media, content, video, publishing, and marketing related skills
- duplicate-capability penalty
- post-install usage feedback bonus

## Why this exists

Most daily evolution systems stop at "found something interesting".

This project focuses on the part that usually breaks in practice:

- how to compare candidates from very different sources
- how to avoid reinstalling near-duplicates
- how to expand faster on strong days without becoming noisy every day
- how to keep strategy aligned with the operator's interests

## Evaluation model

The packaged matrix currently includes:

- base relevance scoring
- goal-tag overlap
- keyword bonuses
- source-shape bonuses
- EvoMap confidence / GDI / streak bonuses
- strategic focus bonuses
- duplicate penalty
- usage feedback bonus

Default strategic focus terms include:

- `media`
- `content`
- `video`
- `image`
- `design`
- `marketing`
- `campaign`
- `seo`
- `social`
- `publishing`
- `brand`
- `distribution`

## Adaptive daily install rule

Let `N` be the number of candidates with `score >= 0.85`.

- if `N < 10`, install `10`
- if `10 <= N <= 20`, install `N`
- if `N > 20`, install `20`

Equivalent formula:

`effective_limit = max(10, min(20, N))`

## Why the default threshold is `0.85`

Based on the live pool sampled on `2026-03-10`:

- `0.75` was too permissive and would frequently push the day to `20`
- `0.85` produced `N = 12`

This gave a better balance between:

- not over-expanding every day
- still scaling up on unusually strong days

## Repo layout

- `SKILL.md`: skill instructions for OpenClaw/Codex-style usage
- `skill.py`: runtime entry for skill-style execution
- `pyproject.toml`: Python package metadata
- `src/serverclaw_evolution_matrix/`: installable package
- `templates/`: policy template merged into host projects
- `examples/`: example policy and usage
- `examples/quickstart.md`: shortest path from install to merged policy
- `examples/host_project_checklist.md`: post-install host-project validation
- `docs/publishing.md`: release preparation notes
- `docs/github-publish-handoff.md`: final replacement list before first public push
- `docs/github-release-copy-v0.1.0.md`: suggested GitHub description, topics, and first release copy
- `docs/release-plan-v0.1.0.md`: first-release positioning
- `tests/`: package-level verification
- `scripts/`: thin helper launchers
- `CONTRIBUTING.md`: contribution rules
- `CHANGELOG.md`: release notes starter
- `SECURITY.md`: scope and reporting guidance
- `.github/workflows/ci.yml`: baseline GitHub Actions test workflow

## Quick start

### Install as a Python package

```bash
pip install -e .
clawdaydayup print-matrix
clawdaydayup print-matrix-text
clawdaydayup preview-limit --high-score-count 12
clawdaydayup install-policy --project-root /path/to/openclaw
```

### Use as a skill repo

Clone or sync this repo into your OpenClaw/ServerClaw skills or marketplace area, then run:

```bash
python scripts/install_policy.py --project-root /path/to/openclaw
```

That will merge the daily evolution policy into the target project without deleting existing sources.

## Install policy into an existing project

```bash
clawdaydayup install-policy --project-root /path/to/openclaw
```

This writes or merges:

- `config/evolution_policy.json`

It preserves existing config where possible and ensures these defaults exist:

- `evomap_ranked_assets`
- adaptive limit settings
- strategic focus terms
- duplicate / usage feedback scoring fields
- allowed domain `evomap.ai`

## Print the matrix

```bash
clawdaydayup print-matrix
```

## Example policy

See [examples/evolution_policy.example.json](./examples/evolution_policy.example.json).

## Quickstart guide

See [examples/quickstart.md](./examples/quickstart.md).

## Host project checklist

See [examples/host_project_checklist.md](./examples/host_project_checklist.md).

## Publishing notes

See [docs/publishing.md](./docs/publishing.md).

## GitHub handoff

See [docs/github-publish-handoff.md](./docs/github-publish-handoff.md).

## GitHub release copy

See [docs/github-release-copy-v0.1.0.md](./docs/github-release-copy-v0.1.0.md).

## Release plan

See [docs/release-plan-v0.1.0.md](./docs/release-plan-v0.1.0.md).

## Status

This repo skeleton is intentionally publish-ready locally, but not yet pushed upstream. Review before publishing is expected.

Compatibility note:

- primary CLI: `clawdaydayup`
- compatibility CLI retained for now: `serverclaw-evolution-matrix`
