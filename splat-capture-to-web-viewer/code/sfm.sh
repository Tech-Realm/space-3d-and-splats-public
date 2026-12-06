#!/usr/bin/env bash
# usage: sfm.sh FRAMES_DIR WORK_DIR   (pycolmap in a uv venv; sequential matching for video frames)
set -euo pipefail
FR="$(cd "$1" && pwd)"; WK="$2"; mkdir -p "$WK"
VENV="${SFM_VENV:-$HOME/.cache/lp-sfm-venv}"
[ -x "$VENV/bin/python" ] || { uv venv "$VENV" && uv pip install --python "$VENV/bin/python" pycolmap; }
"$VENV/bin/python" - "$FR" "$WK" <<'EOF'
import sys, pathlib, pycolmap
fr, wk = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
db = wk / "database.db"
pycolmap.extract_features(db, fr)
pycolmap.match_sequential(db)
maps = pycolmap.incremental_mapping(db, fr, wk / "sparse")
best = max(maps.values(), key=lambda r: r.num_reg_images()) if maps else None
print("registered images:", best.num_reg_images() if best else 0, "points:", best.num_points3D() if best else 0)
EOF
