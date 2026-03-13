# Release Plan v0.1.0

## Positioning

`ClawDayDayUp / 龙虾天天向上` is the public, installable version of the daily evolution policy layer used inside ServerClaw.

## Release message

The first release should emphasize:

- explainable multi-source discovery
- adaptive install budgeting
- strategic-focus weighting
- duplicate-capability control
- usage-feedback-aware scoring
- EvoMap and Tencent SkillHub aware source templates

## Suggested release assets

- repository README
- Chinese README
- example policy JSON
- quickstart guide
- publishing guide
- release checklist

## Suggested validation before tag

```bash
python -m unittest discover -s tests
python -m py_compile src/serverclaw_evolution_matrix/*.py skill.py
clawdaydayup print-matrix-text
clawdaydayup preview-limit --high-score-count 12
```
