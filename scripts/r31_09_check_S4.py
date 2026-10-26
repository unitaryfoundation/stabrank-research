"""
Check when four normalized mu_4 quadratic phases sigma_1, sigma_2, sigma_3, sigma_4 on F_2^d
can satisfy v_pi(sigma_1(x) - sigma_2(x) - sigma_3(x) + sigma_4(x)) >= 3 for ALL x in F_2^d!
By our exact congruence mod varpi^3:
v_pi(sigma_1(x) - sigma_2(x) - sigma_3(x) + sigma_4(x)) >= 3 for all x in F_2^d
IF AND ONLY IF:
  l_1(x) ^ l_2(x) ^ l_3(x) ^ l_4(x) = 0  for all x in F_2^d, AND
  q_1(x) ^ q_2(x) ^ q_3(x) ^ q_4(x) = 0  for all x in F_2^d!
WAIT A SECOND!
Read those two equations again:
  l_4(x) = l_1(x) ^ l_2(x) ^ l_3(x)  for all x in F_2^d, AND
  q_4(x) = q_1(x) ^ q_2(x) ^ q_3(x)  for all x in F_2^d!!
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

def main():
    # Wait: if l_1 = q_1 = 0 (by dividing by sigma_1), then:
    # l_4(x) = l_2(x) ^ l_3(x) and q_4(x) = q_2(x) ^ q_3(x) for ALL x in F_2^d!
    # WAIT A SECOND!
    # Is u_4(x) = (l_2(x) ^ l_3(x)) + 2 (q_2(x) ^ q_3(x)) mod 4 a QUADRATIC PHASE when
    # u_2(x) = l_2(x) + 2 q_2(x) and u_3(x) = l_3(x) + 2 q_3(x) are quadratic phases?!
    # Let's check the bilinear polarization B_4(x, y) of u_4(x)!
    # Recall that for u(x) = l(x) + 2 q(x) mod 4, its mod-2 bilinear polarization is:
    #   B_u(x, y) = B_q(x, y) ^ (l(x) l(y))  (Wait: no! Wait: what is u(x+y) - u(x) - u(y) mod 4?!)
    # Let's check!
    # Because l(x) in {0,1} satisfies l(x ^ y) = l(x) + l(y) - 2 l(x) l(y) in Z:
    #   u(x ^ y) = l(x ^ y) + 2 q(x ^ y)
    #            = l(x) + l(y) - 2 l(x) l(y) + 2 (q(x) + q(y) + B_q(x, y))  (mod 4)
    #            = u(x) + u(y) + 2 (B_q(x, y) ^ l(x) l(y))  (mod 4)!
    # So u(x) = l(x) + 2 q(x) is ALWAYS a valid mu_4 quadratic phase for ANY linear form l: F_2^d -> F_2
    # and ANY quadratic form q: F_2^d -> F_2!
    # AND now let's check what 1 - sigma_2(x) - sigma_3(x) + sigma_4(x) is when
    # l_4 = l_2 ^ l_3 and q_4 = q_2 ^ q_3!
    for a2, a3, q2, q3 in itertools.product([0, 1], repeat=4):
        a4 = a2 ^ a3
        q4 = q2 ^ q3
        s2 = (1j ** a2) * ((-1) ** q2)
        s3 = (1j ** a3) * ((-1) ** q3)
        s4 = (1j ** a4) * ((-1) ** q4)
        val = 1 - s2 - s3 + s4
        print(f"a2={a2}, a3={a3}, q2={q2}, q3={q3} -> s2={s2}, s3={s3}, s4={s4} -> 1 - s2 - s3 + s4 = {val} (v_pi={v_pi(val)})")

if __name__ == "__main__":
    main()
