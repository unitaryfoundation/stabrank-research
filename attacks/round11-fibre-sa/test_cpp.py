"""C++ port vs Python prototype: correctness and speed."""
import numpy as np, time
from fibre_sa import *
from validate import decompose
from stabrank.stabrank_core import fibre_anneal as cpp_anneal, fibre_table as cpp_table

def cpp_run(B, ts, d, k, m, U, beta, psi, **kw):
    resid, idx, fe, killed, its = cpp_anneal(B, list(ts), np.asarray(d, complex), k, m, **kw)
    terms = [unslice(t, f, U, beta) for t, f in zip(ts, fe)] + [unslice(np.zeros_like(u), u, U, beta) for u in killed]
    terms = [t / np.linalg.norm(t) for t in terms]
    ok = resid < 1e-8 and verify(psi, terms)[0]
    return ok, resid, its, sum(1 for i in idx if i > 0)

rng = np.random.default_rng(0)
for m in (2, 4):
    tl = Tools(m); t = tl.random_state(rng) * np.exp(0.3j)
    Fc = np.array(cpp_table(t, m)); Fp = tl.fibre(t)
    key = lambda F: sorted(tuple(np.round(v, 6)) for v in F)
    print(f"m={m}: fibre tables agree as sets:", key(Fc) == key(Fp))

for n, name, eps, p, k, pf, iters in [(3, 'IIX', 1, 2, 1, 0.15, 3000), (4, 'XIII', 1, 3, 1, 0.15, 3000), (5, 'XIIII', -1, 4, 2, 0.15, 4000),
                                      (5, 'XIIII', -1, 4, 1, 0.15, 4000), (6, 'ZZZZZZ', 1, 3, 3, 0.0, 5000), (7, 'ZZZZZZZ', 1, 6, 6, 0.0, 6000)]:
    psi = t_state(n); A, B, U, beta = slices(psi, name, eps); dec = None; s = 0
    while dec is None: dec = decompose(A, n - 1, p, 100 + s); s += 1
    ts, d = dec; ns = 8
    t0 = time.time(); out = [cpp_run(B, ts, d, k, n - 1, U, beta, psi, iterations=iters, fibre_move_prob=pf, seed=s) for s in range(ns)]; tc = (time.time() - t0) / ns
    its_c = np.mean([o[2] for o in out])
    tl = Tools(n - 1); F = [tl.fibre(t) for t in ts]
    t0 = time.time(); hp = 0; its_p = []
    for s in range(3):
        res = fibre_anneal(B, ts, d, k, tl, np.random.default_rng(s), iters=iters, p_fibre=pf, fibres=F); hp += res['cost'] < 1e-16; its_p.append(res['its'])
    tp = (time.time() - t0) / 3
    print(f"T^{n} {'+' if eps == 1 else '-'}{name} p={p} k={k} pf={pf}: C++ hits {sum(o[0] for o in out)}/{ns}, {1e3 * tc / its_c:.3f} ms/move; "
          f"Python hits {hp}/3, {1e3 * tp / np.mean(its_p):.3f} ms/move; speed-up {(tp / np.mean(its_p)) / (tc / its_c):.0f}x", flush=True)
