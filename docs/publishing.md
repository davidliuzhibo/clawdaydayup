# Publishing Notes

## Goal

Ship `ClawDayDayUp / 龙虾天天向上` as a standalone companion package that can be:

- installed as a Python package
- cloned as a skill-style repo
- used to merge a proven daily evolution policy into an OpenClaw-style project

## Before publishing

1. Run local tests

```bash
python -m unittest discover -s tests
```

2. Smoke the CLI

```bash
clawdaydayup print-matrix-text
clawdaydayup preview-limit --high-score-count 12
```

3. Verify template coverage

Confirm `templates/evolution_policy.template.json` still includes:

- EvoMap
- Tencent SkillHub
- adaptive daily limit fields
- strategic focus terms
- duplicate penalty and usage feedback fields

4. Review wording

Double-check README / README.zh-CN / CHANGELOG / RELEASE_CHECKLIST for release accuracy.

5. Confirm repository target

Current default target is:

- `https://github.com/davidliuzhibo/clawdaydayup`

## First public release suggestion

- version: `0.1.0`
- focus: explainable multi-source evolution policy
- headline features:
  - EvoMap + SkillHub aware sources
  - adaptive install budgeting
  - strategic focus weighting
  - duplicate and usage feedback logic

## What should stay out of the first release

- environment-specific credentials
- private deployment scripts
- machine-local paths
- experimental debug artifacts
