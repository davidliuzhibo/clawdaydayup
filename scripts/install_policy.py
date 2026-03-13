from __future__ import annotations

import argparse
import json

from serverclaw_evolution_matrix.installer import install_policy

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Install evolution policy into a target project")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args()
    print(json.dumps(install_policy(project_root=args.project_root), ensure_ascii=False, indent=2))
