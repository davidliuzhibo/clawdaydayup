# Contributing

## Principles

- keep policy defaults explainable
- prefer deterministic scoring over opaque heuristics
- add tests when changing scoring, limits, or installer behavior
- avoid silently deleting host-project configuration during install or merge

## Local checks

```bash
python -m unittest discover -s tests
python -m py_compile src/serverclaw_evolution_matrix/*.py skill.py
```

## Review focus

Changes should explain:

- what scoring behavior changes
- whether install volume changes
- whether any host-project defaults change
