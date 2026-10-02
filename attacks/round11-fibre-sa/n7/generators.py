"""Stabilizer generators (signed Pauli strings, qubit 1 = most significant bit) of each term of a decomposition,
re-verified by rebuilding the states from the generators; prints LaTeX rows.  usage: generators.py hits.npy index"""
import sys, numpy as np, sympy as sp
sys.path.insert(0, 'n7')
from fibre_sa import Tools, t_state, pauli_matrix
from verify_exact import phases, exact_solve
H = np.load(sys.argv[1]); terms = H[int(sys.argv[2])]; r, D = terms.shape; n = int(np.log2(D)); tl = Tools(n)
def name(x, z): return ''.join('IXZY'[((x >> (n-1-q)) & 1) + 2 * ((z >> (n-1-q)) & 1)] for q in range(n))
rows = []; rebuilt = []
for v in terms:
    ev = (tl.all_paulis(v) @ v.conj()) / np.vdot(v, v).real
    cand = [(bin(i % D | i // D).count('1'), i) for i in range(1, D * D) if abs(abs(ev[i]) - 1) < 1e-7]
    assert len(cand) == D - 1
    gens = []; basis = []
    for w, i in sorted(cand):
        vec = i
        for b in basis: vec = min(vec, vec ^ b)
        if vec:
            basis.append(vec); basis.sort(reverse=True); gens.append((name(i % D, i // D), int(np.sign(ev[i].real))))
        if len(gens) == n: break
    assert len(gens) == n
    # rebuild from the generators
    rng = np.random.default_rng(0); u = rng.normal(size=D) + 1j * rng.normal(size=D)
    for g, s in gens: u = u + s * (pauli_matrix(g) @ u)
    assert abs(abs(np.vdot(u, v)) / np.linalg.norm(u) / np.linalg.norm(v) - 1) < 1e-9
    k = np.argmax(np.abs(u) > 1e-9 * np.linalg.norm(u)); rebuilt.append(u / u[k]); rows.append(gens)
ph = [phases(t) for t in rebuilt]; sol, M, rhs = exact_solve(ph, n); s = list(sol)[0]; assert M * sp.Matrix(list(s)) == rhs
w = sp.exp(sp.I * sp.pi / 4)
for j, gens in enumerate(rows):
    c = sp.nsimplify(sp.expand(sum(s[4*j+b] * w**b for b in range(4))))
    print(f"{j+1} & $" + r",\ ".join(('+' if sg == 1 else '-') + r"\mathtt{" + g + "}" for g, sg in gens) + f"$ & ${sp.latex(c)}$ \\\\")
print("% exact identity verified with the states rebuilt from these generators")
