"""Check: T^{(x)m} = <s|_B D^{m+b}_m for m = 2^d - 1 = b, where s is a combination of 2 stabilizer states on B.

B = blocks of sizes 1, 2, 4, ..., 2^{d-1}; s is supported on A' = {x_B constant on each block}, whose points
have weights c_0 + 2 c_1 + 4 c_2 + ... = every value 0..b exactly once. On A', s(c) = w^{c_0} i^{c_1} (-1)^{c_2}
(complex-conjugated below), i.e. s = alpha s' + beta s'' with w^{c_0} = (1+w)/2 + (1-w)/2 (-1)^{c_0}.
Then <s|_B D^{m+b}_m = sum_i conj(s(y_i)) D^A_{m-i} = const * T^m.
Run: uv run --with numpy python dicke_contract.py
"""
import numpy as np

W8 = np.exp(1j * np.pi / 4)


def check(d):
    m = b = 2 ** d - 1
    n = m + b
    # qubit order: A = bits 0..m-1, B = bits m..n-1
    D = np.array([1.0 if bin(x).count('1') == m else 0.0 for x in range(1 << n)])
    # blocks of B
    blocks, start = [], m
    for j in range(d):
        blocks.append(list(range(start, start + 2 ** j)))
        start += 2 ** j
    s = np.zeros(1 << b, complex)
    for c in range(1 << d):
        y = 0
        for j in range(d):
            if c >> j & 1:
                for q in blocks[j]:
                    y |= 1 << (q - m)
        c0, c1, c2 = c & 1, c >> 1 & 1, c >> 2 & 1
        s[y] = W8 ** c0 * 1j ** c1 * (-1) ** c2
    # contraction <s|_B D : result on A
    Dm = D.reshape(1 << b, 1 << m)  # index = xB * 2^m + xA
    out = s.conj() @ Dm
    T = np.array([W8 ** bin(x).count('1') for x in range(1 << m)])
    k = out[0] / T[0]
    err = np.abs(out - k * T).max()
    # the two stabilizer pieces of s
    alpha, beta = (1 + W8) / 2, (1 - W8) / 2
    print(f'm = b = {m}: max |<s|D - k T| = {err:.2e} (k = {k:.4f}); s = {alpha:.3f} s1 + {beta:.3f} s2')


for d in (2, 3, 4):
    check(d)
