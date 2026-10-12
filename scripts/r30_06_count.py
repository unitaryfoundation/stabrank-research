#!/usr/bin/env python3
"""Round 30 route 06: number of --split cubes of scripts/r30_06_sat.py for 4:0 x 4:0 at a given
RMAX, from the orbit counts by dimension of logs/r30_06_orbits_4040.log (box).
Usage: r30_06_count.py RMAX
"""
import sys

sys.path.insert(0, "scripts")
import r30_06_sat as S  # noqa: E402

REPS_BY_DIM = {0: 3, 1: 13, 2: 49, 3: 95, 4: 104, 5: 55, 6: 19, 7: 4, 8: 1}


def main(argv):
    rmax = int(argv[0])
    total = 0
    for d, cnt in sorted(REPS_BY_DIM.items()):
        if rmax * (1 << d) < 100:
            continue
        p = len(S.cube_profiles(8, d, rmax, 100, 10))
        total += p * cnt
        print("dim %d: %d reps x %d profiles = %d" % (d, cnt, p, p * cnt))
    print("RMAX = %d: %d cubes" % (rmax, total))


if __name__ == "__main__":
    main(sys.argv[1:])
