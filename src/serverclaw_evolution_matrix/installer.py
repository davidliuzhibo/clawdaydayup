from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


def _package_root() -> Path:
    return Path(__file__).resolve().parents[2]


def load_template() -> Dict[str, Any]:
    template_path = _package_root() / "templates" / "evolution_policy.template.json"
    return json.loads(template_path.read_text(encoding="utf-8"))


def _merge_sources(existing: List[Dict[str, Any]], required: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    merged = [row for row in existing if isinstance(row, dict)]
    keys = {str(row.get("name", "")).strip().lower() for row in merged}
    for row in required:
        key = str(row.get("name", "")).strip().lower()
        if key and key not in keys:
            merged.append(row)
            keys.add(key)
    return merged


def merge_policy(existing: Dict[str, Any] | None = None) -> Dict[str, Any]:
    template = load_template()
    base = dict(existing or {})
    merged = dict(base)

    for key in [
        "enabled",
        "auto_install",
        "max_installs_per_cycle",
        "adaptive_install_limit_enabled",
        "adaptive_high_score_threshold",
        "adaptive_install_limit_max",
        "min_score",
        "skip_unchanged_installs",
        "source_round_robin_enabled",
        "failed_retry_backoff_enabled",
        "failed_retry_base_minutes",
        "failed_retry_max_minutes",
        "strategic_bonus_cap",
        "duplicate_penalty_enabled",
        "duplicate_penalty_cap",
        "usage_feedback_bonus_cap",
        "usage_feedback_similarity_bonus_cap",
    ]:
        merged.setdefault(key, template[key])

    existing_goals = list(merged.get("goal_tags", []) or [])
    for tag in template.get("goal_tags", []):
        if tag not in existing_goals:
            existing_goals.append(tag)
    merged["goal_tags"] = existing_goals

    strategic_focus = list(merged.get("strategic_focus_terms", []) or [])
    for term in template.get("strategic_focus_terms", []):
        if term not in strategic_focus:
            strategic_focus.append(term)
    merged["strategic_focus_terms"] = strategic_focus

    allowed = list(merged.get("allowed_domains", []) or [])
    for domain in template.get("allowed_domains", []):
        if domain not in allowed:
            allowed.append(domain)
    merged["allowed_domains"] = allowed

    merged["catalog_sources"] = _merge_sources(
        list(merged.get("catalog_sources", []) or []),
        list(template.get("catalog_sources", []) or []),
    )
    return merged


def install_policy(*, project_root: str) -> Dict[str, Any]:
    root = Path(project_root).resolve()
    config_dir = root / "config"
    config_dir.mkdir(parents=True, exist_ok=True)
    policy_path = config_dir / "evolution_policy.json"
    existing = None
    if policy_path.exists():
        existing = json.loads(policy_path.read_text(encoding="utf-8"))
    merged = merge_policy(existing)
    policy_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"success": True, "policy_path": str(policy_path), "created": existing is None}
