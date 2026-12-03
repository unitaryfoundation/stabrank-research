"""The 3/2 shell of L_4: two-term test, fidelity classes, extent per class.

argv: sample size per pair type (400 in the run reported). Run from the repository root.
"""
import sys
import numpy as np

sys.path.insert(0, "attacks/auto-S45660-bwx-exponent-floor")
sys.path.insert(0, "attacks/auto-S45660-second-shell")
from bw_short import shell, stabilizer_states, extent, in_lattice  # noqa: E402
from bw_shells import keys  # noqa: E402

rng = np.random.default_rng(7)
PHI = 1 + 1j


def matches(Sa, Sb, nu, per):
    Ga, Ka = Sa
    Gb, Kb = Sb
    out = []
    for i in rng.choice(len(Ga), size=min(nu, len(Ga)), replace=False):
        W = Gb[Kb == Ka[i]]
        if len(W):
            W = W[rng.choice(len(W), size=min(per, len(W)), replace=False)]
            out.append(np.hstack([np.tile(Ga[i], (len(W), 1)), W]))
    return np.vstack(out)


def main():
    nu = int(sys.argv[1])
    G3 = shell(3, 2.0)
    N3 = np.round((np.abs(G3) ** 2).sum(1) / 8, 6)
    K3 = keys(G3, 3)
    S = {v: (G3[N3 == v], K3[N3 == v]) for v in (1.0, 1.5, 2.0)}
    one = S[1.0][0]
    M4 = [np.hstack([np.zeros_like(one), PHI * one]), np.hstack([PHI * one, np.zeros_like(one)])]
    for u, k in zip(*S[1.0]):
        W = one[S[1.0][1] == k]
        M4.append(np.hstack([np.tile(u, (len(W), 1)), W]))
    M4 = np.vstack(M4)
    print("L_4 minimal vectors:", len(M4), flush=True)
    b0 = 4.0 * np.eye(16)[0] - np.ones(16)
    print("b0 = |0000>-|++++> in L_4:", bool(in_lattice(b0[None, :].astype(complex), 4)[0]),
          "norm", np.vdot(b0, b0).real / 16, flush=True)
    samp = [b0[None, :].astype(complex)]
    for a, b in ((1.5, 1.5), (1.0, 2.0), (2.0, 1.0)):
        samp.append(matches(S[a], S[b], nu, 5))
    s15 = S[1.5][0][rng.choice(len(S[1.5][0]), size=nu, replace=False)]
    samp += [np.hstack([np.zeros_like(s15), PHI * s15]), np.hstack([PHI * s15, np.zeros_like(s15)])]
    samp = np.vstack(samp)
    assert np.allclose((np.abs(samp) ** 2).sum(1) / 16, 1.5)
    print("samples:", len(samp), flush=True)
    classes = {}
    for g in samp:
        O = M4.conj() @ g / 16
        two = O.real.max() > 0.75 - 1e-9
        a2 = np.round(np.abs(O) ** 2, 6)
        vals, cnt = np.unique(a2, return_counts=True)
        fp = tuple(zip(vals.tolist(), cnt.tolist()))
        if fp not in classes:
            classes[fp] = [0, g, two, a2.max() / 1.5]
        classes[fp][0] += 1
        classes[fp][2] = classes[fp][2] and two
    print("fidelity classes:", len(classes), flush=True)
    A = stabilizer_states(4)
    for fp, (c, g, two, F) in sorted(classes.items(), key=lambda t: t[1][3]):
        xi = extent(g / 4, A)
        print(f"count {c:6d} two-term {two} F {F:.6f} xi {xi:.6f} "
              f"ratio {np.log(xi) / np.log(1.5):.4f}", flush=True)


if __name__ == "__main__":
    main()
