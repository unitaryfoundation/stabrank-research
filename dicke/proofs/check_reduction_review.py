"""Checks for proofs/reduction_review.md (the tightened Dicke-to-magic transfer).

Three finite checks, none of which is the proof (the proofs are in the review):

1. The carry-save (3:2 compressor) weight circuit computes the binary Hamming
   weight of x with n - h(n) Toffoli gates, h(n) the number of ones in the
   binary expansion of n, and no uncompute; checked on every input for n <= 12.
2. The four-T-state postselected Toffoli (temporary-AND gadget consuming one
   T state as its ancilla and three more through the injection gadget, then an
   X-basis postselection of the ancilla) equals the Toffoli gate on a random
   three-qubit input, up to a nonzero scalar, with all ancillas left in
   stabilizer states.
3. The whole postselected construction at the Toffoli level (Hadamards, CNOT
   copy, compressor tree, Z-postselection of the weight register onto k,
   X-postselection of every garbage wire) outputs a nonzero multiple of
   D(n,k) tensor a product stabilizer state, for every k, n <= 7; no
   uncompute step is used.

Run with a Python that has numpy, for instance the stabrank .venv.
"""

import itertools
import math

import numpy as np


# ---------------------------------------------------------------- part 1 ----

class Circuit:
    def __init__(self, n_inputs):
        self.wires = n_inputs
        self.gates = []

    def fresh(self):
        self.wires += 1
        return self.wires - 1

    def cx(self, c, t):
        self.gates.append(("cx", c, t))

    def ccx(self, c1, c2, t):
        self.gates.append(("ccx", c1, c2, t))

    def run(self, bits):
        s = list(bits) + [0] * (self.wires - len(bits))
        for g in self.gates:
            if g[0] == "cx":
                s[g[2]] ^= s[g[1]]
            else:
                s[g[3]] ^= s[g[1]] & s[g[2]]
        return s


def compressor_tree(n):
    """Return (circuit, weight_wires, data_wires, garbage_wires, n_toffoli).

    Data wires 0..n-1 hold x and are never touched: they are first copied by
    CNOTs into n fresh wires, and the adders consume the copies.  A full adder
    on wires (a, b, c) with a fresh wire d = 0 acts as
        (a, b, c, d) -> (a xor c, b xor c, a xor b xor c, MAJ(a, b, c))
    with one Toffoli; a half adder on (a, b) with fresh d acts as
        (a, b, d) -> (a, a xor b, ab)
    with one Toffoli.  Bags B_j hold the wires currently carrying weight 2^j.
    """
    circ = Circuit(n)
    copies = [circ.fresh() for _ in range(n)]
    for i in range(n):
        circ.cx(i, copies[i])
    bags = {0: list(copies)}
    weight = []
    garbage = []
    j = 0
    n_toff = 0
    while j in bags and bags[j]:
        bag = bags[j]
        while len(bag) >= 3:
            a, b, c = bag.pop(), bag.pop(), bag.pop()
            d = circ.fresh()
            circ.cx(c, a)          # a <- a xor c   (= p)
            circ.cx(c, b)          # b <- b xor c   (= q)
            circ.ccx(a, b, d)      # d <- p q
            circ.cx(c, d)          # d <- c xor p q = MAJ(a, b, c)
            circ.cx(a, c)          # c <- c xor p = a
            circ.cx(b, c)          # c <- a xor q = a xor b xor c
            n_toff += 1
            garbage += [a, b]
            bag.append(c)
            bags.setdefault(j + 1, []).append(d)
        if len(bag) == 2:
            a, b = bag.pop(), bag.pop()
            d = circ.fresh()
            circ.ccx(a, b, d)      # d <- ab
            circ.cx(a, b)          # b <- a xor b
            n_toff += 1
            garbage.append(a)
            bag.append(b)
            bags.setdefault(j + 1, []).append(d)
        assert len(bag) == 1
        weight.append(bag[0])
        j += 1
    return circ, weight, list(range(n)), garbage, n_toff


