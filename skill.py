from __future__ import annotations

from skills.base import BaseSkill, SkillContext, SkillResult

from serverclaw_evolution_matrix.matrix import matrix_overview, preview_adaptive_limit


class EvolutionMatrixSkill(BaseSkill):
    name = "clawdaydayup"
    version = "1.0.0"
    description = "ClawDayDayUp: explain and preview the OpenClaw/ServerClaw daily evolution matrix."
    author = "ServerClaw Team"
    tags = ["clawdaydayup", "evolution", "skills", "policy", "automation"]

    def execute(self, context: SkillContext) -> SkillResult:
        payload = context.input_data if isinstance(context.input_data, dict) else {}
        mode = str(payload.get("mode", "overview")).strip().lower()
        if mode == "preview_limit":
            high_score_count = int(payload.get("high_score_count", 0) or 0)
            data = preview_adaptive_limit(high_score_count=high_score_count)
            return SkillResult(success=True, data=data)
        return SkillResult(success=True, data=matrix_overview())
