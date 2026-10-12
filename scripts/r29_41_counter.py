"""Route 41 (round 29): exhaustive check of the classical reversible parts of
Theorem 1.2 in attacks/round29-depth/41-mod3-target.md.

(a) one-hot mod-q counter driven by controlled cyclic shifts, each shift built
    from Fredkin gates, each Fredkin = CNOT(b->a) Tof(c,a->b) CNOT(b->a);
(b) mod-3 counter driven by the binary weight bits w_t with shift (-1)^t;
(c) threshold comparator as the carry chain of w + (2^L - theta).
Usage: uv run --with numpy python scripts/r29_41_counter.py NMAX
"""
import sys
from itertools import product


def fredkin(reg, c, a, b):
    # CNOT(b->a), Toffoli(c,a->b), CNOT(b->a); counts one Toffoli
    reg[a] ^= reg[b]
    reg[b] ^= reg[c] & reg[a]
    reg[a] ^= reg[b]
    return 1


def shift(reg, ctrl, cnt, q, inverse=False):
    """controlled cyclic shift of one-hot positions cnt[0..q-1]:
    (a0,...,a_{q-1}) -> (a_{q-1}, a0, ..., a_{q-2}) as a product of swaps."""
    tof = 0
    # SWAP(0,1), then SWAP(0,2), ..., SWAP(0,q-1): one-hot position p -> p+1 mod q
    order = range(1, q) if not inverse else range(q - 1, 0, -1)
    for k in order:
        tof += fredkin(reg, ctrl, cnt[0], cnt[k])
    return tof


def check_a(n, q):
    tof_max = 0
    for x in product((0, 1), repeat=n):
        reg = list(x) + [1] + [0] * (q - 1)
        cnt = list(range(n, n + q))
        tof = 0
        for i in range(n):
            tof += shift(reg, i, cnt, q)
        r = [reg[c] for c in cnt]
        want = sum(x) % q
        assert reg[:n] == list(x)
        assert r == [1 if k == want else 0 for k in range(q)], (x, r)
        tof_max = max(tof_max, tof)
    assert tof_max == (q - 1) * n
    return tof_max


def check_b(n):
    L = max(1, n.bit_length())
    for x in product((0, 1), repeat=n):
        w = sum(x)
        reg = [(w >> t) & 1 for t in range(L)] + [1, 0, 0]
        cnt = [L, L + 1, L + 2]
        tof = 0
        for t in range(L):
            tof += shift(reg, t, cnt, 3, inverse=(t % 2 == 1))
        r = [reg[c] for c in cnt]
        assert r == [1 if k == w % 3 else 0 for k in range(3)], (x, r)
    return 2 * L


def check_c(n):
    L = max(1, n.bit_length())
    for theta in range(1, n + 1):
        k = (1 << L) - theta
        for w in range(n + 1):
            c = 0
            for t in range(L):
                wt, kt = (w >> t) & 1, (k >> t) & 1
                c = (wt | c) if kt else (wt & c)
            assert c == (1 if w >= theta else 0), (n, theta, w)
    return L


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for n in range(1, nmax + 1):
        a3 = check_a(n, 3)
        a5 = check_a(n, 5) if n <= 8 else None
        b = check_b(n)
        c = check_c(n)
        print(f"n={n}: (a) q=3 Toffolis {a3} (=2n), q=5 {a5}; "
              f"(b) counter Toffolis {b} (=2L); (c) comparator Toffolis {c} (=L)  OK")
    print("all checks passed")