def check_part1():
    for n in range(1, 13):
        circ, weight, data, garbage, n_toff = compressor_tree(n)
        assert n_toff == n - bin(n).count("1"), (n, n_toff)
        assert len(weight) == n.bit_length()
        assert set(weight) | set(garbage) | set(data) == set(range(circ.wires))
        assert len(set(weight) | set(garbage) | set(data)) == circ.wires
        for x in itertools.product((0, 1), repeat=n):
            out = circ.run(x)
            w = sum(out[wire] << b for b, wire in enumerate(weight))
            assert w == sum(x), (n, x, w)
            assert out[:n] == list(x)
        print(f"part 1: n={n:2d}  Toffolis={n_toff:2d}  (= n - h(n))  "
              f"weight bits={len(weight)}  garbage wires={len(garbage)}")


# ---------------------------------------------------------------- part 2 ----

W8 = np.exp(1j * np.pi / 4)
T_STATE = np.array([1, W8])                 # unnormalized |0> + w |1>
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
S = np.diag([1, 1j])
SDG = np.diag([1, -1j])


def apply_1q(psi, gate, q, nq):
    psi = psi.reshape([2] * nq)
    psi = np.moveaxis(np.tensordot(gate, psi, axes=([1], [q])), 0, q)
    return psi.reshape(-1)


def apply_cx(psi, c, t, nq):
    psi = psi.reshape([2] * nq).copy()
    idx1 = [slice(None)] * nq
    idx1[c] = 1
    sub = psi[tuple(idx1)]
    sub = np.flip(sub, axis=t if t < c else t - 1)
    psi[tuple(idx1)] = sub
    return psi.reshape(-1)


def project_z0(psi, q, nq):
    """(I + Z)/2 on qubit q: keep the |0> component."""
    psi = psi.reshape([2] * nq).copy()
    idx = [slice(None)] * nq
    idx[q] = 1
    psi[tuple(idx)] = 0
    return psi.reshape(-1)


def project_xplus(psi, q, nq):
    """(I + X)/2 on qubit q."""
    psi = psi.reshape([2] * nq)
    avg = 0.5 * (psi.take(0, axis=q) + psi.take(1, axis=q))
    out = np.stack([avg, avg], axis=q)
    return out.reshape(-1)


def t_via_gadget(psi, q, anc, nq):
    """T on qubit q by CNOT(q -> anc) and Z-postselection of anc, anc in |T>."""
    psi = apply_cx(psi, q, anc, nq)
    return project_z0(psi, anc, nq)


def postselected_toffoli(psi_abc):
    """Four-T-state Toffoli.  Qubits: 0=a, 1=b, 2=c, 3=g, 4,5,6 = gadget ancillas."""
    nq = 7
    psi = psi_abc
    for _ in range(4):
        psi = np.kron(psi, T_STATE)      # g, m1, m2, m3 all start in |T>
    a, b, c, g, m1, m2, m3 = range(7)
    psi = apply_cx(psi, a, g, nq)
    psi = apply_cx(psi, b, g, nq)
    psi = apply_cx(psi, g, a, nq)
    psi = apply_cx(psi, g, b, nq)
    # T^dagger on a and on b, T on g, each through the injection gadget.
    psi = t_via_gadget(psi, a, m1, nq)
    psi = apply_1q(psi, SDG, a, nq)      # T^dagger = S^dagger T
    psi = t_via_gadget(psi, b, m2, nq)
    psi = apply_1q(psi, SDG, b, nq)
    psi = t_via_gadget(psi, g, m3, nq)
    psi = apply_cx(psi, g, a, nq)
    psi = apply_cx(psi, g, b, nq)
    psi = apply_1q(psi, H, g, nq)
    psi = apply_1q(psi, S, g, nq)
    psi = apply_cx(psi, g, c, nq)        # the Toffoli's action
    psi = project_xplus(psi, g, nq)      # erase the AND ancilla
    return psi


