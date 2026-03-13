from __future__ import annotations

import argparse
import json
from typing import Any, Dict

from .installer import install_policy
from .matrix import matrix_as_lines, matrix_overview, preview_adaptive_limit


def _cmd_print_matrix(_: argparse.Namespace) -> Dict[str, Any]:
    payload = matrix_overview()
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return payload


def _cmd_print_matrix_text(_: argparse.Namespace) -> Dict[str, Any]:
    lines = matrix_as_lines()
    print("\n".join(lines))
    return {"lines": lines}


def _cmd_preview_limit(args: argparse.Namespace) -> Dict[str, Any]:
    payload = preview_adaptive_limit(
        high_score_count=args.high_score_count,
        base_limit=args.base_limit,
        threshold=args.threshold,
        max_limit=args.max_limit,
    )
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return payload


def _cmd_install_policy(args: argparse.Namespace) -> Dict[str, Any]:
    payload = install_policy(project_root=args.project_root)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return payload


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="ServerClaw evolution matrix helper")
    sub = parser.add_subparsers(dest="command", required=True)

    p_matrix = sub.add_parser("print-matrix", help="Print the matrix as JSON")
    p_matrix.set_defaults(func=_cmd_print_matrix)

    p_text = sub.add_parser("print-matrix-text", help="Print the matrix as text")
    p_text.set_defaults(func=_cmd_print_matrix_text)

    p_preview = sub.add_parser("preview-limit", help="Preview the adaptive daily limit")
    p_preview.add_argument("--high-score-count", type=int, required=True)
    p_preview.add_argument("--base-limit", type=int, default=10)
    p_preview.add_argument("--threshold", type=float, default=0.85)
    p_preview.add_argument("--max-limit", type=int, default=20)
    p_preview.set_defaults(func=_cmd_preview_limit)

    p_install = sub.add_parser("install-policy", help="Merge the evolution policy into a target project")
    p_install.add_argument("--project-root", required=True)
    p_install.set_defaults(func=_cmd_install_policy)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
