#!/usr/bin/env python3
"""debug helper: list mismatching points of the two-strand chain gadget."""
import sys
from r29_27_glue import chain_gadget
from r29_27_lib import evaluate

L = int(sys.argv[1])
a, st, co, Z = chain_gadget(L)
val = evaluate(st, co)
m = L + 3
Zs = set(Z)
for p, v in enumerate(val):
    want = 1 if p in Zs else 0
    if v != (want, 0):
        print("point", p, "base", p & ((1 << m) - 1), "level", p >> m, "value", v, "want", want)
print("Z", Z)
