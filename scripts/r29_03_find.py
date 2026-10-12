#!/usr/bin/env python3
"""Round 29 route 03 helper: list ledger card files whose name starts with one of the given ids,
and print the lines of a file containing a substring.
Usage: python3 scripts/r29_03_find.py ids S0585 S0586 ...   |   python3 scripts/r29_03_find.py grep FILE TEXT
"""
import sys, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if sys.argv[1] == "ids":
    names = sorted(os.listdir(os.path.join(root, "ledger", "cards")))
    for i in sys.argv[2:]:
        print(i, [n for n in names if n.startswith(i)])
elif sys.argv[1] == "hist":  # a_max histogram of r28_02_chain.py logs (lines "trial ..: M=.. a_max=.. |Sigma|")
    import re
    for path in sys.argv[2:]:
        h = {}
        with open(os.path.join(root, path)) as fh:
            for line in fh:
                mm = re.match(r"trial \d+: M=(\d+) a_max=(\w+) \|Sigma\|", line)
                if mm:
                    h[mm.group(2)] = h.get(mm.group(2), 0) + 1
        print(path, dict(sorted(h.items())))
else:
    path, text = sys.argv[2], sys.argv[3]
    with open(os.path.join(root, path)) as fh:
        for ln, line in enumerate(fh, 1):
            if text in line:
                print(ln, line.rstrip()[:300])
