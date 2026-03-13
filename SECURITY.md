# Security

## Reporting

Please avoid posting sensitive findings in public issues before maintainers can triage them.

Share:

- affected version
- reproduction steps
- expected impact
- whether the issue can leak credentials, execute code, or corrupt project policy

## Priority risks

This project cares most about:

- unsafe policy merges that weaken source gating
- accidental deletion or corruption of existing evolution config
- malicious or untrusted domains slipping into allowed lists
- packaging mistakes that hide templates or silently change adaptive-limit defaults

## Safe contribution defaults

- preserve host project config whenever possible
- prefer additive merges over destructive rewrites
- do not widen domain allow-lists without explicit review
