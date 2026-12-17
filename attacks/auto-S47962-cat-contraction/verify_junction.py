"""Check the placement of the last T phase at the join (Section 26)."""
from fractions import Fraction as Q
from pathlib import Path
import json

import verify_quadratic as w
from verify_quadratic import v, m, G, check

TRIAL = Q(131454,100000)
GOAL = 2407932000


def discounts(roots):
    # Inserting A at the last site of the first path does not change
    # the label. Lengths 22 and 23 have the same power-of-two scale.
    small = v.counts(22)
    check((22+2)//3==(23+2)//3 and small.keys()<=m.keys(), "label scale")
    check(sum(small.values())==3**22 and all(small[z]<=m[z] for z in small),
          "multiplicities")
    # Count fixed branches independently by expanding at the junction last.
    free, fixed = 1, 0
    for _ in range(25):
        free, fixed = 2*free+fixed, free+fixed
    check(free+fixed==v.h and fixed==12586269025, "right fixed branches")
    check(fixed==v.base.branch_cost(24), "recurrence")
    maximum = G*v.q*fixed*(1-1/TRIAL)
    cut = {(0,)+z:int(maximum*small.get(z,0)/m[z]) for z in m}
    general = {z for z,(f,_) in roots.items() if v.base.kind(f)==2}
    check(general.isdisjoint(z for z,_,_ in v.PATCHES), "mask groups")
    count = sum(small.get(z,0) for z in general)
    check(count==7359290336, "eligible words")
    saved = Q(sum(cut[(0,)+z]*m[z] for z in general),G)
    check(saved==Q(45541076234654432692209973,1562500), "direct saving")
    print(count,"eligible words, direct saving",saved)
    return cut,saved


def verify():
    v.q = v.flag_test()
    check(G*v.q==131506809, "control price")
    roots,base = v.starting_point()
    data = json.loads(Path(__file__).with_name("quadratic.json").read_text())
    check(v.ints(data), "integer certificate")
    rows,groups = data
    cut,saved = discounts(roots)
    w.verify_tests(*w.products(rows,roots,cut),groups,GOAL)
    base -= v.extra_masks([],roots)+Q(GOAL*3**48,10**12)+saved
    print("Combined price",base)
    check(base==Q(15975523325857286779751203651137,250000000), "combined price")
    # If x<TRIAL we are already below the proposed exponent.
    check(v.base.ln(TRIAL)[1]<Q(39456,100000)*v.base.ln(Q(2))[0],
          "small x")
    v.capped(base,"0.394562728794","0.394562728796")
    print("PASS")


if __name__=="__main__":
    verify()
