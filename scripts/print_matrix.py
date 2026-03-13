from __future__ import annotations

import json

from serverclaw_evolution_matrix.matrix import matrix_overview

if __name__ == "__main__":
    print(json.dumps(matrix_overview(), ensure_ascii=False, indent=2))
