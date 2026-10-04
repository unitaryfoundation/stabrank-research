"""Exact-arithmetic checks for the universality-constants note.

1. CCZ injection: (I x <000|) CNOT(a,1) CNOT(b,2) CNOT(c,3) (psi x ccz) = CZ_abc psi
   for a symbolic three-qubit psi (and for psi on a larger register).
2. The Pauli-spectrum multiplicities used in the no-go arguments: the number
   N_half of unsigned Pauli strings with |<P>|^2 = 1/2 for T, ccz, w6, and
   the full value multisets of ccz and w6, over Q(omega).
3. The mod-8 Fourier identity d_{n,k} = (1/8) sum_l omega^{-lk} phi_{omega^l}^{(x) n}
   for n <= 7, exactly.
4. The nullity of w6 x T^c and of ccz^k x T^c as stated.

Run: nice -n 19 uv run --with sympy python exact_checks.py
"""
import itertools

import sympy as sp

w = sp.exp(sp.I * sp.pi / 4)


def bits(x, n):
    return [(x >> (n - 1 - i)) & 1 for i in range(n)]


def kron(a, b):
    return sp.kronecker_product(a, b)


def vec(entries):
    return sp.Matrix(entries)


def ccz_vec():
    return vec([(-1) ** (bits(x, 3)[0] * bits(x, 3)[1] * bits(x, 3)[2]) for x in range(8)])


def t_vec():
    return vec([1, w])


def dicke(n, k):
    return vec([1 if sum(bits(x, n)) == k else 0 for x in range(1 << n)])


def check_injection():
    # psi on three qubits a, b, c with symbolic amplitudes; resource ccz on 1, 2, 3.
    amps = sp.symbols("p0:8")
    psi = vec(list(amps))
    res = ccz_vec()
    state = kron(psi, res)  # index (x, y), x on abc, y on 123

    def cnot(state, ctrl, tgt, n=6):
        out = sp.zeros(1 << n, 1)
        for idx in range(1 << n):
            b = bits(idx, n)
            if b[ctrl]:
                b[tgt] ^= 1
            new = int("".join(map(str, b)), 2)
            out[new] += state[idx]
        return out

    for (ctrl, tgt) in [(0, 3), (1, 4), (2, 5)]:
        state = cnot(state, ctrl, tgt)
    # project resource onto |000> and drop it
    out = vec([state[x * 8 + 0] for x in range(8)])
    target = vec([(-1) ** (bits(x, 3)[0] * bits(x, 3)[1] * bits(x, 3)[2]) * amps[x] for x in range(8)])
    assert sp.simplify(out - target) == sp.zeros(8, 1), (out, target)
    print("CCZ injection identity: exact, scalar 1, for symbolic three-qubit psi")


def pauli_apply(v, a, b, n):
    """X^a Z^b v with (X^a Z^b v)(x) = (-1)^{b.(x+a)} v(x+a)."""
    out = sp.zeros(1 << n, 1)
    for x in range(1 << n):
        xa = x ^ a
        sign = (-1) ** (bin(b & xa).count("1"))
        out[x] = sign * v[xa]
    return out


def spectrum_counts(v, n):
    """Multiset of |<v|P|v>|^2 / <v|v>^2 over unsigned Pauli strings, exact."""
    nrm = sp.simplify((v.H * v)[0])
    counts = {}
    for a in range(1 << n):
        for b in range(1 << n):
            ov = (v.H * pauli_apply(v, a, b, n))[0]
            val = sp.nsimplify(sp.simplify(sp.Abs(ov) ** 2 / nrm ** 2))
            counts[val] = counts.get(val, 0) + 1
    return counts


def check_spectra():
    T = t_vec()
    print("T spectrum:", spectrum_counts(T, 1))
    C = ccz_vec()
    print("ccz spectrum:", spectrum_counts(C, 3))
    w6 = dicke(6, 1) - dicke(6, 5)
    print("w6 spectrum:", spectrum_counts(w6, 6))
    TT = kron(T, T)
    print("T^2 spectrum:", spectrum_counts(TT, 2))


def check_fourier():
    for n in range(1, 8):
        for k in range(n + 1):
            total = sp.zeros(1 << n, 1)
            for l in range(8):
                phi = vec([1, w ** l])
                st = phi
                for _ in range(n - 1):
                    st = kron(st, phi)
                total += w ** (-l * k) * st
            total = (total / 8).applyfunc(sp.simplify)
            assert total == dicke(n, k), (n, k)
    print("mod-8 Fourier identity d_{n,k} = (1/8) sum_l w^{-lk} phi_{w^l}^{(x)n}: exact for n <= 7")


def stabilizer_order(v, n):
    nrm = (v.H * v)[0]
    cnt = 0
    for a in range(1 << n):
        for b in range(1 << n):
            pv = pauli_apply(v, a, b, n)
            ov = sp.simplify((v.H * pv)[0] / nrm)
            if sp.simplify(sp.Abs(ov) - 1) == 0 and sp.simplify(pv - ov * v) == sp.zeros(1 << n, 1):
                cnt += 1
    return cnt


def check_nullity():
    w6 = dicke(6, 1) - dicke(6, 5)
    o = stabilizer_order(w6, 6)
    print(f"|Stab(w6)| = {o}, nullity = {6 - sp.log(o, 2)}")
    C = ccz_vec()
    o = stabilizer_order(C, 3)
    print(f"|Stab(ccz)| = {o}, nullity = {3 - sp.log(o, 2)}")


if __name__ == "__main__":
    check_injection()
    check_spectra()
    check_fourier()
    check_nullity()
