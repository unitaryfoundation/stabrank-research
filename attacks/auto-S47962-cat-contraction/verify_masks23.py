"""Count masks that change the cost of the 23-site corrections."""
from collections import Counter
from fractions import Fraction as Q
from math import comb

import verify_balance as b
from verify_balance import R, check, v

MASKS = (
    0x000066f, 0x000d81b, 0x000f630, 0x001e186, 0x0030333, 0x0030d98,
    0x0033606, 0x00631e0, 0x00c0783, 0x00c6c0c, 0x00d80d8, 0x01818c6,
    0x019830c, 0x01b60c0, 0x01ec003, 0x03000f3, 0x0303d80, 0x030c06c,
    0x0363018, 0x03c0360, 0x06066c0, 0x0618c06, 0x0631860, 0x066c300,
    0x06c001e, 0x0c01b01, 0x0c06063, 0x0c36018, 0x0c60cc0, 0x0cdb000,
    0x0d80c30, 0x100c1b1, 0x1036c01, 0x107800d, 0x10c1861, 0x1300619,
    0x1603007, 0x17b0001, 0x18030d8, 0x1818660, 0x1860036, 0x1986300,
    0x1b0d800, 0x1e0018c,
)


SAVING = Q(51341833102410150777801979657,164317187500)
PRICE = Q(14098586610804485929091499921153499799361,221185131380000000)


def totals(masks=MASKS):
    P = v.base.branch_cost
    fee = 0
    for e in masks:
        keep = [i for i in range(25) if not (e>>i)&1]
        check(0<e<(1<<25) and len(keep)>=1 and
              all((j-i)%2 for i,j in zip(keep,keep[1:])), "alternating signs")
        fee += P(len(keep))
    hits = b.p.histogram(25,masks)
    changes = Counter()
    # A word with h other letters has |w|^2=2^(26-h) at the integer scale.
    # Each choice of their positions gives the same label multiplicities.
    for w,k in v.n.items():
        h = 27-v.dot(w,w).bit_length()
        reps,rem = divmod(k,comb(25,h))
        check(not rem and v.dot(w,w)==1<<(26-h),"label multiplicity")
        a,c = v.base.rule32(25,w)
        old = v.base.kind((a,c))
        for j,count in enumerate(hits[h],1):
            new = v.base.kind((4*a+9*j*w[0],4*c))
            if old!=new and count:
                changes[old,new] += count*reps
    for h,row in enumerate(hits):
        check(sum(row)<=comb(25,h),"positions")
        check(sum(j*a for j,a in enumerate(row,1))==
              sum(comb(25-e.bit_count(),h) for e in masks),"first moment")
    return fee,changes,hits


def verify():
    P = v.base.branch_cost
    q = Q("1.31506699")
    fee,c,hits = totals()
    check(len(set(MASKS))==44 and Counter(e.bit_count() for e in MASKS)=={7:1,8:43},
          "mask sizes")
    check(fee==681093305 and c=={(1,0):808037568,(0,1):4079104,
          (1,2):527121152,(2,1):230152000},"changes")
    print("Fee",fee,"changes",dict(c))
    for h in (11,12,13,15,16,17,18):
        print(h,hits[h][0],sum(hits[h][1:]))
    prices = (0,P(23),q*(P(23)-P(22)*(1-1/R)))
    saving = sum(k*(prices[i]-prices[j]) for (i,j),k in c.items())-fee*P(23)
    value = b.PRICE-saving
    print("Saving",saving,"budget",value)
    lo,hi = v.base.ln(value/2**75)
    a,z = v.base.ln(Q(2))
    check(saving==SAVING and value==PRICE,"exact price")
    rate = Q("0.394555428721")
    check(v.base.ln(R)[1]<rate*a and (192*Q("0.394555428720")-75)*z<lo
          and hi<(192*rate-75)*a,"logarithm")
    print("Exact T exponent below 0.394555428721")
    print("PASS")


if __name__=="__main__":
    verify()
