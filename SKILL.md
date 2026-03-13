---
name: clawdaydayup
description: Use this skill when working on ClawDayDayUp, or on OpenClaw/ServerClaw daily self-evolution, skill evaluation, adaptive install policy, source expansion, or install budgeting.
---

# ClawDayDayUp

Use this skill when the task is about:

- evaluating discovered skills
- deciding which skills should be installed
- tuning daily install limits
- merging new catalog sources such as ClawHub or EvoMap
- explaining or exporting the evaluation matrix

## Workflow

1. Inspect the target project's `config/evolution_policy.json` if it exists.
2. If the target project lacks the policy, use `scripts/install_policy.py`.
3. Keep these defaults unless the user explicitly asks to change them:
   - base limit `10`
   - threshold `0.85`
   - adaptive max `20`
4. Preserve existing catalog sources and append missing required ones.
5. Treat `github.com`, `raw.githubusercontent.com`, `clawhub.ai`, and `evomap.ai` as the default allowed domains.

## Commands

### Print the matrix

```bash
python scripts/print_matrix.py
```

### Preview adaptive limit

```bash
python scripts/preview_limit.py --high-score-count 12
```

### Install or merge policy into a host project

```bash
python scripts/install_policy.py --project-root /path/to/openclaw
```

## Notes

- This repo is meant to be installable and publishable.
- Public/project name: `ClawDayDayUp` (`龙虾天天向上`)
- Prefer updating the template and installer together so the public policy and executable behavior stay aligned.
