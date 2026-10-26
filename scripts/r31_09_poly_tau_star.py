"""
Find the exact polynomial formula for tau_* = (tau_2 + tau_3 + tau_4 - tau_5)/2
whenever a_2 ^ a_3 ^ a_4 ^ a_5 = 0 and q_2 ^ q_3 ^ q_4 ^ q_5 = 0!
"""
import itertools

def main():
    for a2, a3, a4 in itertools.product([0, 1], repeat=3):
        a5 = a2 ^ a3 ^ a4
        for q2, q3, q4 in itertools.product([0, 1], repeat=3):
            q5 = q2 ^ q3 ^ q4
            t2 = (1j ** a2) * (-1 if q2 else 1)
            t3 = (1j ** a3) * (-1 if q3 else 1)
            t4 = (1j ** a4) * (-1 if q4 else 1)
            t5 = (1j ** a5) * (-1 if q5 else 1)
            val = (t2 + t3 + t4 - t5) / 2
            #Check if |val| == 1 ALWAYS!
            assert abs(val) == 1, f"Failed at {a2,a3,a4,q2,q3,q4}: {val}"
            # Find u_* in {0,1,2,3} such that val == i^{u_*}
            for u_star in range(4):
                if val == (1j ** u_star):
                    break
            l_star = u_star % 2
            q_star = u_star // 2
            # Wait: what is l_star in terms of a2, a3, a4?
            # Notice a2 + a3 + a4 - a5 is ALWAYS 0 or 2!
            # Wait: when is l_star == 1?
    print("ALL 64 tuples with a2^a3^a4^a5=0 and q2^q3^q4^q5=0 have |(t2+t3+t4-t5)/2| == 1 !!")
    # Let's print u_star for a2=q2=0 as a function of (a3, a4, q3, q4):
    print("For a2=0, q2=0:")
    for a3, a4, q3, q4 in itertools.product([0, 1], repeat=4):
        a5 = a3 ^ a4
        q5 = q3 ^ q4
        val = (1 + (1j ** a3)*((-1)**q3) + (1j ** a4)*((-1)**q4) - (1j ** a5)*((-1)**q5)) / 2
        for u_star in range(4):
            if val == (1j ** u_star):
                break
        print(f"  a3={a3}, a4={a4}, q3={q3}, q4={q4} -> u_* = {u_star} (l_*={u_star%2}, q_*={u_star//2})")

if __name__ == "__main__":
    main()
