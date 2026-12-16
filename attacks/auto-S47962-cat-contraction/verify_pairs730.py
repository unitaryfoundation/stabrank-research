"""Check the 730 product inequalities and the fixed ends on masked paths."""
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import json

from verify_open import R, G, v, w, m, check, costs

TARGET = 2467350000


def fixed_masks():
    # The cost of each mask and the total cancellations are checked again
    # by extra_masks(). Here check which masks admit the extra saving.
    counts = Counter()
    saving = 0
    for label,direction,words in v.PATCHES:
        if v.base.kind(direction)!=2:
            continue
        for word in words.split():
            mask = int(word,16)
            keep = [i for i in range(25) if not (mask>>i)&1]
            check(keep and all((j-i)%2 for i,j in zip(keep,keep[1:])),
                  "surviving signs alternate")
            counts[len(keep)] += 1
            free,fixed = 1,0
            for j in range(25):
                if (mask>>j)&1:
                    continue  # A copies a fixed bit
                free,fixed = 2*free+fixed,free+fixed
            check(fixed==v.base.branch_cost(len(keep)-1),"fixed endpoint")
            saving += m[label]*fixed
    check(counts=={18:27,19:10},"general mask sizes")
    return saving*v.q*(1-1/R)


def verify():
    v.q = v.flag_test()
    check(G*v.q==131506809,"one-qubit price")
    roots,base = v.starting_point()
    cut,change = costs(roots)
    rows,groups = json.loads(Path(__file__).with_name("pairs730.json").read_text())
    check(v.ints(rows) and v.ints(groups),"integer certificate")
    check(len(rows)==730 and [len(g) for g in groups]==[29,33,36,34,37,1],"test sizes")
    data = w.products(rows,roots,cut)
    w.verify_tests(*data,groups,TARGET)
    saving = fixed_masks()
    print("Extra saving at fixed ends",saving)
    B = base+change-v.extra_masks([],roots)-saving-Q(TARGET*3**48,10**12)
    print("Combined price",B)
    check(B==Q(11016801287369577336146708240710875378736681,
               172801278252100000000),"combined price")
    rate = Q("0.394556967152")
    log2 = v.base.ln(Q(2))
    check(v.base.ln(R)[1]<rate*log2[0],"small x")
    log = v.base.ln(B/2**75)
    check((192*Q("0.394556967151")-75)*log2[1]<log[0]
          and log[1]<(192*rate-75)*log2[0],"logarithm")
    print("Exact T exponent below 0.394556967152")
    print("PASS")


if __name__=="__main__":
    verify()
