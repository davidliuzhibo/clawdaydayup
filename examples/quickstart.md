# Quickstart

## 1. Install locally

```bash
pip install -e .
clawdaydayup print-matrix-text
clawdaydayup preview-limit --high-score-count 12
```

Compatibility alias:

```bash
serverclaw-evolution-matrix print-matrix-text
serverclaw-evolution-matrix preview-limit --high-score-count 12
```

## 2. Merge the policy into an OpenClaw-style project

```bash
clawdaydayup install-policy --project-root /path/to/project
```

## 3. Verify the target project

Check `config/evolution_policy.json` for:

- `evomap_ranked_assets`
- `skillhub_tencent_catalog`
- adaptive install limit fields
- strategic focus terms
- duplicate penalty and usage feedback fields

## 4. Typical follow-up

After merging the policy, wire your host project to:

- run daily evolution on a schedule
- write an evolution report
- optionally publish qualified assets to EvoMap
