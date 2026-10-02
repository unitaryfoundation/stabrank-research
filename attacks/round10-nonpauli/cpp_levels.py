"""Build stabrank ProjectionLevels for n=2,3,4 from rank4lib data."""
import itertools, numpy as np
from rank4lib import S2, S3, S4, clifford_to_Zlast
from stabrank.stabrank_core import ProjectionLevels
def level(n, S):
    Us=[]; betas=[]
    for nm in [''.join(t) for t in itertools.product('IXYZ',repeat=n)][1:]:
        U,sigma=clifford_to_Zlast(nm)
        for eps in (1,-1): Us.append(U); betas.append(0 if eps*sigma==1 else 1)
    return (n, np.ascontiguousarray(S), np.ascontiguousarray(np.array(Us)), betas)
def build():
    return ProjectionLevels([None, None, level(2,S2), level(3,S3), level(4,S4)])
