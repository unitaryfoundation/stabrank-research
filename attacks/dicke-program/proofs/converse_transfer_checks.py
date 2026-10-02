"""Exact checks for converse_transfer.tex.

Every identity is checked in exact arithmetic over Q(omega), omega =
exp(i pi / 4), represented as 4-tuples of Fractions in the basis
1, omega, omega^2, omega^3 with omega^4 = -1.  States are dictionaries
from bit tuples to coefficients.  All gates are used up to a nonzero
scalar (H is taken as the unnormalized matrix [[1, 1], [1, -1]] and a
Pauli projector as I + eps P), which is all the stabilizer-rank
statements need.  Runs in well under a second with the standard library.
"""

from fractions import Fraction
from itertools import product

# ---------------------------------------------------------------------------
# arithmetic in Q(omega)


class Cyc:
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = tuple(Fraction(x) for x in c)

    @staticmethod
    def const(x):
        return Cyc((x, 0, 0, 0))

    def __add__(self, o):
        return Cyc(tuple(a + b for a, b in zip(self.c, o.c)))

    def __sub__(self, o):
        return Cyc(tuple(a - b for a, b in zip(self.c, o.c)))

    def __neg__(self):
        return Cyc(tuple(-a for a in self.c))

    def __mul__(self, o):
        if not isinstance(o, Cyc):
            o = Cyc.const(o)
        r = [Fraction(0)] * 8
        for i, a in enumerate(self.c):
            if a == 0:
                continue
            for j, b in enumerate(o.c):
                r[i + j] += a * b
        return Cyc((r[0] - r[4], r[1] - r[5], r[2] - r[6], r[3] - r[7]))

    __rmul__ = __mul__

    def is_zero(self):
        return all(a == 0 for a in self.c)

    def __eq__(self, o):
        return (self - o).is_zero()

    def __pow__(self, n):
        r = ONE
        for _ in range(n):
            r = r * self
        return r

    def __repr__(self):
        return "Cyc" + repr(tuple(str(a) for a in self.c))


ZERO = Cyc((0, 0, 0, 0))
ONE = Cyc((1, 0, 0, 0))
OMEGA = Cyc((0, 1, 0, 0))
IMAG = OMEGA * OMEGA
OMEGA_INV = -(OMEGA ** 3)

# ---------------------------------------------------------------------------
# states and gates


def clean(st):
    return {x: v for x, v in st.items() if not v.is_zero()}


def add(s, t):
    r = dict(s)
    for x, v in t.items():
        r[x] = r.get(x, ZERO) + v
    return clean(r)


def scale(s, c):
    return clean({x: v * c for x, v in s.items()})


def tensor(s, t):
    return clean({x + y: v * w for x, v in s.items() for y, w in t.items()})


def tensor_power(s, k):
    r = {(): ONE}
    for _ in range(k):
        r = tensor(r, s)
    return r


def qubit(a, b):
    return clean({(0,): a, (1,): b})


def flip(x, i):
    y = list(x)
    y[i] ^= 1
    return tuple(y)


def cnot(s, c, t):
    return clean({(flip(x, t) if x[c] else x): v for x, v in s.items()})


def diag(s, i, f):
    """Multiply the amplitude of x by f(x_i)."""
    return clean({x: v * f(x[i]) for x, v in s.items()})


def gate_t(s, i):
    return diag(s, i, lambda b: OMEGA if b else ONE)


def gate_tdag(s, i):
    return diag(s, i, lambda b: OMEGA_INV if b else ONE)


def gate_s(s, i):
    return diag(s, i, lambda b: IMAG if b else ONE)


def gate_sdag(s, i):
    return diag(s, i, lambda b: -IMAG if b else ONE)


def gate_z(s, i):
    return diag(s, i, lambda b: -ONE if b else ONE)


def gate_x(s, i):
    return clean({flip(x, i): v for x, v in s.items()})


