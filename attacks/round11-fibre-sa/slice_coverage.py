"""Which slices (Q, eps) see a given decomposition?  For each signed Pauli in the stabilizer group of some
term: class label, number k of terms killed by the same projector, and whether the projections of the
survivors are independent (the fibre annealer's search space requires p = r - k independent survivors)."""
import sys, numpy as np, collections
from fibre_sa import *

def signed_group(s, tl):
    ev = tl.all_paulis(s) @ s.conj() / np.vdot(s, s).real      # <s|P|s>, index z*D+x
    return {i: int(np.sign(ev[i].real)) for i in np.nonzero(np.abs(np.abs(ev) - 1) < 1e-6)[0] if i}

def label(i, n, sigma):
    D = 2 ** n; z, x = divmod(i, D)
    a = bin(x).count('1'); b = bin(z & ~x).count('1')
    eps = -sigma                                  # projector sign that kills the term
    return f"{'+' if eps == 1 or b else '-'}{'X' * a}{'Z' * b}{'I' * (n - a - b)}" if not b else f"+{'X' * a}{'Z' * b}{'I' * (n - a - b)}"

def coverage(terms, n):
    tl = Tools(n); r = len(terms)
    groups = [signed_group(t, tl) for t in terms]
    rows = collections.defaultdict(set)
    for j, g in enumerate(groups):
        for i, sg in g.items():
            killed = [jj for jj, gg in enumerate(groups) if gg.get(i) == sg]
            # projections of the survivors onto the -sg eigenspace
            P = tl.all_paulis
            surv = []
            for jj in range(r):
                if jj in killed: continue
                t = terms[jj]; z, x = divmod(i, 2 ** n)
                surv.append(t - sg * tl.pauli(t, x, z))
            rk = np.linalg.matrix_rank(np.array(surv), 1e-7) if surv else 0
            rows[label(i, n, sg)].add((len(killed), len(surv), rk))
    return rows

if __name__ == '__main__':
    sols = np.load(sys.argv[1]); n = int(np.log2(sols.shape[-1]))
    tot = collections.defaultdict(set)
    for terms in sols:
        for k, v in coverage(list(terms), n).items(): tot[k] |= v
    print(f"{len(sols)} decompositions of T^{n}, rank {sols.shape[1]}; classes that kill a term: (killed, survivors, rank of projected survivors)")
    for k in sorted(tot, key=lambda s: (len(s.replace('I', '')), s)): print(f"  {k:>9}: {sorted(tot[k])}")
