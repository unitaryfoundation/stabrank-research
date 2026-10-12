#!/usr/bin/env python3
"""Round 29 route 20: re-run route 16's scripts unchanged (referee reproduction).
Usage: uv run --with numpy python scripts/r29_20_rerun.py zo ARGS...   (= r29_16_zo.py ARGS)
       uv run --with numpy python scripts/r29_20_rerun.py fan ARGS...  (= r29_16_fan.py ARGS)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    if sys.argv[1] == "zo":
        import r29_16_zo
        r29_16_zo.main(sys.argv[2:])
    else:
        import r29_16_fan
        r29_16_fan.main(sys.argv[2:])
