"""r29_49_readfam.py -- referee route 49: read route 22's family pickle (data only) and print
summary counts plus the masks of a few classes with a depth-4 span and with e_min = 2.
Usage: python3 r29_49_readfam.py logs/r29_22_fam_family.pkl K"""
import sys
import pickle
from collections import Counter

res = pickle.load(open(sys.argv[1], 'rb'))
K = int(sys.argv[2])
four = [r for r in res if r[2] > 0]
print('records', len(res), 'chi=4 classes', len(four))
print('e_min(t):', sorted(Counter(min(s[2] for s in r[3]) for r in four).items()))
print('max_V depth:', sorted(Counter(max(s[2] for s in r[3]) for r in four).items()))
deep4 = [r for r in four if max(s[2] for s in r[3]) == 4]
emin2 = [r for r in four if min(s[2] for s in r[3]) == 2]
both = [r for r in deep4 if min(s[2] for s in r[3]) == 2]
for name, L in (('depth4', deep4), ('emin2', emin2), ('both', both)):
    print(name, len(L), 'first masks with (ndec, nspans):',
          [(r[1], r[2], len(r[3])) for r in L[:K]])
want = [int(x) for x in sys.argv[3:]]
print('route 22 records (b, decompositions, spans, e_min(t), max_V e_min(V,t), max a_max):')
for r in res:
    if r[1] in want:
        print(' ', (r[1], r[2], len(r[3]), min(s[2] for s in r[3]), max(s[2] for s in r[3]),
                    max(s[1] for s in r[3])))
