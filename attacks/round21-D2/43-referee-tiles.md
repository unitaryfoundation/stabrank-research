# Route 43 (round 21): referee of the phase-3 construction and junk results

Pure reasoning; every step re-derived by hand. Verdicts: **Correct** / **Gap-fixable** (with the fix) / **Wrong** (with a counterexample).

## 1. `22-efficiency.md`

### Entry 4 ($120/19$): the Wilson step and "admissible $n$": Correct

- $\Gamma=L(K_{2,2,2,2})$ is 10-regular: each vertex, an edge $ab$ of $H$, lies in $K_6(B_a)$ and $K_6(B_b)$ with degree 5 in each, and the blocks are edge-disjoint. So $\gcd(\deg)=10$ and $\lvert E(\Gamma)\rvert=120$.
- Wilson's theorem (1976): $K_n$ has a $G$-decomposition for all large $n$ with $\lvert E(G)\rvert\mid\binom n2$ and $\gcd(\deg G)\mid n-1$. The file states exactly these conditions.
- Admissible $n$ exist in every residue class $n\equiv1\pmod{240}$: $10\mid n-1$, and $\binom n2=n\cdot\tfrac{n-1}2$ with $120\mid\tfrac{n-1}2$.
- A $\Gamma$-decomposition of $K_n$ gives $\mathbf 1_{\Lambda_2}=\sum_{\text{copies}}\Psi_{\Gamma_i}$, each copy embedded on its 24 coordinates with rank $\le19$. So $\chi(D^n_2)\le\tfrac{19}{120}\binom n2$.
- For arbitrary $n$, monotonicity $\chi(D^n_2)\le\chi(D^{n'}_2)$ ($n\le n'$, by restriction) together with an admissible $n'\le n+240$ gives $\chi(D^n_2)\le\tfrac{19}{240}n^2+O(n)$. So the $o(n^2)$ is in fact $O(n)$.

The pieces the coordinator did not check also re-check:
- $V_{\rm even}(B_a)\cap V_{\rm even}(B_b)=\{0\}$.
- The cut argument gives $R=\{0,\mathbf 1_8\}$.
- $\phi(1^6)=p_7$ uses $\sum_{a\le8}p_a=0$.
- $\phi$ is injective, since a kernel vector would give a relation avoiding $p_7$.

### Thm 9.1 (section bound): Correct (for $\pm1$ and all unit weights; general complex weights conditional)

- The basis has $t-\eta$ points.
- $S_p$ is odd, because affine combinations have odd support.
- $p\in\mathrm{aff}(\mathcal B\setminus X)$ iff $S_p\subseteq\mathcal B\setminus X$, by uniqueness of the representation over an affine basis.
- $\tau\le\eta$ (pick one element of each $S_p$), which gives the final inequality.

On weights:
- For unit weights ($\pm1,\pm i$) the restricted function is Clifford-equivalent to an affine $W$ (route 36 Thm 1.2's argument). That covers all junk.
- For arbitrary nonzero complex weights one needs $\chi(\text{weighted }W_m)\ge\lceil m/2\rceil$. That is not re-checked here; route 33 §8 re-proved only the $m=5$ case by hand.

The upper bound $\lceil t/2\rceil-\mu$ is correct: $\Xi$ pieces on disjoint even words, plus monotonicity (Lemma 1.1(c)) when those words carry extra relations.

### Entry 10: Correct (one off-by-one)

**The LDPC characterisation is Correct.**
- Qubits are hyperedges (the set of blocks containing the qubit), and block degree 6 is column weight 6.
- "Two blocks share $\le1$ qubit" is linearity, which is a 4-cycle-free Tanner graph.
- $R=\ker N$ (rows are hyperedges).
- Conversely, every such $N$ is realised, including weight-1 rows.
- Tanner's bound gives $d\ge\gamma+1=7$.
- *Minor off-by-one:* $\eta$ counts even words, so $\eta\ge t-\#\text{rows}-1$, not $t-\#\text{rows}$. Harmless.

**Petal family $180/29$: Correct.**
- There are 16 triples ($c$ determined by $(a,b)$), each vertex in 4; the petal 4-cycles give each vertex 2 more, for degree 6.
- Linearity: cross pairs lie only in triples, petal pairs only in cycle edges.
- 28 qubits.
- $R=\{0,A\cup B,B\cup C,A\cup C\}$: the cycle edges force unions of petals, and the triples force an even number of petals.
- Upper bound $3+2=5$: the 8 points of $A\cup B$ carry exactly one relation, and $C$ is affinely independent.
- Lower bound: $\mathcal B=\{x_1..x_4,y_1..y_3,z_1..z_3\}$, with $S_{y_4}=\{x_\ast,y_1,y_2,y_3\}$ and $S_{z_4}=\{x_\ast,z_1,z_2,z_3\}$ (both of size 7), and $X=\{x_1\}$. This gives $\lceil9/2\rceil=5$.
- $12\cdot15=180$ and $24+5=29$.

### Entry 11 ($T_2^\ast(O)$, $q=4$, $\eta=18$): Correct (proof of the degree-$\ge4$ step supplied)

I re-derived every piece.

**Degree $\le2$: $7+10$.**
- Quadratics modulo affine functions correspond to the 15-dimensional space of alternating forms, which splits as $6$ ($\mathrm{Tr}$ of $\mathbb F_4$-alternating) $\oplus$ $9$ ($\mathrm{Tr}$ of Hermitian).
- $\mathrm{Tr}\beta(d,\omega d)=\mathrm{Tr}(\omega\beta(d,d))=0$ and $\mathrm{Tr}\,h(d,\omega d)=h(d,d)$.
- The six Hermitian values re-check, including $c_2=(\omega^2,\omega,\omega^2)$ and $c_3=c_1+c_2$.
- The only dependency is that the six values sum to 0, because $c_1+c_2+c_3=0$. $\mathrm{Tr}(c_1\cdot b)$ and $\mathrm{Tr}(c_2\cdot b)$ are independent, so the rank is 5, the kernel 4, and the quadratic part $6+4=10$.

**Degree 3.**
- $z_i^3z_j$ is killed at $d=e_i$.
- At $d=(1,1,1)$, the $x$-linear parts force $c_{112}=c_{121}=c_{211}=c$.
- At $d=(1,\omega,\omega^2)$ the $x_1,x_2,x_3$ coefficients are each $c(\omega+\omega^2)=c$, so $c=0$.
- $\mathrm{Tr}(z_1z_2z_3)$ has line sums $\mathrm{Tr}(d_1d_2d_3)=0$ on all six directions, so it is a word.
- The case $\mathrm{Tr}(c)=1$ is impossible: the image of the quadratic evaluation map is exactly the sum-zero vectors, and $(0,0,0,1,1,1)$ is not one of them.

**Degree $\ge4$: none, with a cleaner proof than the file's.**
- Along $d=e_i$, $\sum_{\lambda\in\mathbb F_4}(x_i+\lambda)^{k}=\binom k3x_i^{k-3}$, which is $[k=3]$ for $k\le3$.
- So the line sum of $\mathrm{Tr}(\sum c_kz^k)$ along $e_i$ is $\mathrm{Tr}\big(\sum_{k_i=3}c_k\prod_{j\ne i}x_j^{k_j}\big)$ (for $k=(3,3,\ast)$-type norm monomials, without the trace).
- By uniqueness of the trace representation this vanishes iff every $c_k$ with $k_i=3$ is $0$. So words contain no exponent 3.
- The $\mathbb F_2$-degree $\sum_i\mathrm{wt}_2(k_i)$ is then at most 3.

So $\eta=18$ and $\mathrm{rk}_2N=46$.

The derived claims check:
- Section bound $\lceil(46-\tau)/2\rceil$.
- Record iff $\chi\le23$ ($960/(128+\chi)>120/19\iff\chi<24$).
- The "28" construction is **Plausible**: the claim that every $D_d$ meets $K$ nontrivially, i.e. that the cosets of $K$ are words, is not re-derived. The coset of $K$ is a word iff every line-direction plane $D_d$ meets $K$ nontrivially; that part is Correct.

### Lemma 13.1 (cut designs): Correct

- $B_e$ is a 6-set, and two edges share $\le1$ cut. The $B_e$ are distinct, because an edge lies in 6 cuts but shares $\le1$ with any other edge.
- $\mu_a+\mu_b=1_{B_{ab}}$, so $M_*\Psi_G$ is exactly the junk, with no collisions.
- $V_{\rm even}(B_e)$ pairwise meet only in $0$, so the sieve cost is $2m$.
- $\chi(M_*\Psi_G)\le\chi(\Psi_G)$ by Lemma 1.1(b) (a $\langle+|$ contraction).
- Hence $\mathrm{eff}\ge15m/(2m+\chi(\Psi_G))$.
- The $C_8$ instance works: any two edges of $C_8$ form the cut of an arc, so the 24 pairs of $K_{2,2,2,2}$ are 24 cuts, each edge lies in 6 of them, and $\chi(C_8)=3$.
- Girth $\ge7$ holds: a cut meets a triangle in 0 or 2 edges, so the 6 cuts through $e$ split between $f$ and $g$.
- $c^\ast\le(2+1/\varepsilon_7)/30$ is correct. "The recursion terminates" is a statement about this mechanism, not a theorem.

## 2. `36-junk-rank-lower.md`

**Lemma 1.1: Correct.** $p_j\in\mathrm{aff}(P_K)$ iff $p_j$ is an odd sum from $P_K$, iff there is an even relation $S\cup\{j\}$.

**Closed + independent $\iff\lvert c\cap Q\rvert\ge2$: Correct.** A word with $c\cap Q=\{j\}$ violates closedness, and a word with $c\cap Q=\emptyset$ violates independence.

**Thm 1.2: Correct, for all unit values.**
- On affinely independent points any $U$-pattern is $i^{\mathrm{lift}\phi_1}(-1)^{\phi_2}$ for affine $\phi_1,\phi_2$.
- These extend to a diagonal Clifford on $\mathbb F_2^N$.
- So the restriction is Clifford-equivalent to an affine $W$. No weighted-$W$ input is needed.

**Lemma 2.1: Correct.**
- Lower bound: Singleton applied to the injective projection $R\to\mathbb F_2^Q$ with distance $\ge2$.
- Upper bound: the systematic basis argument. If $\lvert c\cap I\rvert=1$ then $c=c_i$ (the projection onto $I$ is bijective), and $Y$ meets $c_i\setminus I\ne\emptyset$.

**Thm 2.2: Correct.** It follows from $\tau_2\le2k$.

**Thm 2.3: Correct.**
- Each $P_{c_j}$ carries only the relation $c_j$ (words are unions of the $c_j$), so it is $\Xi_{\lvert c_j\rvert-2}$. Sign freedom holds for $m\ge2$, i.e. $\lvert c_j\rvert\ge4$.
- The rest is affinely independent.
- The totals add to $\lceil t/2\rceil-k$, since $\sum\lvert c_j\rvert$ is even.

**Cor 2.4: Correct, within its stated class.**
- $k\le t/L$ gives $\ge\tfrac12-\tfrac1L$ per point. With $L\ge8$ ($d\ge7$ and even) this is $\ge\tfrac38$, so $\mathrm{eff}\le15/(2+\tfrac38)=120/19$.
- The class is: sieve pairs on the blocks, plus *any* decomposition of the junk, and no fresh edges.
- It is **not** a statement about $\chi(\Psi_\Gamma)$ itself. The paper must phrase it that way.

**Thm 4.1: Correct.**
- $\sigma_i=12+3\lvert T_i\rvert-4e_i\ge12+3\lvert T_i\rvert-4w_2(T_i)\ge0$ by the slack lemma (re-derived in route 33 §2). Non-edges of weight 2 only increase $\sigma_i$, as claimed.
- $\chi(\rho)\ge(j+f-\tau_2)/2$, since $\rho$ is $\pm1$ on $j+f$ distinct points.
- The algebra gives $\lvert E\rvert-6\,\mathrm{cost}\le3\tau_2-2f-\sum\sigma_i$.
- Record: $120-114=6=3\cdot2$.
- Cor 4.2(3): $\mathrm{eff}\le30s/(5s-\tau_2)$. Beating $120/19$ needs $\tau_2>s/4$, and $45/7$ for $PG(3,2)$ re-checks.
- The frame argument for $\tau_2=5$ (Veronese) is correct: every plane holds $\le3$ frame points, so every complement holds $\ge2$.

## 3. `26-junk-accounting.md` Part 2

**Thm 7.1: Correct.**
- $e_K\le6\lvert K\rvert+\varepsilon_K$ and $\varepsilon_K\le3j_K$ (Thm 2.2, refereed in route 33).
- $\varepsilon_K\le E(d_K)$ holds trivially.
- The thresholds re-check: $E(3)=6$ and $E(4)=10\le12$, so $\varepsilon=0$ below them. At $d=5$: $15-6=9$ and $15-12=3$.

**Prop 8.1: Correct.**
- ($\Rightarrow$) The other $\chi-2$ terms sum to $-g_n$, and Prop 3.3 gives $\ge$.
- ($\Leftarrow$) The sieve pair plus an optimal decomposition of $-g_n$ has $\chi(D^n_2)$ terms, hence is optimal.

The data re-check:
- $g_5=0$ and $g_6=\delta_{1^6}$;
- $g_7=D^7_6\cong W_7$ (rank 4);
- $g_8=D^8_6=X^{\otimes8}D^8_2$ (weight $10>8$).

The file skips $n=9$, where $g_9=D^9_6\cong D^9_3$ is a single layer. Harmless.

Cor 8.2 is also Correct: optimal implies LM, $j_K=\lvert\mathrm{supp}\,g_n\rvert\sim2^{n-2}$ and $r=O(n^2)$.

**Prop 9.1: Correct.**
- The edges of $K_S$ affinely span $V_{\rm even}(S)$, so $V_{\rm even}(S)\subseteq A_K$.
- $\lvert K\rvert=1$ holds trivially.
- $\lvert K\rvert=2$, case (ii) with $V_{\rm even}(S)\not\subseteq H$: the coset has $2^{s-2}$ points, at most $\binom s2$ of them edges.
- Every other case gives a quadric level set of $V_{\rm even}(S)$ containing all edges. The case (ii) with $V_{\rm even}(S)\subseteq H$ needs the note that the complement of a level set inside $H$ is a level set.
- By Lemma Q (dimension count: the $\binom s2+1$ quadratics on $V_{\rm even}(S)$ have edge evaluations of rank $\binom s2$), $Q\in\{e_2,1\}$. So $T\cap V_{\rm even}(S)$ is $\{w\equiv2\ (4)\}$ or everything, and contains the $N_s$ points.
- The table re-checks: $N_s=1,7,28,84,211$ against $2^{s-2}-\binom s2=1,11,36,92,211$.

## 4. `35-depth.md`

**Prop 1.1: Correct.**
- $\mathbb Z[i]_{(\pi)}$ is a DVR, so the Smith form exists.
- (a) $v((Vc)_i)\ge-e_i$, and $V^{-1}$ is integral.
- (b) Let $b=Va$. $U$ preserves the minimum valuation, so the minimum is $\min_i(e_i+v(b_i))\le e_r$, attained at $b=\epsilon_r$.
- (c) Units are $\equiv1\pmod\pi$.
- Nit: "$\kappa=0$" should read "$\kappa\le0$".

**Thm 2.1: Correct.**
- $\pi^{d_1}c_l\in\mathbb Z[i]$ with modulus $2^{(d_1-\kappa_l)/2}$.
- The divisibility of $G_j$ holds, including $j=J$ (negative depths give valuation $>d_1$).
- $G_j\ne0$ by independence.
- The norm bound $\lvert z\rvert\ge2^{e/2}$ on $\pi^e\mathbb Z[i]\setminus0$ gives $y_{j+1}\le S_j$ and $2^{d_1/2}\le S_J$, hence the product bound.
- $m\le2^{m-1}$ and $1+m\le2^m$ give $\le2(r-1)$.
- It needs a $\mathbb Z[i]$-valued target. That holds for $\{0,1\}$ targets.

**Prop 7.2: Correct.**
- $n=6$ uses route 1 Thm 7, as patched in route 33 §8: depth 2.
- $n=5$, monomial, depth 0 gives $\Lambda_2(5)=A\triangle A'$. The size equation $a+a'-2i=10$ with powers of 2 (and $i\le\min$) has only the solutions $(8,4,1)$ and $(8,2,0)$. Both force $\ge7$ edges on a 3-flat, but $e(3)=6$.
- Depth 1: both terms are in the top layer ($m_1\ge2$), so they share a support. The values of $\pi^{-1}(1+ui^p)$ are $0$, units, or of modulus $\sqrt2$, and a $\{0,1\}$ target forces the support $\{p\text{ odd}\}$ (or even), which is a flat.
- Depth $\ge3$ is excluded by Prop 3.1's gap bound.

**Prop 8.1: Correct.**
- An odd count is a $\pi$-unit, and the Gauss-sum valuations are $\ge\dim(A_l\cap F)$.
- If (a) fails, the shallow part has valuation $\ge1$, so $\sum_FG_K$ has valuation exactly 0. That forces $F\cap U_{\rm deep}\ne\emptyset$.
- The rank inequality follows by counting shallow terms against route 30's hitting number, for any decomposition (optimal gives $\chi$).
- It needs coefficients in $\mathbb Q(i)$, which is WLOG (route 26 §1.1).

## Verdict

| item | verdict |
|---|---|
| 22 Entry 4: Wilson step, admissible $n$ | **Correct** ($n\equiv1\bmod240$ admissible; the error term is $O(n)$) |
| 22 Thm 9.1 (section bound) | **Correct** for unit weights (all junk); general complex weights need weighted-$W$ (not re-checked) |
| 22 Entry 10: LDPC characterisation | **Correct** (minor: $\eta\ge t-\#\text{rows}-1$) |
| 22 Entry 10: petals $180/29$ | **Correct** |
| 22 Entry 11: $\eta=18$ | **Correct**; I supplied a clean proof of the degree-$\ge4$ step (no exponent 3 survives $d=e_i$). The "28" construction is Plausible |
| 22 Lemma 13.1 (cut designs) | **Correct** |
| 36 Lemma 1.1, Thm 1.2, Lemma 2.1, Thm 2.2, Thm 2.3 | **Correct** |
| 36 Cor 2.4 ($120/19$ optimal) | **Correct within its class** (sieve pairs plus any junk decomposition, no fresh edges); not a statement about $\chi(\Psi_\Gamma)$ |
| 36 Thm 4.1 (efficiency inequality) | **Correct**, sharp at the record |
| 26 Thm 7.1, Prop 8.1 (+ Cor 8.2), Prop 9.1 | **Correct** |
| 35 Prop 1.1, Thm 2.1, Prop 7.2, Prop 8.1 | **Correct** (nit: $\kappa\le0$ in 1.1) |

No counterexamples: everything in this batch can go into the paper as stated, with the phrasing caveats above (Cor 2.4's class; unit weights in Thm 9.1).
