"""Route 48: wrapper that re-runs route 35's scripts/r29_35_big.py in a given mode (unchanged code).
usage: uv run --with numpy python scripts/r29_48_wrap35.py cat|t6|t5
"""
import sys
import r29_35_big

r29_35_big.main(sys.argv[1])