def gate_h(s, i):
    """Unnormalized Hadamard, [[1, 1], [1, -1]]."""
    r = {}
    for x, v in s.items():
        x0, x1 = (x[:i] + (0,) + x[i + 1:]), (x[:i] + (1,) + x[i + 1:])
        r[x0] = r.get(x0, ZERO) + v
        r[x1] = r.get(x1, ZERO) + (-v if x[i] else v)
    return clean(r)


def pauli_string(s, letters):
    """Apply the Pauli product prod_i letters[i] on qubit i, letters in
    {'I','X','Y','Z'}, with Y = iXZ."""
    r = s
    for i, p in enumerate(letters):
        if p == "X":
            r = gate_x(r, i)
        elif p == "Z":
            r = gate_z(r, i)
        elif p == "Y":
            r = scale(gate_x(gate_z(r, i), i), IMAG)
    return r


def project(s, letters, eps):
    """Apply I + eps P for the Pauli product P (unnormalized projector)."""
    return add(s, scale(pauli_string(s, letters), Cyc.const(eps)))


def restrict(s, i, beta):
    """Freeze qubit i to the value beta and delete it."""
    return clean({x[:i] + x[i + 1:]: v for x, v in s.items() if x[i] == beta})


def restrict_plus(s, i):
    """Apply <+| (unnormalized, <0| + <1|) on qubit i and delete it."""
    r = {}
    for x, v in s.items():
        y = x[:i] + x[i + 1:]
        r[y] = r.get(y, ZERO) + v
    return clean(r)


def proportional(s, t):
    """True if s = c t for a nonzero scalar c in Q(omega)."""
    s, t = clean(s), clean(t)
    if set(s) != set(t) or not s:
        return False
    x0 = next(iter(s))
    # c = s[x0] / t[x0]; avoid division by checking s[x] t[x0] = t[x] s[x0].
    return all(s[x] * t[x0] == t[x] * s[x0] for x in s)


def dicke(n, k):
    return {x: ONE for x in product((0, 1), repeat=n) if sum(x) == k}


# ---------------------------------------------------------------------------
# reference states

T_STATE = qubit(ONE, OMEGA)
TDAG_STATE = qubit(ONE, OMEGA_INV)
CCZ = {x: (-ONE if x == (1, 1, 1) else ONE) for x in product((0, 1), repeat=3)}
AND_STATE = {(a, b, a & b): ONE for a in (0, 1) for b in (0, 1)}
CHI = add({(0, 0, 0): ONE}, dicke(3, 1))


def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        raise SystemExit(1)


# ---------------------------------------------------------------------------
# 1. the six-copy projection: (I - X^6)(I - Z^6) psi^6 = 2 f6 (d61 - d65)

A6 = add(dicke(6, 1), scale(dicke(6, 5), -ONE))
test_points = [
    (ONE, Cyc.const(2)),
    (Cyc.const(3), OMEGA),
    (ONE + OMEGA, Cyc.const(Fraction(1, 2))),
    (Cyc.const(2) - IMAG, ONE + OMEGA ** 3),
    (Cyc.const(1), Cyc.const(Fraction(-5, 7)) + IMAG * 2),
]
for a, b in test_points:
    psi6 = tensor_power(qubit(a, b), 6)
    out = project(project(psi6, "Z" * 6, -1), "X" * 6, -1)
    f6 = a * b * (a ** 4 - b ** 4)
    check(f"six-copy projection at (a, b) = {a}, {b}",
          out == scale(A6, f6 * 2))

stab_points = [(ONE, ZERO), (ZERO, ONE), (ONE, ONE), (ONE, -ONE),
               (ONE, IMAG), (ONE, -IMAG)]
for a, b in stab_points:
    psi6 = tensor_power(qubit(a, b), 6)
    out = project(project(psi6, "Z" * 6, -1), "X" * 6, -1)
    check(f"six-copy projection vanishes at stabilizer state {a}, {b}",
          out == {})

