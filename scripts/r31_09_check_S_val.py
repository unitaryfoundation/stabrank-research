"""
Check for each of the 5 surviving profiles of w_0:
When can S(x) = sum_{l=1}^6 (w_0)_l tau_l(x) have v_pi(S(x)) >= 3 for ALL x in F_a = x_a + K?
Recall that on F_0 = K, q_l(z) are quadratic forms on K with q_1 = 0, q_l(0) = 0,
such that sum_{l=1}^6 (w_0)_l (-1)^{q_l(z)} = 0 for all z in K.
On another fibre F_a = x_a + K, tau_l(x_a + z) = i^{a_l} (-1)^{q_l(z) + beta_l(z) + c_l},
where beta_l(z) = B_{q_l}(x_a, z) (since l_l(z) = 0 on K!) is a LINEAR form on K in the span of B_{q_l}!
WAIT A SECOND! Look at beta_l(z) on K:
For z in K = ker(L), l_l(z) = 0!
So B_l(x_a, z) = B_{q_l}(x_a, z) + l_l(x_a) l_l(z) = B_{q_l}(x_a, z)!
"""
import itertools
import numpy as np

def v_pi(z):
    re, im = int(round(z.real)), int(round(z.imag))
    if re == 0 and im == 0:
        return 999
    v = 0
    while (re + im) % 2 == 0:
        re, im = (re + im) // 2, (im - re) // 2
        v += 1
    return v

def check_profile(w0):
    print(f"\n=== Checking w0 = {w0} ===")
    # Find all sign vectors s in {1} x {-1,1}^5 where w0 . s == 0 (these are allowed on F_0)
    Q0 = []
    for bits in itertools.product([0, 1], repeat=5):
        q = (0,) + bits
        s = [1 if b == 0 else -1 for b in q]
        if sum(w0[l] * s[l] for l in range(6)) == 0:
            Q0.append(q)
    print(f"|Q0| = {len(Q0)}")

    # Now for each a in {0} x {0,1}^5, find all q in {0,1}^6 (with q_1=0) such that
    # S(a, q) = sum_{l=1}^6 w0[l] * i^{a_l} * (-1)^{q_l} has v_pi(S(a, q)) >= 3!
    good_a = []
    for abits in itertools.product([0, 1], repeat=5):
        a = (0,) + abits
        # Check which q in {0} x {0,1}^5 give v_pi(S(a, q)) >= 3
        Qa_high = []
        Qa_zero = []
        for qbits in itertools.product([0, 1], repeat=5):
            q = (0,) + qbits
            val = sum(w0[l] * (1j ** a[l]) * (-1 if q[l] else 1) for l in range(6))
            vp = v_pi(val)
            if vp >= 3:
                Qa_high.append(q)
            if vp == 999:
                Qa_zero.append(q)
        # Note: on F_a, as z varies over K, q_{l,a}(z) = q_l(z) ^ beta_l(z) ^ c_l
        # If N_{F_0} has rank 5, then {(-1)^{q(z)} : z in K} spans a 5D subspace of R^6 (orthogonal to w0).
        if len(Qa_high) >= 5:
            good_a.append((a, len(Qa_high), len(Qa_zero)))
    print(f"Number of a in {{0}}x{{0,1}}^5 with |Qa_high| >= 5: {len(good_a)}")
    for a, nh, nz in good_a[:10]:
        print(f"  a={a}: |Qa_high|={nh}, |Qa_zero|={nz}")

def main():
    reps = [
        (1, -1, 0, 0, 0, 0),
        (1, -1, -1, 1, 0, 0),
        (2, -1, -1, -1, 1, 0),
        (1, 1, -1, -1, -1, 1),
        (2, -2, -1, 1, 1, -1),
    ]
    for w0 in reps:
        check_profile(w0)

if __name__ == "__main__":
    main()
