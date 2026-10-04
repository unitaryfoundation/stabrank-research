"""Shared setup for the S0328 referee scripts.

The pipeline imports slice_cover, rank_exclusion, slice_lift, to_witness from
<ROOT>/verify_challenge, which is not in this repository. The referee runs
used a copy extracted from the public stabrank repository (origin/main,
f92ac76) and pointed to by S0328_VC; the dictionary cache goes to
DICKE_CACHE so that nothing is written under pipelines/.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(os.path.dirname(HERE), "pipelines")
VC = os.environ.get("S0328_VC")
if not VC or not os.path.exists(os.path.join(VC, "slice_cover.py")):
    raise SystemExit("set S0328_VC to a directory holding verify_challenge/*.py of the stabrank repository")
os.environ.setdefault("STABRANK_NO_NATIVE", "1")
sys.path.insert(0, VC)
sys.path.insert(0, PIPE)
