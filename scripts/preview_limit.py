from __future__ import annotations

import argparse
import json

from serverclaw_evolution_matrix.matrix import preview_adaptive_limit

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preview adaptive limit")
    parser.add_argument("--high-score-count", type=int, required=True)
    parser.add_argument("--base-limit", type=int, default=10)
    parser.add_argument("--threshold", type=float, default=0.85)
    parser.add_argument("--max-limit", type=int, default=20)
    args = parser.parse_args()
    print(
        json.dumps(
            preview_adaptive_limit(
                high_score_count=args.high_score_count,
                base_limit=args.base_limit,
                threshold=args.threshold,
                max_limit=args.max_limit,
            ),
            ensure_ascii=False,
            indent=2,
        )
    )
