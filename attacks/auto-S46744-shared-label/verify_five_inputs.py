"""Build the C++17 enumeration and check the support bounds and equality cases."""

import subprocess
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_fibers import check, compress, mixed


def supports():
    # Delete each one of four designated coordinates. The first check
    # allows the fifth bit to be arbitrary. In the second it is fixed.
    cases = 0
    for width, size, bound in [(5, 4, 12), (4, 8, 20)]:
        best = 4 * size
        for words in combinations(range(1 << width), size):
            total = sum(len({x & ~(1 << j) for x in words}) for j in range(4))
            best = min(best, total)
            cases += 1
        check(best == bound, "support projection minimum")
    print("Support projections on", cases, "word sets")


def placements():
    count = 0
    for b in (1, 2, 4, 8, 16, 32):
        for subset in range(32):
            if (1 << subset.bit_count()) != b:
                continue
            ranks = mixed(5, b, [(x, compress(x, subset), compress(x, 31-subset), 1)
                                 for x in range(32)])
            check(sum(ranks) == 243, "ordinary placement")
            count += 1
    print("Equality for all", count, "placements", flush=True)


if __name__ == "__main__":
    supports()
    placements()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "five_inputs"
        src = Path(__file__).resolve().with_name("five_inputs.cpp")
        subprocess.run(["c++", "-std=c++17", "-O3", str(src), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
