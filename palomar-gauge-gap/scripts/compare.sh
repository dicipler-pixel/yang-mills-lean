#!/usr/bin/env bash
# Check that Solution proves exactly the statements in Challenge, with Lean's kernel and the
# independent kernels shipped with the toolchain.
set -euo pipefail
cd "$(dirname "$0")/.."
prefix="$(lean --print-prefix)"
config="$(mktemp)"; trap 'rm -f "$config"' EXIT
python3 - "$config" "$prefix" <<'PY'
import json, os, pathlib, sys
c = json.loads(pathlib.Path("comparator.json").read_text()); p = sys.argv[2] + "/bin/"
c["external_kernels"] = {k: [p + b] for k, b in (("nanoda", "nanoda_bin"), ("con-ron", "con-ron")) if os.path.exists(p + b)}
missing = {"nanoda", "con-ron"} - set(c["external_kernels"])
if missing: sys.exit(f"independent kernels missing: {sorted(missing)}")
print("independent kernels:", sorted(c["external_kernels"]))
pathlib.Path(sys.argv[1]).write_text(json.dumps(c))
PY
lake comparator --config "$config"
