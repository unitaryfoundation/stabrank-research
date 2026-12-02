"""Annealing search for product stabilizer spans that beat SA_T (S41673).

usage: product_search.py m1:R1,m2:R2,... steps restarts seed

Each state is a word in {0..5}^m; letter a has c_a (overlap-1 frame, omega-frame target
v = (cos pi/8, sin pi/8)):  0:|+> +sqrt(k), 1:|0> -sqrt(k), 2:|+i> i, 3:|-i> -i,
4:|1> 1/sqrt(k), 5:|-> -1/sqrt(k), k = 3 - 2 sqrt 2.
K(A,B) = prod_j (1 + conj(c_Aj) c_Bj); cap_W = b* G^{-1} b with G = D^-1/2 K D^-1/2,
b_A = K_AA^-1/2. SA_T says cap_W <= R F^m. Prints the best ratio cap/(R F^m) found.
"""
import sys
import numpy as np

kap = 3 - 2 * np.sqrt(2)
C = np.array([np.sqrt(kap), -np.sqrt(kap), 1j, -1j, 1 / np.sqrt(kap), -1 / np.sqrt(kap)])
F = np.cos(np.pi / 8) ** 2
LOC = 1 + np.conj(C)[:, None] * C[None, :]          # 6x6 local kernel
with np.errstate(divide="ignore"):
    LOGABS = np.log(np.abs(LOC))                     # -inf for orthogonal pairs
PH = np.angle(LOC)


def capture(words):
    # log-domain Gram to avoid overflow
    la = LOGABS[words[:, None, :], words[None, :, :]].sum(-1)
    ph = PH[words[:, None, :], words[None, :, :]].sum(-1)
    d = np.diag(la).copy()
    lg = la - 0.5 * (d[:, None] + d[None, :])
    G = np.exp(lg) * np.exp(1j * ph)
    b = np.exp(-0.5 * d)
    w = np.linalg.eigvalsh(G)
    if w[0] < 1e-9:
        return -1.0
    return float(np.real(np.conj(b) @ np.linalg.solve(G, b)))


def main():
    # m and R may be comma lists "m1:R1,m2:R2,..." given as the first argument
    pairs = [tuple(map(int, p.split(":"))) for p in sys.argv[1].split(",")]
    steps, restarts, seed = map(int, sys.argv[2:5])
    T0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.05     # start temperature
    top = len(sys.argv) > 6 and sys.argv[6] == "top"          # start from top letters
    for m, R in pairs:
        run(m, R, steps, restarts, seed, T0, top)


def run(m, R, steps, restarts, seed, T0=0.05, top=False):
    rng = np.random.default_rng(seed)
    norm = R * F ** m
    best, bestw = -1, None
    for _ in range(restarts):
        w = rng.integers(0, 2 if top else 6, size=(R, m))
        cur = capture(w)
        if cur < 0:
            cur = 0.0
        for t in range(steps):
            temp = T0 * (1 - t / steps) + 1e-4
            w2 = w.copy()
            i = rng.integers(R)
            for _k in range(rng.integers(1, 3)):
                w2[i, rng.integers(m)] = rng.integers(6)
            val = capture(w2)
            if val < 0:
                continue
            if val >= cur or rng.random() < np.exp((val - cur) / norm / temp):
                w, cur = w2, val
                if cur > best:
                    best, bestw = cur, w.copy()
    print(f"m={m} R={R} best ratio={best / norm:.5f} cap={best:.5f} RF^m={norm:.5f}")
    for row in bestw[np.lexsort(bestw.T[::-1])]:
        print("".join("+0ab1-"[a] for a in row))


if __name__ == "__main__":
    main()