# the (-1,-1) sector of the symmetric subspace is spanned by A6
for k in range(7):
    out = project(project(dicke(6, k), "Z" * 6, -1), "X" * 6, -1)
    check(f"sector of d_(6,{k})", out == {} or proportional(out, A6))

# ---------------------------------------------------------------------------
# 2. from A6 to CCZ

G4 = restrict(restrict(A6, 0, 0), 0, 0)
check("Z1 = Z2 = +1 branch of A6 is w_4", G4 == dicke(4, 1))
chi3 = restrict_plus(G4, 0)
check("X = +1 branch of w_4 is chi", chi3 == CHI)
ccz = gate_h(cnot(cnot(CHI, 0, 2), 0, 1), 0)
check("H_1 CNOT_13 CNOT_12 chi = CCZ", ccz == CCZ)
check("H_3 CCZ = AND state", proportional(gate_h(CCZ, 2), AND_STATE))

# the other kept branch and the discarded ones, for the record
G4bar = restrict(restrict(A6, 0, 1), 0, 1)
check("Z1 = Z2 = -1 branch of A6 is -X^4 w_4",
      G4bar == scale(dicke(4, 3), -ONE))
check("Z1 != Z2 branch of A6 is the stabilizer state |0000> - |1111>",
      restrict(restrict(A6, 0, 0), 0, 1)
      == add({(0, 0, 0, 0): ONE}, {(1, 1, 1, 1): -ONE}))

# ---------------------------------------------------------------------------
# 3. the catalysis circuit V on wires (a, b, g) = (0, 1, 2)


def circuit_v(s):
    s = cnot(s, 0, 2)
    s = cnot(s, 1, 2)
    s = gate_t(s, 2)
    s = cnot(s, 1, 2)
    s = cnot(s, 0, 2)
    s = cnot(s, 2, 0)
    s = cnot(s, 2, 1)
    s = gate_h(s, 2)
    s = gate_s(s, 2)
    return s


inp = tensor(tensor(TDAG_STATE, TDAG_STATE), T_STATE)
check("V (Tdag, Tdag, T) is proportional to the AND state",
      proportional(circuit_v(inp), AND_STATE))
check("V (Tdag, Tdag, T) = 2 AND (scalar 2 from the unnormalized H)",
      circuit_v(inp) == scale(AND_STATE, Cyc.const(2)))


def catalysis_round(s, a, b, g, c):
    """Postselected map on wires a, b, g (a CCZ state) and c (the
    catalyst, in the state Tdag = S^dagger T).  Output: T on a, b, g and
    |0> on c, up to a nonzero scalar."""
    s = gate_h(s, g)               # CCZ -> AND state
    s = gate_sdag(s, g)            # V^dagger in time order
    s = gate_h(s, g)
    s = cnot(s, g, b)
    s = cnot(s, g, a)
    s = cnot(s, a, g)
    s = cnot(s, b, g)
    s = cnot(s, g, c)              # inject T^dagger on g from c
    s = project(s, "".join("Z" if i == c else "I" for i in range(nq(s))), +1)
    s = cnot(s, b, g)
    s = cnot(s, a, g)
    s = gate_s(s, a)               # Tdag states -> T states
    s = gate_s(s, b)
    return s


def nq(s):
    return len(next(iter(s)))


s = tensor(CCZ, TDAG_STATE)
out = catalysis_round(s, 0, 1, 2, 3)
target = tensor(tensor_power(T_STATE, 3), qubit(ONE, ZERO))
check("one catalysis round: CCZ x Tdag -> T x T x T x |0>",
      proportional(out, target))

# two rounds: CCZ x CCZ x Tdag -> T^5 x |0> x |0>; the catalyst for the
# second round is the T state produced on wire 2, after S^dagger.
s = tensor(tensor(CCZ, CCZ), TDAG_STATE)      # wires 0..5 CCZ, 6 catalyst
s = catalysis_round(s, 3, 4, 5, 6)            # wires 3,4,5 -> T; 6 -> |0>
s = gate_sdag(s, 5)                           # wire 5: T -> Tdag catalyst
s = catalysis_round(s, 0, 1, 2, 5)            # wires 0,1,2 -> T; 5 -> |0>
target = tensor(tensor(tensor_power(T_STATE, 5), qubit(ONE, ZERO)),
                qubit(ONE, ZERO))
