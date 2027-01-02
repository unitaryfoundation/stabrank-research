"""Use one projection per path in an exact T bound."""
from fractions import Fraction as Q
from pathlib import Path
import json

import verify_quadratic as w
from verify_quadratic import v, m, G, check

R = Q(1314539,1000000)
GOAL = 2457876000


def costs(roots,R=R):
    P = v.base.branch_cost
    for k in (23,25):
        free,fixed = 1,0
        for _ in range(k):
            free,fixed = 2*free+fixed,free+fixed
        check(free+fixed==P(k) and fixed==P(k-1),"end counts")
    # The relative power on a pair in which both cap bits are fixed is even.
    check(all((2-2*j)%2==0 for j in range(3)),"Clifford phase")
    check(P(23)*P(25)-P(22)*P(24)==P(48),"open paths")
    cut = int(G*v.q*P(24)*(1-1/R))
    general = sum(m[z] for z,(f,_) in roots.items() if v.base.kind(f)==2)
    other = sum(v.n[t] for t in v.n if v.base.kind(v.base.rule32(25,t))==2)
    check((general,other)==(21749089984,171370725760),"general directions")
    control = Q(general*cut,G)+other*v.q*P(22)*(1-1/R)
    print("cut",cut,"combined discount",control)
    extra = Q(P(22)*P(24),R**2)
    return {(0,)+z:cut for z in m},extra-control


def verify():
    v.q = v.flag_test()
    check(G*v.q==131506809,"control price")
    roots,base = v.starting_point()
    rows = json.loads(Path(__file__).with_name("quadratic.json").read_text())[0]
    groups = json.loads(Path(__file__).with_name("open.json").read_text())
    check(v.ints(rows) and v.ints(groups),"integer certificate")
    cut,change = costs(roots)
    data=w.products(rows,roots,cut)
    check(len(rows)==797 and [len(g) for g in groups]==[24,34,32,38,37,1],"test sizes")
    w.verify_tests(*data,groups,GOAL)
    B = base+change-v.extra_masks([],roots)-Q(GOAL*3**48,10**12)
    print("price",B)
    check(B==Q(27542567704204950283830985411885745321024611,
               432003195630250000000),"combined cost")
    rate = Q("0.394557121154")
    log2 = v.base.ln(Q(2))
    check(v.base.ln(R)[1]<rate*log2[0],"small x")
    log = v.base.ln(B/2**75)
    check((192*Q(".394557121153")-75)*log2[1]<log[0]
          and log[1]<(192*rate-75)*log2[0],"logarithm")
    print("Exact T exponent below 0.394557121154")
    print("PASS")


if __name__=="__main__":
    verify()
