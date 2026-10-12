"""Round 30 route 11: re-run route 05's scripts/r30_05_small.py (which drives r30_05_rm6.py)
unchanged, writing to route 11's own log so route 05's log is not overwritten.

Usage: uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_11_rerun.py
"""
import os
import runpy

runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "r30_05_small.py"),
               run_name="__main__")