# wires now: 0,1,2 T; 3,4 T; 5 |0>; 6 |0>
check("two catalysis rounds: CCZ^2 x Tdag -> T^5 x |00>",
      proportional(s, target))

print("all checks passed")

# ---------------------------------------------------------------------------
# 4. checks added for Note 1b: the composed map Xi with exact normalization,
#    the exact scalar f/(2 sqrt 2), and three catalytic rounds.

SQRT2 = OMEGA - OMEGA ** 3          # omega + omega^-1 = sqrt 2 in Q(omega)
HALF = Cyc.const(Fraction(1, 2))
INV_SQRT2 = SQRT2 * HALF            # 1 / sqrt 2 = sqrt 2 / 2
check("sqrt2 squared is 2", SQRT2 * SQRT2 == Cyc.const(2))


def xi(psi):
    """The postselected map Xi of the note with normalized operators:
    (I - X^6)/2 (I - Z^6)/2, restrict qubits 1, 2 to 0, (I + X)/2 on the
    next qubit and drop its factor (|0> + |1>)/2, then H_1 CNOT_13 CNOT_12
    with H normalized."""
    s = tensor_power(psi, 6)
    s = scale(project(project(s, "Z" * 6, -1), "X" * 6, -1), HALF * HALF)
    s = restrict(restrict(s, 0, 0), 0, 0)
    # (I + X)/2 on the first remaining qubit leaves the vector
    # (<0| + <1|)-contraction tensor (|0> + |1>)/2; dropping the fixed
    # factor leaves the contraction itself, with no further scalar.
    s = restrict_plus(s, 0)
    s = gate_h(cnot(cnot(s, 0, 2), 0, 1), 0)
    s = scale(s, INV_SQRT2)
    return s


for a, b in test_points:
    out = xi(qubit(a, b))
    f6 = a * b * (a ** 4 - b ** 4)
    expected = scale(CCZ, f6 * HALF * INV_SQRT2)   # f / (2 sqrt 2)
    check(f"Xi psi^6 = f/(2 sqrt2) CCZ exactly at {a}, {b}", out == expected)
for a, b in stab_points:
    check(f"Xi psi^6 = 0 at stabilizer state {a}, {b}", xi(qubit(a, b)) == {})

# three catalytic rounds: CCZ^3 x Tdag -> T^7 x |000>, catalyst passed on
s = tensor(tensor_power(CCZ, 3), TDAG_STATE)   # wires 0..8 CCZ, 9 catalyst
s = catalysis_round(s, 6, 7, 8, 9)
s = gate_sdag(s, 8)
s = catalysis_round(s, 3, 4, 5, 8)
s = gate_sdag(s, 5)
s = catalysis_round(s, 0, 1, 2, 5)
target = tensor(tensor_power(T_STATE, 7), tensor_power(qubit(ONE, ZERO), 3))
# wires: 0,1,2 T; 3,4 T; 5 |0>; 6,7 T; 8 |0>; 9 |0>  -> permute to compare
perm = (0, 1, 2, 3, 4, 6, 7, 5, 8, 9)
s = clean({tuple(x[i] for i in perm): v for x, v in s.items()})
check("three catalysis rounds: CCZ^3 x Tdag -> T^7 x |000>",
      proportional(s, target))
check("one round is exact with no scalar: CCZ x Tdag -> T^3 x |0> equals",
      catalysis_round(tensor(CCZ, TDAG_STATE), 0, 1, 2, 3)
      == scale(tensor(tensor_power(T_STATE, 3), qubit(ONE, ZERO)),
               Cyc.const(4)))   # scalar 4 from two unnormalized H gates
print("all extra checks passed")
