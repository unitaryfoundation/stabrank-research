# Two projections on separate paths

We obtain
~~~math
          \boxed{\displaystyle c_T<0.394557121154.}
~~~
The two paths in [Section 13.2](README.md#132-a-23-site-block-followed-by-a-25-site-block) can each absorb a phase at their endpoint. Separating them raises the cost of one correction. The saving on the shorter corrections more than covers it.

## 1. Where the two phases go

The 23-site and 25-site paths produce $C_{94}$ and $C_{102}$ before their final join. Leave them separate. The correction identity in Section 13.2 is a coefficient identity on products of six-qubit cats, so it holds after joining **only within** each path. Keep the second path's conjugate orientation in the long correction.

Designate one free bit at an end of each path. On each such bit apply
~~~math
                \pi=\langle 0|+\zeta^{-1}\langle 1|.
~~~
The missing bit of an even string is the parity of the remaining string. Its phase in the cat cancels the phase in $\pi$. We get $T^{\otimes93}\otimes T^{\otimes101}$.

Fix a multiplicative price $p$ attaining $x=p(T)=2^{c_T}$ by [PRICES.md](PRICES.md). For a state $V$ on a path put
~~~math
                    \widehat p(V)=p(\pi V)/x .
~~~
On a product of two paths use $p((\pi\otimes\pi)W)/x^2$. Both functions are subadditive and the latter equals $\widehat p(U)\widehat p(V)$ on $U\otimes V$. The normalized price of the target is $x^{192}$. A literal stabilizer costs at most one in these units, since $\pi$ uses one $S^\dagger T$ ancilla and a Bell projection. The same is true after any previously allowed stabilizer operation.

Use $q=1.31506809$ for general one-qubit states, as in Section 22. We may take $x\ge r=1.314539$, since $\log_2 r<0.394557121154$.

## 2. The cost of separating the paths

Expand each alternating correction from the opposite end, with the designated bit as the last outgoing bit in Section 9. At length $k$ there are $P_k$ branches, $P_{k-1}$ of which fix the designated bit. The mirror fixes the opposite value. Both orientations may be paired before the internal edge bras are applied, just as in Section 8.2.

The long correction pairs two orientations with a relative fourth root of unity. With separate paths this uses $P_{23}P_{25}$ pairs. Each costs at most one after normalization. In $P_{22}P_{24}$ pairs **both** designated bits are fixed. If their sum in the first orientation is $j$, the projections multiply the coefficients by $\zeta^{-j}$ and $\zeta^{-(2-j)}$. The relative factor $\zeta^{2j-2}$ is a fourth root. Absorb it on the stabilizer control before pairing. We can then use $\langle 0|+\langle 1|$ on both bits, at cost $1/x^2$ after normalization. Thus the long correction costs at most
~~~math
 P_{23}P_{25}-(1-1/x^2)P_{22}P_{24}
 =P_{48}+P_{22}P_{24}/x^2
 \le P_{48}+P_{22}P_{24}/r^2 .
~~~
The identity follows from the recurrence in Section 9.

## 3. Where the saving comes from

For a single-path correction $H(f)$ keep the old cost for $f=0$ and for directions on an axis or diagonal. Otherwise the price bound becomes
~~~math
            \widehat p(H(f))\le qP_k-q(1-1/r)P_{k-1}.
~~~
On a fixed branch put the relative phase on the existing one-qubit control and apply $\langle 0|+\langle 1|$ to the bit. This costs at most $q/x$. All other branches cost at most $q$.

The 23-site corrections with general directions occur $171370725760$ times. Use the displayed saving for all of them. On the 25-site path round the saving down to
~~~math
      \Delta=10^{-8}\lfloor 10^8q(1-1/r)P_{24}\rfloor
            =396046588304364593/10^8 .
~~~
There are $21749089984$ general directions counted with multiplicity in the initial 25-site states. The total saving on single-path corrections is therefore
~~~math
        D=171370725760\,q(1-1/r)P_{22}+21749089984\,\Delta.
~~~

Use the same discount $\Delta$ for every general direction in the product expansions on two 25-site paths, including in all the children. The proof of inequalities (1)–(3) in [QUADRATIC.md](QUADRATIC.md) uses only subadditivity, the price of each term, and the product rule on separate factors. Section 1 above supplies all three. In particular if a trimmed term vanishes under projection, the positive part in (1) still applies.

## 4. Certificate

Use the 797 pairs in [quadratic.json](quadratic.json) with the new multipliers in [open.json](open.json), encoded as in QUADRATIC.md. There are 344 positive initial bounds from pairs of identical states. Five stages improve 24, 34, 32, 38 and 37 bounds. In units of $3^{48}/10^{12}$ the last test under the assumption $S<2457876000$ gives $S>2457878825$. Deduct only $2457876000$ units. The two mask families of Section 23 remain disjoint from the product calculation. Their two root directions are special. Use the original costs of their extra corrections, which are still upper bounds.

Write $M$ for the combined mask savings from Section 23. Starting with the unmasked count of Section 20 and the control price of Section 22 gives
~~~math
\begin{aligned}
 x^{192}&\le 62100497942464676189443+1540529742949037530176\,q\\[2pt]
 &\quad+ P_{22}P_{24}/r^2-D-M-2457876000\cdot3^{48}/10^{12}\\[2pt]
 &=\frac{27542567704204950283830985411885745321024611}{432003195630250000000}.
\end{aligned}
~~~
The base-two logarithm of this rational divided by 192 lies strictly between $0.394557121153$ and $0.394557121154$. This calculation starts from the unprojected count. It uses neither of the earlier endpoint savings.

Run the [integer and rational verifier](verify_open.py) from the repository root.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_open.py
~~~
