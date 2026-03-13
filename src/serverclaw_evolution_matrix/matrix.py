from __future__ import annotations

from typing import Any, Dict, List


DEFAULT_BASE_LIMIT = 10
DEFAULT_THRESHOLD = 0.85
DEFAULT_MAX_LIMIT = 20
DEFAULT_GOALS = ["automation", "productivity", "research", "coding", "agent"]
DEFAULT_STRATEGIC_FOCUS = [
    "media",
    "content",
    "video",
    "image",
    "design",
    "marketing",
    "campaign",
    "seo",
    "social",
    "publishing",
    "brand",
    "distribution",
]


def preview_adaptive_limit(
    *,
    high_score_count: int,
    base_limit: int = DEFAULT_BASE_LIMIT,
    threshold: float = DEFAULT_THRESHOLD,
    max_limit: int = DEFAULT_MAX_LIMIT,
) -> Dict[str, Any]:
    n = max(0, int(high_score_count))
    effective_limit = max(int(base_limit), min(int(max_limit), n))
    return {
        "base_limit": int(base_limit),
        "high_score_threshold": float(threshold),
        "high_score_count": n,
        "effective_limit": int(effective_limit),
        "max_limit": int(max_limit),
        "rule": "effective_limit = max(base_limit, min(max_limit, high_score_count))",
    }


def matrix_overview() -> Dict[str, Any]:
    return {
        "sources": [
            "openclaw_usecases_repo",
            "awesome_openclaw_skills_repo",
            "clawhub_catalog",
            "evomap_ranked_assets",
            "skillhub_tencent_catalog",
            "serverclaw_seed",
            "failure_skill_drafts",
        ],
        "goals": list(DEFAULT_GOALS),
        "strategic_focus_terms": list(DEFAULT_STRATEGIC_FOCUS),
        "allowed_domains": ["github.com", "raw.githubusercontent.com", "clawhub.ai", "evomap.ai"],
        "scoring": {
            "skill_base": 0.25,
            "external_skill_ref_base": 0.20,
            "goal_overlap_cap": 0.35,
            "keyword_bonus_cap": 0.25,
            "https_bonus": 0.10,
            "sync_bonus": 0.20,
            "web_api_bonus": 0.05,
            "version_bonus": 0.05,
            "evomap_gdi_cap": 0.18,
            "evomap_confidence_cap": 0.12,
            "evomap_success_streak_cap": 0.10,
            "strategic_bonus_cap": 0.18,
            "duplicate_penalty_enabled": True,
            "duplicate_penalty_cap": 0.18,
            "usage_feedback_bonus_cap": 0.12,
            "usage_feedback_similarity_bonus_cap": 0.08,
            "min_score": 0.45,
        },
        "adaptive_limit": preview_adaptive_limit(high_score_count=12),
        "priority_order": [
            "novelty: new",
            "novelty: updated",
            "novelty: retry_candidate",
            "novelty: unchanged_applied",
            "installability: sync_ready",
            "installability: git_ready",
            "installability: reference_only",
            "installability: unknown",
        ],
    }


def matrix_as_lines() -> List[str]:
    overview = matrix_overview()
    adaptive = overview["adaptive_limit"]
    return [
        "ServerClaw Evolution Matrix",
        "Sources: " + ", ".join(overview["sources"]),
        "Goals: " + ", ".join(overview["goals"]),
        "Strategic focus: " + ", ".join(overview["strategic_focus_terms"]),
        "Allowed domains: " + ", ".join(overview["allowed_domains"]),
        f"Adaptive limit: base={adaptive['base_limit']} threshold>={adaptive['high_score_threshold']:.2f} max={adaptive['max_limit']}",
        "Priority: " + " > ".join(overview["priority_order"]),
    ]
