# Host Project Checklist

Use this after merging the policy into an OpenClaw-style project.

## Configuration

- verify `config/evolution_policy.json` exists
- confirm `evomap_ranked_assets` is present
- confirm `skillhub_tencent_catalog` is present
- confirm adaptive limit fields are present
- confirm strategic focus terms are present

## Safety

- confirm `allowed_domains` does not accidentally drop existing trusted domains
- confirm merge did not remove local/private sources you still need

## Runtime

- run one non-destructive evolution planning cycle
- inspect discovered sources and recommendation distribution
- confirm install volume follows the expected adaptive limit

## Reporting

- confirm the evolution report surfaces candidate names, not just counts
- confirm installed / skipped / referenced reasons are readable
