# Release Checklist

- confirm repo name and remote URL
- review README.md and README.zh-CN.md
- review LICENSE
- run:
  - `python -m unittest discover -s tests`
  - `python -m py_compile src/serverclaw_evolution_matrix/*.py skill.py`
- verify `examples/evolution_policy.example.json`
- verify `templates/evolution_policy.template.json`
- confirm version in `pyproject.toml`
- confirm no temporary test artifacts are included in commit
- confirm public wording around EvoMap publish is accurate and does not overclaim full upstream compatibility
