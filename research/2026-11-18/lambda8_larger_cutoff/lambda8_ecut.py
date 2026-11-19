#!/usr/bin/env python3
# SCRIPT: YM-LAMBDA8-ECUT-01
"""Strengthener weakest link 3 (2026-11-12): at lambda = 8 the ECUT 60 certificate lost 0.011 to the boundary.
Rerun the SAME certificate (harness certify_twosquare_extended.py, unchanged: exact build, certified floor, exact
Rayleigh quotient, integer-congruence inertia, control above E1) at a larger complete electric cutoff.
Floats only propose (s, e, z) through the harness's own propose()."""
import os, sys, json, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
from fractions import Fraction as F
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '2026-11-12/harness_strengthener'))
import certify_twosquare_extended as tw
ec = int(sys.argv[1]) if len(sys.argv) > 1 else 75
t = time.time(); C = tw.Cell(F(ec)); print('ECUT', ec, 'retained states', C.n, 'hidden reached', C.nR, 'build %.1f s' % (time.time() - t), flush=True)
T = tw.propose(C, 8.0); T['ECUT'] = ec; print('proposal', T, flush=True)
rec = tw.run_target(C, T)
print(json.dumps(rec, default=str, indent=1))
(HERE / ('lambda8_ecut%d.json' % ec)).write_text(json.dumps(rec, default=str, indent=1) + '\n')