def check_part2():
    rng = np.random.default_rng(7)
    for trial in range(5):
        psi = rng.normal(size=8) + 1j * rng.normal(size=8)
        out = postselected_toffoli(psi)
        # Expected: Toffoli psi (x) |+>_g (x) |000>_m, up to a scalar.
        toff = psi.reshape(2, 2, 2).copy()
        toff[1, 1, :] = toff[1, 1, ::-1]
        plus = np.array([1, 1])
        zero = np.array([1, 0])
        expected = toff.reshape(-1)
        for v in (plus, zero, zero, zero):
            expected = np.kron(expected, v)
        # scalar factor
        k = np.vdot(expected, out) / np.vdot(expected, expected)
        assert abs(k) > 1e-9
        assert np.linalg.norm(out - k * expected) < 1e-9 * np.linalg.norm(out)
        if trial == 0:
            print(f"part 2: postselected Toffoli = Toffoli up to the scalar "
                  f"{k:.6f} (|scalar| = {abs(k):.6f}, nonzero)")
    print("part 2: four-T-state postselected Toffoli verified on 5 random inputs")


# ---------------------------------------------------------------- part 3 ----

def dicke(n, k):
    v = np.zeros(2 ** n)
    for idx in range(2 ** n):
        if bin(idx).count("1") == k:
            v[idx] = 1
    return v


def check_part3(nmax=7):
    for n in range(1, nmax + 1):
        circ, weight, data, garbage, n_toff = compressor_tree(n)
        nq = circ.wires
        # basis-state permutation implemented by the classical circuit
        perm = np.empty(2 ** nq, dtype=np.int64)
        for idx in range(2 ** nq):
            bits = [(idx >> (nq - 1 - q)) & 1 for q in range(nq)]
            out = circ.run(bits)
            perm[idx] = sum(bit << (nq - 1 - q) for q, bit in enumerate(out))
        assert len(set(perm.tolist())) == 2 ** nq
        # |+>^n on data, |0> elsewhere
        psi = np.zeros(2 ** nq)
        for idx in range(2 ** nq):
            bits = [(idx >> (nq - 1 - q)) & 1 for q in range(nq)]
            if all(b == 0 for b in bits[n:]):
                psi[idx] = 1
        out = np.zeros(2 ** nq)
        out[perm] = psi
        for k in range(n + 1):
            phi = out.astype(complex)
            for b, wire in enumerate(weight):
                phi = phi.reshape([2] * nq)
                idx = [slice(None)] * nq
                idx[wire] = 1 - ((k >> b) & 1)
                phi[tuple(idx)] = 0
                phi = phi.reshape(-1)
            for wire in garbage:
                phi = project_xplus(phi, wire, nq)
            # expected: D(n,k) on data (x) |+> on garbage (x) |k> on weight
            exp = np.zeros([2] * nq)
            target = dicke(n, k).reshape([2] * n)
            it = np.nditer(target, flags=["multi_index"])
            for val in it:
                if val == 0:
                    continue
                idx = [slice(None)] * nq
                for q, bit in enumerate(it.multi_index):
                    idx[q] = bit
                for b, wire in enumerate(weight):
                    idx[wire] = (k >> b) & 1
                exp[tuple(idx)] = 1
            exp = exp.reshape(-1)
            kk = np.vdot(exp, phi) / np.vdot(exp, exp)
            assert abs(kk) > 0
            assert np.linalg.norm(phi - kk * exp) < 1e-9 * np.linalg.norm(phi), (n, k)
        print(f"part 3: n={n}  qubits simulated={nq}  Toffolis={n_toff}  "
              f"all k in 0..{n} give D(n,k) (x) |+..+> (x) |k>")


if __name__ == "__main__":
    check_part1()
    check_part2()
    check_part3()
    print("T-state accounting: 4 (n - h(n)) <= 4 n - 4 T states, no uncompute.")
