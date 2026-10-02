"""Magic code states of Qassim-Pashayan-Gosset (Eq. 13) for k = 2:  |L^> ~ sum_{x in L^perp} w^{|x|} |x>,
L = span(v1, v2) in F_2^m.  Up to permutation L is given by the sizes (a, b, c) of the three regions
(only v1, only v2, both); L^perp = {x : parity(A) = parity(B) = parity(C)}.  The state is returned on
m - 2 qubits (one coordinate of A and one of B are functions of the others: a CNOT circuit, so the rank is unchanged)."""
import itertools, numpy as np
W = np.exp(1j * np.pi / 4)

def code_state(a, b, c):
    assert a >= 1 and b >= 1
    m = a + b + c; n = m - 2
    v = np.zeros(2 ** n, dtype=complex)
    for idx in range(2 ** n):
        bits = [(idx >> (n - 1 - q)) & 1 for q in range(n)]
        xa, xb, xc = bits[:a - 1], bits[a - 1:a + b - 2], bits[a + b - 2:]
        p = sum(xc) % 2 if c else 0
        if c == 0: p = 0
        da = (sum(xa) + p) % 2; db = (sum(xb) + p) % 2          # the dropped coordinates
        v[idx] = W ** (sum(bits) + da + db)
    return v / np.linalg.norm(v)

def partitions(m):
    return [(a, b, c) for a in range(m, 0, -1) for b in range(a, 0, -1) for c in range(b, -1, -1) if a + b + c == m]

if __name__ == '__main__':
    for p in partitions(10): print(p, 'need chi <= 5')
