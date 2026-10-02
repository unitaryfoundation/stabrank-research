# Route 25: the bipartite grid version of $f(r)$

Pure reasoning, no computation, no Bash. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

## Plan

1. Set-up and normal form: the grid $P\times Q$ inside $H=\{\lvert x_A\rvert,\lvert x_B\rvert\text{ odd}\}$; define $g(r)$ (0/1: max edges of a bipartite graph of rank $\le r$; weighted: max grid support). Note $g(r)\ge4r$ and state the sharp conjecture $g(r)=4r$ ($\Leftrightarrow c^{\ast\ast}=1/4$).
2. Small ranks: $g(1)=4$, $g(2)=8$ (weighted too); $g(3)$.
3. Bipartite slack lemma: a quadric level set on a flat inside $H$ has $e\le8+2j$ (the non-bipartite analogue is $e\le12+3j$). So sieves cannot beat efficiency 4 on the grid, and the "sieve + corrections" class is capped at 4 unless junk dies at $<\tfrac12$ term per point.
4. Slice charging: rows and columns give $\sum_lR_l\ge a\lceil b/2\rceil$; locate exactly which terms break the naive charge, and what they must pay (junk slices at $e_i+e_{i'}+e_{i''}$).
5. Obstruction or partial theorem; summary.

## Log

### Entry 1. Set-up, normal form, and the sharp conjecture

**Grid.** Qubits $A=[a]$, $B=[b]$; $T=\{e_i\oplus f_j\}$, $\mathbf 1_T=W_a\otimes W_b$. A 0/1 vector supported in $T$ is $\mathbf 1_E$ for a bipartite graph $E\subseteq K_{a,b}$. Define
$$g(r)=\max\{\lvert E\rvert:\ E\ \text{bipartite},\ \chi(\mathbf 1_E)\le r\},\qquad g_w(r)=\max\{\lvert\mathrm{supp}\,\psi\rvert:\ \mathrm{supp}\,\psi\subseteq T,\ \chi(\psi)\le r\}.$$
Then $g\le g_w$, and $\gamma(a,b)\ge ab/C$ for all $a,b$ iff $g(r)\le Cr$ up to constants. (For $\Leftarrow$ take $E=K_{a,b}$; for $\Rightarrow$ pack $K_{N,N}$ with copies of $E$ by a Rödl-nibble near-packing and pay the $o(N^2)$ leftover edges at $\tfrac12$ each; **Sketch**, the standard tiling argument.)

**Normal form (Proved).** Let $H=\{\lvert x_A\rvert\text{ odd},\ \lvert x_B\rvert\text{ odd}\}$, a codimension-2 flat containing $T$ but not $0$. Restricting any decomposition of a vector supported in $T$ to $H$ keeps it a decomposition with no more terms. So **all supports may be assumed to lie in $H$**, and points of $H\setminus T$ are "junk". The CNOT change of coordinates maps $T$ to $P\times Q$ with $P$, $Q$ affine bases of $\mathbb F_2^{a-1}$, $\mathbb F_2^{b-1}$ (the $g_{a-1}\otimes g_{b-1}$ picture).

**Signs are free (Proved).** $CZ$ between qubit $i\in A$ and qubit $j\in B$ multiplies by $(-1)^{x_iy_j}$, which at grid points is $-1$ exactly at $(e_i,f_j)$. $S_i$ multiplies row $i$ by $i$. So every weighting $w_{ij}=\pm i^{\rho_i+\kappa_j}$ of $T$ is Clifford-equivalent to $\mathbf 1_T$, and more generally $\chi(\mathbf 1_E)$ depends only on the graph.

**Lower examples.** $g(r)\ge4r$: $K_{2,2r}$ ($\chi=r$), $rC_4$, $K_{4,4}$ at $r=4$. The known values: $\gamma(3,3)=3$ (9 points), $\gamma(3,4)=\gamma(4,4)=4$ (12, 16), $\gamma(5,5)\le8$ (25), $\chi(C_{2k})=k-1$ ($2k$ points), trees $\lceil m/2\rceil$. All satisfy $\lvert E\rvert\le4\chi$.

**Conjecture 1.1 (bipartite efficiency 4).** $g(r)=4r$, i.e. $\chi(\mathbf 1_E)\ge\lvert E\rvert/4$ for every bipartite graph $E$. Equivalently $c^{\ast\ast}=1/4$, which would give $c^\ast\ge1/16$ and pin $\chi(D^n_2)$ between $n^2/16$ and $n^2/12$ asymptotically.

**Grid-point counts in a flat (from `prop:P2`).** A $d$-flat $F\subseteq H$ meets $T$ in rectangles $I_c\times J_c$ with disjoint row sets and disjoint column sets, and $\sum_c(\lvert I_c\rvert+\lvert J_c\rvert-1)\le d+1$. Hence $\lvert F\cap T\rvert\le M_b(d)=\lfloor(d+2)^2/4\rfloor=1,2,4,6,9,12,16,20,25$ for $d=0..8$. Uniqueness at the top for $d\le5$: $d=2$ gives a $2\times2$ block ($C_4$); $d=3$ gives $2\times3$; $d=4$ gives $3\times3$; $d=5$ gives $3\times4$. (Two rectangles cost an extra $-1$ each: at $d=5$ the best is $2\times2\sqcup2\times2=8$; one rectangle $p\times q$ needs $p+q\le d+2$.) At $d=5$, $\ge11$ grid points forces the $3\times4$ hull $V_{\rm odd}(P)\times V_{\rm odd}(Q)$, $\lvert P\rvert=3$, $\lvert Q\rvert=4$.

The point of stating it sharply: on the grid the *trivial* support-honest decomposition ($C_4$ terms) already achieves the conjectured optimum 4. In general graphs, by contrast, the optimum 6 is reached only by sieves. Entry 3 shows that sieves do not help on the grid.

### Entry 2. $g_w(1)=4$ and $g_w(2)=8$ (Proved)

*Rank 1.* The support is a flat inside $T$. By the count above, $d\le2$ and it is a $C_4$: $\le4$.

*Rank 2*, $\psi=c_1s_1+c_2s_2$, $N=\lvert\mathrm{supp}\,\psi\rvert$, supports $A_1,A_2\subseteq H$, $B=A_1\cap A_2$.
- **Common support $A$, $d=\dim A$.** The ratio $\rho=s_2/s_1$ has $\rho^2$ an affine character (S1 of `05`). The zero set $Z=\{\rho=-c_1/c_2\}$ is either a quadric level set of $A$, or a level set inside a hyperplane-coset $A'\subsetneq A$.
  - In the second case $A\setminus A'$ is a $(d-1)$-flat inside $T$, so $d\le3$ and $N\le M_b(3)=6$.
  - In the first case $\mathrm{supp}\,\psi$ is the complementary level set, which lies inside $A\cap T$:
    - $d\le3$: $N\le6$.
    - $d=4$: level sets are even and $\le M_b(4)=9$, so $N\le8$.
    - $d=5$: non-flat level sets have $\ge12$ points and $M_b(5)=12$, so $N=12$ forces $\mathrm{supp}\,\psi=K_{3,4}$ exactly, a quadric level set. Then $\chi(\mathbf 1_{K_{3,4}})\le2$, contradicting $\gamma(3,4)\ge\lfloor2/2\rfloor+\lfloor3/2\rfloor+1=3$.
    - $d\ge6$: non-flat level sets have $\ge24>M_b(6)=16$ points, and flat ones would be flats of dimension $\ge4$ inside $T$.
- **Distinct supports.**
  - $B=\emptyset$: both supports are flats inside $T$, so $N\le8$.
  - $A_2\subsetneq A_1$: $A_1\setminus A_2$ contains a $(d_1-1)$-flat inside $T$, so $d_1\le3$ and $N\le6$.
  - Otherwise each $A_l\setminus B$ contains a $(d_l-1)$-flat inside $T$, so $d_1,d_2\le3$. Every junk point of $A_l$ must lie in $B$, where the two terms cancel. A 3-flat has $\le6$ grid points, with 6 only for a $K_{2,3}$-hull, whose two junk points $\{xT',yT'\}$ determine it (`05` Prop 2.1).
    - If $\lvert A_1\cap T\rvert=6$, then $B$ contains that junk pair. If $B$ is that line, $A_2\setminus B\subseteq T$ has $2^{d_2}-2$ points, so $d_2\le2$ gives $N\le6+2$, and $d_2=3$ makes $A_2$ a $K_{2,3}$-hull with the same junk pair, so $A_2=A_1$. If $B$ is a plane, it has exactly 2 grid points; $A_2\setminus B$ is 4 grid points, so $A_2$ again has 6 grid points and the same junk pair, so $A_2=A_1$. ✗
    - If both have $\le5$ grid points and $d_1=d_2=3$, then each has $\ge3$ junk points in $B$, so $B$ is a plane with $\le1$ grid point, $A_l=B\sqcup(B+v_l)$, and $B+v_l$ is a $C_4$ parallel to $B$. The directions of a $C_4$ $\{x,y\}\times\{c,d\}$ are $\{xy,cd,xycd\}$, and those determine $\{x,y\},\{c,d\}$ and hence the $C_4$. So $B+v_1=B+v_2$ and $A_1=A_2$. ✗
    - Remaining: some $d_2\le2$, and $A_1$ has $\le5$ grid points (or $d_1\le2$). Then $N\le\lvert A_1\cap T\rvert+\lvert A_2\setminus B\rvert\le5+(4-1)=8$. Hence $N\le8$ in all cases.

$g_w(2)=8$ is attained by $K_{2,4}$ (balanced quadric, `05` Rem 2.2) and by $2C_4$. $\square$

### Entry 3. Bipartite slack lemma: sieves have $e\le8+2j$ (Proved)

**Lemma 3.1.** Let $F\subseteq H$ be a $d$-flat and $L$ a level set of a quadratic on $F$ (possibly a flat), with $e=\lvert L\cap T\rvert$ grid points and $j=\lvert L\rvert-e$ junk points. Then $3e\le8+2\lvert L\rvert$, i.e. $e\le8+2j$. Equality holds iff $e=\lvert L\rvert=8$ ($K_{2,4}$, a balanced quadric in dimension 4).

*Proof (case table).* Inputs: $e\le\min(\lvert L\rvert,M_b(d))$. Level-set sizes on a $d$-flat are $2^d$, $2^{d-1}$, and $2^{d-1}\pm2^{d-1-h}$ ($1\le h\le d/2$); those of size $<3\cdot2^{d-3}$ are flats.
- *$L$ a $k$-flat:* $e\le M_b(k)$, and $3M_b(k)\le8+2^{k+1}$ for all $k$ ($3,6,12,18,27,36,48\le10,12,16,24,40,72,136$).
- *$d\le3$:* $\lvert L\rvert\le8$ and $e\le\lvert L\rvert$, so $3e\le8+2\lvert L\rvert$ iff $\lvert L\rvert\le8$; equality would need $\lvert L\rvert=e=8$, which is impossible in dimension 3 ($M_b(3)=6$).
- *$d=4$*, sizes $6,8,10,12$:
  - $\lvert L\rvert=6$: $18\le20$.
  - $\lvert L\rvert=8$: $3e\le24$, with equality iff $e=8$. Eight grid points in a 4-flat is $K_{2,4}$, or $K_{3,3}-e$, which has rank 3 (`09`), so it is not a level set.
  - $\lvert L\rvert=10$: $e\le9$, $27\le28$.
  - $\lvert L\rvert=12$: $27\le32$.
- *$d=5$*, sizes $12,16,20,24$ and $M_b=12$:
  - $\lvert L\rvert\ge16$: $36\le40$.
  - $\lvert L\rvert=12$: we need $e\le10$. If $e\ge11$, then $F$ is the $3\times4$ hull $V_{\rm odd}(P)\times V_{\rm odd}(Q)$. $e=12$ means $L=K_{3,4}$, whose rank would then be $\le2<\gamma(3,4)$. ✗ $e=11$ means $L=K_{3,4}\setminus\{(e_1,f_1)\}\cup\{z\}$, with $\mathbf 1_L$ of degree $\le2$ on $F$. On each 3-flat $\{u\}\times V_{\rm odd}(Q)$ the restriction lies in $\mathrm{RM}(2,3)$, the even-weight code. So:
    - $u=e_2,e_3$ carry 4 grid points, so $z$ is not there;
    - $u=e_1$ carries 3, so $z=(e_1,v)$ with $\lvert v\rvert=3$;
    - on the 3-flat $\{e_1,e_2\}\times\{f_1,f_2,f_3,f_1{+}f_2{+}f_3\}$ the grid points of $L$ are 5, so $z=(e_1,f_1{+}f_2{+}f_3)$;
    - the same with $f_4$ in place of $f_3$ gives $z=(e_1,f_1{+}f_2{+}f_4)$.
    Contradiction. ✗
- *$d=6$:* non-flat sizes $\ge24$ and $M_b=16$: $48\le56$.
- *$d\ge7$:* $3\lfloor(d+2)^2/4\rfloor\le8+6\cdot2^{d-3}$ ($60\le104$ at $d=7$, and the gap grows). $\square$

**Consequence (Proved, as a reduction).** Following route 4's Theorem 11.1 verbatim, let a tile be written as edge-disjoint sieve pairs (each giving $\mathbf 1_{L_i}$) plus a correction $\mathbf 1_{F}-g$ ($F$ fresh edges, $g$ the junk with multiplicity). Then
$$\mathrm{eff}>4\iff4\,\chi(\mathbf 1_F-g)<\lvert F\rvert+\sum_i(e_i-8),\qquad e_i-8\le2j_i .$$
With no fresh edges, **junk must die at under $\tfrac14$ term per point**, where general graphs only need $\tfrac12$. The sieves with positive surplus $e_i-8$ are few:
- the $K_{3,3}$ sieve, $e=9$, $j=1$ (Entry 4);
- $d=5$ with $\lvert L\rvert=12$: $e\le10$, $j\ge2$;
- $d=5$ with $\lvert L\rvert=16$: $e\le12$, $j\ge4$;
- $d=6$: $e\le16$, $j\ge8$.

Each has surplus/junk $\le1$. So the break-even junk cost is exactly $\tfrac14$, which a *plane* of four junk points achieves. Beating 4 needs junk on 3-flats or better.

### Entry 4. The $K_{3,3}$ block recursion: $\gamma(3s,3t)\le2st+\gamma(s,t)$ (Proved); it refutes $\gamma(3,b)=b$

**4.1 The $K_{3,3}$ sieve.** For triples $U\subseteq A$, $V\subseteq B$ put $F_{U,V}=V_{\rm odd}(U)\times V_{\rm odd}(V)$ (other coordinates $0$). This is a 4-flat: $V_{\rm odd}(U)=\{e_1,e_2,e_3,1_U\}$ is a plane, since the four points sum to $0$. On $V_{\rm odd}(U)$ the function $x_{u_1}x_{u_2}$ is $1$ exactly at $1_U$ (at $e_1,e_2,e_3$ one factor vanishes). Hence
$$\sigma_{U,V}:=\tfrac12\mathbf 1_{F}+\tfrac12(-1)^{x_{u_1}x_{u_2}+y_{v_1}y_{v_2}}\mathbf 1_{F}=\mathbf 1_{K_{3,3}(U,V)}+\delta_{1_U\oplus1_V}.$$
Check: the bracket is $\mathbf 1[a+b=0]$ with $a=[u=1_U]$, $b=[v=1_V]$. $(a,b)=(0,0)$ gives the 9 edges, $(1,1)$ the junk point, and $(0,1),(1,0)$ give $0$. ✓ This is the rank-3 identity for $\gamma(3,3)$, once the junk point is subtracted.

**Theorem 4.2.** Partition $A$ into triples $U_1,\dots,U_s$ and $B$ into triples $V_1,\dots,V_t$. Then
$$\mathbf 1_{K_{3s,3t}}=\sum_{p,q}\sigma_{U_p,V_q}-\sum_{p,q}\delta_{1_{U_p}\oplus1_{V_q}},\qquad\text{so}\qquad\gamma(3s,3t)\le2st+\gamma(s,t).$$
*Proof.* The supports $F_{U_p,V_q}$ are pairwise disjoint: for $p\ne p'$ an odd-weight vector cannot be supported in both $U_p$ and $U_{p'}$, and the same holds on the $B$ side. So the sieves add up to all edges plus the $st$ junk points. The junk vector is $L_*(W_s\otimes W_t)$ for the injective linear map $L:e_p\mapsto1_{U_p}$, $f_q\mapsto1_{V_q}$. Extending $L$ to a linear bijection (a CNOT circuit), applied after appending $\lvert0\rangle$'s, shows $\chi(L_*\psi)=\chi(\psi)$. $\square$

**Values.**
- $\gamma(3,3)\le3$ (exact).
- $\gamma(6,6)\le8+\gamma(2,2)=9$ (equals pairing and $\lceil36/4\rceil$).
- $\gamma(3,6)\le4+\gamma(1,2)=5$.
- $\gamma(9,9)\le18+\gamma(3,3)=21$ (pairing gives 25; $\lceil81/4\rceil=21$).
- $\gamma(27,27)\le162+21=183$ (vs $729/4=182.25$).
- In general $\gamma(3^k,3^k)\le(9^k+3)/4$, by induction: $2\cdot9^{k-1}+(9^{k-1}+3)/4=(9^k+3)/4$.

**Corollary 4.3 (False: Conjecture 6.3 of `03`, "$\gamma(3,b)=b$").** $\gamma(3,6)\le5$. Explicitly, $K_{3,6}$ is two $K_{3,3}$ sieves (4 terms) plus the line $-\delta_{1_U\oplus1_{V_1}}-\delta_{1_U\oplus1_{V_2}}$ (two points, constant amplitude: 1 term). More generally $\gamma(3,3t)\le2t+\lceil t/2\rceil$, so $\gamma(3,b)\le\tfrac56b+O(1)$. (For $b\le5$ the trick gives nothing: $\gamma(3,5)\le5$ still. The junk point of a $K_{3,3}$ sieve lies on a plane with three edges only if those edges form a perfect matching of that $K_{3,3}$, which is already used.) **This should go to route 20 at once.** The lower bound $\gamma(3,6)\ge\lceil18/4\rceil=5$ would follow from Conjecture 1.1, so conjecturally $\gamma(3,6)=5$.

**Reading.** This is route 4's junk-pairing trick transplanted to the grid. It is also self-similar: the junk of a product arrangement of $K_{3,3}$ blocks is again a grid. The recursion $\gamma(3m,3m)\le2m^2+\gamma(m,m)$ has its fixed point at exactly $c=1/4$ ($9c=2+c$). So the only sub-pairing mechanism found on the grid converges to efficiency 4 from below and never passes it. This is the strongest evidence yet for Conjecture 1.1, and it also shows that $\lceil ab/4\rceil$ is attained at $(3,3),(3,6),(6,6),(9,9),(4,4),(2,2t)$.

### Entry 5. Product decompositions, and the shape of a counterexample

**Observation.** Every good grid decomposition known uses **product terms** $\phi_l\otimes\psi_l$ (a stabilizer state on $A$ tensor one on $B$):
- the $C_4$'s are line $\otimes$ line;
- $\tfrac14(1+\sigma)\otimes(1+\sigma)$ for $K_{4,4}$;
- both $K_{3,3}$ sieve terms;
- the junk terms of Theorem 4.2 (for example the plane $\{1_{U_1},1_{U_2}\}\times\{1_{V_1},1_{V_2}\}$).

**Lemma 5.1 (Proved).** Let $\mathbf 1_T=\sum_{l\le r}\phi_l\otimes\psi_l$ with stabilizer factors. If the distinct $B$-factors (up to scalars) are linearly independent, then $r\ge\lceil a/2\rceil\lceil b/2\rceil$.
*Proof.* Group the terms by $B$-factor: $w_a\otimes w_b=\sum_\psi u_\psi\otimes\psi$, where $u_\psi$ is a sum of $n_\psi$ stabilizer states. Independence of the $\psi$ forces $u_\psi=\lambda_\psi w_a$ with $w_b=\sum\lambda_\psi\psi$. So at least $\chi(W_b)$ of the $\lambda_\psi$ are nonzero, and each such $u_\psi$ has $n_\psi\ge\chi(W_a)$. $\square$

More generally, fix a basis $\Psi_0$ of the span of the $B$-factors. Let $N_{\rm out}$ be the number of terms whose $B$-factor lies outside $\Psi_0$. Expanding in $\Psi_0$, the same argument gives $r\ge\lceil b/2\rceil(\lceil a/2\rceil-N_{\rm out})+N_{\rm out}$. So a product decomposition beating pairing by a constant factor needs $\Omega(a)$ terms with *redundant* $B$-factors, and symmetrically on the $A$ side. In the constructions the redundancy is exactly the sieve relation $\mathbf 1_{O}-(-1)^{y_1y_2}\mathbf 1_{O}=2\delta_{1_V}$ on $O=V_{\rm odd}(V)$: two $B$-factors and their junk point are dependent.

**What a counterexample to Conjecture 1.1 must look like** (collecting the proved constraints):
1. Not support-honest: terms inside $T$ are $C_4$'s, so honest decompositions have $\mathrm{eff}\le4$ (`prop:P2`).
2. Small joint invariance, $\dim W=O(\log r)$ (`prop:P2`).
3. Not "sieves + cheap corrections". Every sieve satisfies $e\le8+2j$, with equality only for $K_{2,4}$ (Lemma 3.1). So edge-disjoint sieves need their total junk killed at **$<\tfrac14$ term per point** (Entry 3), strictly below the plane rate.
4. For the one positive-surplus block with a single junk point, $K_{3,3}$, product arrangements give junk $\cong$ a smaller grid (Theorem 4.2). Beating $\tfrac14$ there is the original problem again: self-similar with fixed point exactly $1/4$.
5. If all terms are products, $\Omega(a)$ of them must carry redundant factors (Lemma 5.1).

**Proposed charging scheme, and the gap (Sketch).** Charge each grid point to the terms covering it, and charge each junk point of a sieve to the term that kills it. Lemma 3.1 says a sieve pair pays for its $e$ edges with at most $8+2j$, i.e. "$\le4$ per term" after junk is paid at $\tfrac14$ per point. What is missing is a lower bound on the cost of killing junk, $\chi(\sum_{c\le t}\delta_{J_c})\ge t/4$, for the junk sets that edge-disjoint sieve families can produce. For $K_{3,3}$ blocks that is a grid statement one level up, in the "$(3,3)$-layer" $\{1_U\oplus1_V\}$. I checked by hand that the natural 3-flat arrangements of eight $K_{3,3}$ junk points are impossible, for three reasons:
- If the $A$-side triples take $\le2$ values, a fibre needs four pairwise disjoint $B$-triples with zero sum.
- If they take 4 values with 2-point fibres, every $B$-triple lies in one 6-set, and complementary pairs cannot be disjoint from each other.
- The "transversal cube" $U_c=\{(k,c_k)\}$ forces $\phi_{\rm lin}(e_k)=111$ for all $k$.

So no single junk term covers 8 junk points in these families (Sketch; not a complete classification).

**Rank 3 (Sketch).** With all supports in $H$:
- common support gives $\le M_b(5)=12$ (pieces of dimension $\ge5$ carry no grid level sets, by Entry 2);
- the type-C analogue with $\lvert T_L\rvert=16$ would give $\chi(K_{3,4})\le3$, which is excluded;
- the $\lvert T_L\rvert=12$ sub-cases are not finished.

**Conjecture 5.2:** $g(3)=12$.

## Summary

**Proved.**
1. **Normal form** (Entry 1). All supports can be taken inside $H=\{\lvert x_A\rvert,\lvert x_B\rvert\text{ odd}\}$. Every $\pm i^{\rho_i+\kappa_j}$ weighting of the grid is Clifford-equivalent to $\mathbf 1_T$ (via $CZ$ and $S$ gates). A $d$-flat holds $\le M_b(d)=\lfloor(d+2)^2/4\rfloor$ grid points, and the extremal shapes are unique for $d\le5$.
2. **$g_w(1)=4$ and $g_w(2)=8$**, weighted (Entry 2).
3. **Bipartite slack lemma** (Lemma 3.1). Every quadric level set on a flat in $H$ has $e\le8+2j$, with equality only for $K_{2,4}$; the $K_{3,4}$-minus-an-edge-plus-junk level set is excluded by an $\mathrm{RM}(2,3)$ parity argument. Consequence: in the class "edge-disjoint sieves + correction", beating efficiency 4 requires killing junk at **$<\tfrac14$ term per point**. For general graphs the threshold is $\tfrac12$.
4. **$K_{3,3}$ block recursion** (Thm 4.2). $\gamma(3s,3t)\le2st+\gamma(s,t)$, because the junk of a product arrangement of $K_{3,3}$ sieves is a Clifford copy of $W_s\otimes W_t$. New values: $\gamma(3,6)\le5$, $\gamma(6,6)\le9$, $\gamma(9,9)\le21$ (pairing gives 25), and $\gamma(3^k,3^k)\le(9^k+3)/4$. The recursion's fixed point is exactly $c=1/4$.
5. **Route 3's Conjecture 6.3 ($\gamma(3,b)=b$) is FALSE at $b=6$.** $\gamma(3,6)\le5$ (two $K_{3,3}$ sieves plus one junk line), and $\gamma(3,b)\le\tfrac56b+O(1)$.
6. **Lemma 5.1.** A product-term decomposition whose $B$-factors are linearly independent has $\ge\lceil a/2\rceil\lceil b/2\rceil$ terms. More generally $r\ge\lceil b/2\rceil(\lceil a/2\rceil-N_{\rm out})+N_{\rm out}$. So sub-pairing product decompositions need $\Omega(a)$ redundant factors; the sieve relation provides them.

**Conjecture 1.1:** $g(r)=4r$, i.e. every bipartite graph has $\chi\ge\lvert E\rvert/4$; equivalently $c^{\ast\ast}=1/4$, which would give $c^\ast\ge1/16$. The evidence:
- every exact value is consistent with it;
- $\lceil ab/4\rceil$ is attained at $(2,2t),(3,3),(4,4),(3,6),(6,6),(9,9)$;
- sieves provably cannot beat 4 without sub-$\tfrac14$ junk killing;
- the only sub-pairing mechanism found is self-similar with its fixed point exactly at $1/4$.

**Not achieved.** A charging argument for all decompositions. The gap is precise (Entry 5): a lower bound $\chi(\text{junk})\ge t/4$ for the junk sets of edge-disjoint sieve families. For $K_{3,3}$ blocks this is the grid problem one layer up, so any proof must be self-similar or genuinely global. $g(3)=12$ is Sketch only.

**Most promising next step.** Prove Conjecture 1.1 inside the *product class* (all terms $\phi_l\otimes\psi_l$), which contains every known good decomposition. This is a "stabilizer tensor rank" question for $w_a\otimes w_b$. Lemma 5.1 reduces it to controlling linear dependencies among stabilizer states, and those look classifiable for $W$-type targets using the $W_4$/$W_5$/$W_6$ decomposition lists.

---

# Part 2: the product class (coordinator follow-up)

### Entry 6. Reformulation and the one-sided contraction bound

A product decomposition is $w_a\otimes w_b=\sum_{l\le r}c_l\,\phi_l\otimes\psi_l$ with stabilizer factors. It can be restricted to $H=H_A\times H_B$ and stays product, so the $A$-space is functions on $V_{\rm odd}(a)\cong\mathbb F_2^{a-1}$ with $w_a=g_{a-1}$. Let $\Phi,\Psi$ be the distinct factors, $u_\phi:=\sum_{l:\phi_l=\phi}c_l\psi_l$, and $n_\phi$ the number of such terms, so $r=\sum_\phi n_\phi\ge\sum_\phi\chi(u_\phi)$.

**6.1 (matrix form).** With $M_A,M_B$ the matrices whose columns are the factors, the coefficient matrix $C$ (support $=$ the $r$ terms) satisfies $M_ACM_B^T=w_aw_b^T$. So $C\in xy^T+K_A\otimes\mathbb C^\Psi+\mathbb C^\Phi\otimes K_B$, where $K_A,K_B$ are the dependency spaces among the factors, and $r=\min\mathrm{nnz}(C)$. Independent factors ($K_A=0$ or $K_B=0$) give pairing (Lemma 5.1).

**Lemma 6.2 (contraction with arbitrary functionals; Proved).** For any linear functional $\lambda$ on the $A$-space with $\lambda(w_a)\ne0$:
$$\lambda(w_a)\,w_b=\sum_\phi\lambda(\phi)u_\phi,\qquad\text{so}\qquad\sum_{\phi:\ \lambda(\phi)\ne0}\chi(u_\phi)\ \ge\ \lceil b/2\rceil .$$
For product terms $\lambda$ need not be a stabilizer functional, since $(\lambda\otimes I)(\phi\otimes\psi)=\lambda(\phi)\psi$ is always a multiple of a stabilizer state. Averaging over any distribution $\mathcal D$ on such $\lambda$ gives
$$r\ \ge\ \frac{\lceil b/2\rceil}{q(\mathcal D)},\qquad q(\mathcal D):=\max_{\phi\ \text{stabilizer}}\Pr_{\lambda\sim\mathcal D}[\lambda(\phi)\ne0].$$
Let $q_a:=\inf_{\mathcal D}q(\mathcal D)$.

**Proposition 6.3 ($a=3$; Proved).** $q_3\le11/14$. Hence every product decomposition of $W_3\otimes W_b$ has $r\ge\tfrac{14}{11}\lceil b/2\rceil\approx0.636\,b$. The general bound is $\lfloor(b-1)/2\rfloor+2\approx b/2$; the construction gives $\tfrac56b$, and Conjecture 1.1 predicts $\tfrac34b$.

*Proof.* The $A$-space is $\mathbb C^4$ on the plane $\{p_0,e_1,e_2,e_3\}$, where $p_0=1_U$ is the junk point and $w=(0,1,1,1)$. There are 60 stabilizer rays: 4 points, 24 line states, and 32 full-support states $f$ with $f(p_0)=1$, $f(e_i)\in U$ and $\prod f\in\{\pm1\}$.
- *Each stabilizer $g$ has exactly 15 stabilizer rays orthogonal to it.* By the 2-design identities $\sum_h\lvert\langle g,h\rangle\rvert^2=60/4=15$ and $\sum_h\lvert\langle g,h\rangle\rvert^4=60\cdot2/20=6$, with overlaps$^2\in\{1,\tfrac12,\tfrac14,0\}$, we get $n_{1/2}=12$, $n_{1/4}=32$, $n_0=15$. Check at $g=\delta_{p_0}$: the 3 points $e_i$ and $3\times4$ line states on $\{e_i,e_j\}$. ✓
- Take $\lambda=\langle g,\cdot\rangle$ with $g$ uniform over the stabilizer rays with $\langle g,w\rangle\ne0$. The excluded $g$ are $\delta_{p_0}$ and the three lines $\delta_{e_i}-\delta_{e_j}$ (three units never sum to $0$, so no full-support $g$ is excluded). That leaves 56.
- A ray $\phi$ orthogonal to all four excluded $g$ would be $\propto w$, which is impossible. So $\phi$ is orthogonal to $\ge15-3=12$ allowed $g$, and $\Pr[\lambda(\phi)\ne0]\le44/56=11/14$. Equality holds for $\phi=(1,\pm1,\pm1,\pm1)$ with equal signs on the $e_i$. $\square$

**Proposition 6.4 (barrier for one-sided contraction; Proved).** For every $a$, $q_a\ge\frac{d+1}{2d}>\tfrac12$ with $d=2^{a-1}$. By minimax, $q_a\ge\min_\lambda\Pr_{\phi\ \text{uniform}}[\lambda(\phi)\ne0]$. For unit $\lambda$ the stabilizer 2-design gives $\mathbb E\lvert\lambda(\phi)\rvert^2=1/d$ and $\mathbb E\lvert\lambda(\phi)\rvert^4=2/(d(d+1))$, and Paley–Zygmund gives the bound. So Lemma 6.2 can never prove more than $r\ge\tfrac{2d}{d+1}\lceil b/2\rceil<b+1$: **it is linear in $b$ and independent of $a$**. For $a=3$ the method is capped at $\tfrac85\lceil b/2\rceil$ unconditionally, and at $\tfrac43\lceil b/2\rceil$ if 15 is the maximum number of stabilizer rays in a hyperplane of $\mathbb C^4$. (The hyperplanes $g^\perp$ and $(1,1,1,1)^\perp$ both hold exactly 15: $(1,1,1,1)^\perp$ contains 6 line states and 9 full ones. I did not prove 15 is the maximum.)

### Entry 7. Redundancy against terms, the potential, and non-product terms

**7.1 How much redundancy buys (Proved + observed).**
- Lemma 5.1, refined: $r\ge\lceil b/2\rceil(\lceil a/2\rceil-N_{\rm out})+N_{\rm out}$ for any basis $\Psi_0$ of the $B$-factors, and symmetrically. One redundant term can save at most $\lceil b/2\rceil-1$ terms. That is the only quantitative trade-off I can prove, and it is far from tight.
- In the constructions, redundancy is large but buys almost nothing. In $K_{3s,3t}$ via Theorem 4.2 with the junk grid paired:
  - the $A$-factors are $\mathbf 1_{O(U_p)}$, $\sigma_{U_p}$ and $s/2$ junk lines $\delta_{1_{U_p}}+\delta_{1_{U_{p'}}}$;
  - the junk lines lie in the span, since $\delta_{1_U}=\tfrac12(\mathbf 1_O-\sigma_U)$, so $D_A=2s$ and the redundancy is $\rho_A=\lvert\Phi\rvert-D_A=s/2$; likewise $\rho_B=t/2$;
  - yet $r=2st+st/4=\tfrac94st$, which equals pairing $\lceil3s/2\rceil\lceil3t/2\rceil$ for even $s,t$.

  The saving over pairing is a ceiling effect only: 1 at $(3,3)$, 4 at $(9,9)$, and $O(a+b)$ in general. **Conjecture 7.1 (product class):** $\gamma_\otimes(a,b)\ge\lceil a/2\rceil\lceil b/2\rceil-O(a+b)$, where $\gamma_\otimes(a,b)$ is the least $r$ over product decompositions of $W_a\otimes W_b$. It is stronger than Conjecture 1.1 restricted to the class, and it is what every example does.
- **The exact potential.** Give each grid point weight $\tfrac14$, and each junk point that is later killed by terms of a "next-layer" grid (as in Theorem 4.2) weight $\tfrac14$ as a grid point of that layer. Then every term of every construction above carries at most $1$ unit:
  - a $C_4$ carries $4\times\tfrac14$;
  - a $K_{3,3}$ sieve pair carries $9\times\tfrac14$ and hands one $\tfrac14$ to the next layer, so $2$ terms carry $2$ units;
  - $\tfrac14(1+\sigma)\otimes(1+\sigma)$ carries 4 units on 4 terms.

  The recursion's fixed point $9c=2+c$ says exactly that this layered charge is conserved. **A proof of Conjecture 1.1 in the product class would be a proof that this layered charge is $\le1$ per term for every product decomposition.** I could not construct the layering for an arbitrary decomposition. The obstacle is that $K_A\otimes K_B$ need not come from nested sieves.

**7.2 What survives for non-product terms (Proved).**
- Lemma 6.2 with $\lambda=\langle g\rvert$ for a *stabilizer* $g$ applies to every decomposition, by Lemma `lem:costfree`. The only change is the survival probability of a term $s$. We have $(\langle g\rvert\otimes I)s=0$ iff $g$ is orthogonal to the $A$-range of $s$, which is a stabilizer code of dimension $2^k$ where $2^k$ is the Schmidt rank across $A\vert B$.
- For $a=3$ (2-qubit $A$-space, $g$ uniform over the 56 allowed rays):
  - Schmidt rank 1 (product): survival $\le11/14$.
  - Schmidt rank 2: the $A$-range is a 2-dimensional code, orthogonal to exactly the 6 stabilizer rays of the complementary code, so survival $\le1-2/56$ (at least 2 of the 6 are allowed, by the same "$\propto w$" argument).
  - Schmidt rank 4 (maximally entangled): survival 1.
- Hence for *every* decomposition of $W_3\otimes W_b$:
  $$r\ \ge\ \lceil b/2\rceil+\tfrac3{14}N_1+\tfrac1{28}N_2,$$
  with $N_k$ the number of terms of Schmidt rank $2^{k-1}$. So a decomposition that beats the product-class bound must consist mostly of **maximally entangled terms**.
- This matches route 3: in the $\gamma(3,4)$ exclusion, rank-3 decompositions were forced to have maximally entangled terms. The two classes, product and maximally entangled, are the extremes, and Prop 6.4 caps any one-sided contraction for both.

**Reading.** Contracting one side, even with non-stabilizer functionals, which only the product class permits, is a 2-design-capped mechanism. A quadratic product-class bound must use *bilinear* information, i.e. the dependency structure $K_A\otimes K_B$ of 6.1 on both sides at once.

---

# Part 3: $\gamma(3,b)$ for all decompositions (building on `20-gamma.md`)

Coordinates as in route 20 §4: reduced $A$ is 2 qubits, $g_2=\mathbf 1_{\{00,10,01\}}$ (junk $11$), reduced $B$ is $g_{b-1}$ on $b-1$ qubits, and $\gamma(3,b)=\chi(g_2\otimes g_{b-1})$. For a term $X$ let $k(X)\in\{0,1,2\}$ be its Schmidt exponent across $A\vert B$ (route 20's notation). Route 20's Theorem 4.7 item 4 ("kill-disjointness") is the rank-4, $b=5$ case of the counting below.

### Entry 8. Correction of 7.2, and the reduction to maximally entangled terms (Proved)

**8.1.** The rays $g$ excluded in Prop 6.3 (those with $\langle g,g_2\rangle=0$) are $\delta_{11}$ and the three lines $\delta_x-\delta_{x'}$ ($x,x'$ grid). They span a 3-dimensional space. The three lines span the 2-dimensional space $\{$supported on the grid points, sum $0\}$, which contains only 3 stabilizer rays and so is not a code. A 2-dimensional stabilizer code on 2 qubits (an eigenspace of one Pauli) contains 6 rays, hence at most 2 excluded ones. So:
- a term with $k=0$ is annihilated by $\ge15-3=12$ of the 56 allowed $\langle g\rvert$;
- a term with $k=1$ is annihilated by $\ge6-2=4$ of them: its $A$-range is a 2-dim code, and $g$ kills it iff $g$ lies in the complementary code, which is 6 rays;
- a term with $k=2$ is annihilated by none.

Each $\langle g\rvert$ kills at most $r-\lceil b/2\rceil$ terms, because the survivors decompose $\langle g,g_2\rangle g_{b-1}$. Summing over the 56 allowed $g$:
$$12N_0+4N_1\ \le\ 56\,(r-\lceil b/2\rceil),\qquad\text{i.e.}\qquad r\ \ge\ \lceil b/2\rceil+\tfrac3{14}N_0+\tfrac1{14}N_1 .$$
(This corrects $\tfrac1{28}$ in 7.2 to $\tfrac1{14}$.)

**Corollary 8.2.** If $r\le(\tfrac12+\epsilon)b+O(1)$, then $N_0\le\tfrac{14}3\epsilon b+O(1)$ and $N_1\le14\epsilon b+O(1)$. So **every decomposition within $\epsilon b$ of the $W$-bound consists, up to $O(\epsilon b)$ terms, of maximally entangled terms ($k=2$).** A proof of $\gamma(3,b)\ge(\tfrac12+\delta)b$ therefore reduces to the maximally entangled class, with $O(\epsilon b)$ exceptional terms allowed.

### Entry 9. The maximally entangled class is a four-fold twisted $W_b$ decomposition (Proved)

**9.1 Structure.** Suppose $k(X)=2$. The reduced $A$-state is maximally mixed, so the four $A$-row slices $X(x,\cdot)$, $x\in\mathbb F_2^2$, are nonzero, pairwise orthogonal and of equal norm. The slices of a stabilizer state along a coordinate split are Pauli images of each other, so
$$X=\sum_{x\in\mathbb F_2^2}\lvert x\rangle\otimes\omega(x)\,P^{x}t,\qquad t:=X(00,\cdot),$$
where $x\mapsto P^x$ is (projectively) a homomorphism $\mathbb F_2^2\to$ Paulis on $B$ that is injective modulo $\pm\mathrm{Stab}(t)$ (orthogonality), and $\omega$ is a stabilizer phase on $\mathbb F_2^2$ with $\omega(00)\omega(11)=\pm\omega(10)\omega(01)$. The $B$-local stabilizer group of $X$ has rank $(b-1)-2=b-3$.

**9.2 Twisted form.** Reading the target $g_2\otimes g_{b-1}$ row by row, a decomposition into $k=2$ terms $X_l$ is the same as a decomposition $g_{b-1}=\sum_lt_l$ together with per-term Paulis $P_l,Q_l$ (the images of $10,01$) such that
$$\sum_l\alpha_lP_lt_l=g_{b-1},\qquad\sum_l\beta_lQ_lt_l=g_{b-1},\qquad\sum_l\gamma_lP_lQ_lt_l=0,$$
with $t_l,P_lt_l,Q_lt_l,P_lQ_lt_l$ pairwise orthogonal and $\gamma_l=\pm\alpha_l\beta_l$. The same statement holds with $O(\epsilon b)$ extra untwisted terms (Entry 8). This is the $W_b$-level analogue of the "twist" structure that closed type (d) in `14-W5-rank3.md` (Lemma 0.1/4.1): there, rigidity of the $W_5$ decompositions forced the twists to be trivial, which then contradicted a counting lemma.

**9.3 Why the class is expensive, heuristically (Sketch).**
- In the pairing decomposition of $g_{b-1}$, a line term $t=\delta_p+\delta_{p'}$ has only same-pair images orthogonal to it ($\delta_p-\delta_{p'}$, $\delta_p\pm i\delta_{p'}$) that are supported on grid points. Every other Pauli image leaves the grid and must cancel elsewhere.
- $\sum_l\alpha_lP_lt_l=g_{b-1}$ therefore cannot be met by twisting the pairing term by term. The decomposition must carry off-grid mass in rows $10,01,11$ that cancels jointly.
- Each such cancellation is a zero-sum among Pauli images. This is exactly what a $B$-local projection sees.

**9.4 The precise missing lemma.** Route 20 §2 shows that a single-kill chain gains slope above $\tfrac12$ exactly when its kills are **non-Bell** (merged column $\ne0$). A $k=2$ term has a $B$-local stabilizer group of rank $b-3$, so Lemma A$^+$ offers $2^{b-3}-1$ candidate kills per term. The merge types of route 20 Lemma 1.2 are (M), (X), (J):
> **Lemma MX (open).** If $X$ is a $k=2$ term of a decomposition of a weighted $K_{3,b}$, then its $B$-local stabilizer group contains an element whose merge is not Bell (type (M) with $\theta\not\equiv1$ on the forced rows, or type (X), or type (J) without rank loss).

Together with Entry 8 this would make almost every step of the chain non-Bell, hence $\gamma(3,b)\ge(\tfrac12+\delta)b$. What I can show: a Bell merge $\Pi_{-X_{f_j}X_{f_k}}$ with $\theta\equiv1$ on all three rows means that on columns $j,k$ the term looks like $\Psi^+_{jk}$ in every row. For a $k=2$ term, whose rows are four orthogonal Pauli images, this constrains only the $P_l,Q_l$ components on $\{f_j,f_k\}$. The rank $b-3$ of the $B$-local group leaves many other directions, but I could not show that one of them avoids all Bell patterns and all rank-losing junk (J).

## Summary 2

**Asked:** prove Conjecture 1.1 in the product class. **Not achieved.** What was obtained:

1. **Reformulation (6.1).** A product decomposition is a matrix $C$ with $M_ACM_B^T=w_aw_b^T$; the term count is $\mathrm{nnz}(C)$; the freedom is $K_A\otimes\mathbb C^\Psi+\mathbb C^\Phi\otimes K_B$ (dependencies among factors). Independent factors on either side give exactly the pairing bound (Lemma 5.1).
2. **Lemma 6.2 (Proved).** In the product class one may contract with *arbitrary* functionals: $r\ge\lceil b/2\rceil/q_a$. **Prop 6.3:** $q_3\le11/14$, so $\gamma_\otimes(3,b)\ge\tfrac{14}{11}\lceil b/2\rceil\approx0.64b$, improving the general $\approx b/2$ for this class. The construction gives $\tfrac56b$; the conjecture predicts $\tfrac34b$.
3. **Prop 6.4, barrier (Proved).** $q_a>\tfrac12$ for every $a$ (stabilizer 2-design plus Paley–Zygmund), so one-sided contraction never gives more than $b+1$: linear, and independent of $a$. A quadratic product-class bound must use the dependencies on both sides jointly.
4. **Redundancy.** The only provable trade-off is the one from Lemma 5.1. In all constructions the redundancy is large ($\rho_A\rho_B\asymp ab$) but the saving over pairing is only a ceiling effect, $O(a+b)$. **Conjecture 7.1:** $\gamma_\otimes(a,b)\ge\lceil a/2\rceil\lceil b/2\rceil-O(a+b)$.
5. **The exact potential (7.1).** Grid points count $\tfrac14$; junk handed down to a next-layer grid counts $\tfrac14$ there. Every term of every known construction carries $\le1$ unit, and the $9c=2+c$ fixed point is this conservation law. Proving "$\le1$ unit per term" in the product class is equivalent to the conjecture there; I could not define the layering for arbitrary dependency structures.
6. **Non-product terms (7.2, Proved for $a=3$).** For all decompositions, $\gamma(3,b)$-decompositions satisfy $r\ge\lceil b/2\rceil+\tfrac3{14}N_{\rm prod}+\tfrac1{28}N_{\rm Schmidt\,2}$. So any decomposition beating the product-class bound is dominated by terms maximally entangled across the cut, the regime of route 3's rank-3 exclusions.

**Next step.** Attack the maximally entangled extreme at $a=3$, where each term is a 2-qubit Bell-type coupling of $A$ into $B$: classify such terms modulo $B$-Paulis and bound how many grid columns one can serve. Combined with 7.2, that would give $\gamma(3,b)\ge cb$ with $c>1/2$ for all decompositions, the first slope above $1/2$ for a $W\otimes W$ family.

## Summary 3

**Asked:** $\gamma(3,b)\ge cb$ with $c>\tfrac12$ for all decompositions. **Not achieved.** Obtained:
1. **Sharpened 7.2 (Proved, Entry 8).** $r\ge\lceil b/2\rceil+\tfrac3{14}N_0+\tfrac1{14}N_1$, where $N_0$ counts terms of Schmidt rank 1 and $N_1$ of Schmidt rank 2. Hence **any decomposition within $\epsilon b$ of $b/2$ has all but $O(\epsilon b)$ terms maximally entangled across $A\vert B$** (Cor 8.2). This is the global version of route 20's kill-disjointness (its Thm 4.7 item 4).
2. **Maximally entangled class = four-fold twisted $W_b$ decomposition (Proved, Entry 9).** $g_{b-1}=\sum t_l=\sum\alpha_lP_lt_l=\sum\beta_lQ_lt_l$ and $0=\sum\gamma_lP_lQ_lt_l$, with each term's four twists pairwise orthogonal. This is the $W_b$-level form of the twist structure that closed type (d) at $n=7$.
3. **The one missing lemma (9.4, "Lemma MX").** Every maximally entangled term has a $B$-local stabilizer whose merge (route 20 Lemma 1.2) is non-Bell and loses no rank. With Entry 8 and route 20's §2 bookkeeping, it would give slope $>\tfrac12$. I could not prove it: the $B$-local group has rank $b-3$, but excluding Bell and rank-losing junk patterns for all its elements needs control of the twisted decomposition that I do not have.

**Recommendation.** Hand "Lemma MX" and the twisted form 9.2 to route 20 as a joint target. Route 20 already has the merge calculus (Lemmas 1.2–1.3) and the $b=5$ structure theorem (4.7). The case $b=5$ (is $\gamma(3,5)=5$?) is the first test: there Cor 8.2 is empty, but route 20's item 5 already bounds the number of product terms by 3.

---

# Part 4: Lemma MX at $b=5$ (towards $\gamma(3,5)\ge5$)

I re-read `20-gamma.md`; it is unchanged since Part 3. Its Thm 4.7 is used below, not redone. Notation: $\psi=g_2\otimes g$ with $g=g_4=\mathbf 1_S$ and $S=\{s_1,\dots,s_5\}\subset\mathbb F_2^4$ affinely independent. $A$-points are $x\in\mathbb F_2^2$, with junk row $11$. Suppose $\psi=\sum_{l\le4}X_l$; the aim is to exclude a term $X$ with $k(X)=2$.

**Remark (Lemma MX as stated is the wrong target at $b=5$).** Route 20 Thm 4.7 item 3 already shows that in a hypothetical 4-term decomposition **every** $B$-local stabilizer of every term gives a bad projection: type (Z$_{\le3}$) or (P$_1$). So the $B$-local form of Lemma MX at $b=5$ is equivalent to the whole exclusion and adds nothing to work with. Below, Lemma MX is widened to **all** stabilizers of a $k=2$ term, using Lemma A$^+$.

### Entry 10. All stabilizers of a $k=2$ term and what their projections leave (Proved)

For $k(X)=2$ the map $\mathrm{Stab}(X)\to\{A\text{-Paulis}\}/\pm$ is onto, and its kernel is the $B$-local group $G$ of rank $4-2=2$. So every $A$-Pauli $P_A$ has exactly 4 lifts $q=P_A\otimes Q$ in $\mathrm{Stab}(X)$, and any lift can be used to kill $X$. The other 3 terms then decompose $\Pi_{-q}\psi$. Write $P_A=X^{v_A}Z^{w_A}$ up to phase. There are three shapes.

- **(III) $P_A=I$.** These are the $B$-local elements; by route 20 item 3 they are all bad.
- **(I) $v_A\ne0$.** Restrict to an $A$-transversal: $x_1=0$ for $v_A=10$ or $11$, and $x_2=0$ for $v_A=01$. The junk row $11$ is paired with a grid row and contributes $0$. The two remaining rows are $g+cQ'g$ and $g$: for $v_A=10$ the rows are $00\mapsto g+cQ'g$, $01\mapsto g$; for $v_A=11$ they are $00\mapsto g$, $01\mapsto g+cQ'g$; for $v_A=01$ they are $00\mapsto g+cQ'g$, $10\mapsto g$. Here $c\in U$ and $Q'$ is the $B$-part up to phase. A $q$-eigenvector has the same rank as its restriction to a transversal (restrict one way; extend by the $q$-symmetry the other way). So
  $$\chi(\Pi_{-q}\psi)=\chi(R(h)),\qquad R(h):=\lvert0\rangle\otimes h+\lvert1\rangle\otimes g,\qquad h=g+cQ'g .$$
- **(II) $v_A=0$, $w_A\ne0$.** The two sign classes of $(-1)^{w_A\cdot x}$ each contain two $A$-points: one is a grid line $\ell$, the other a grid point $p$ plus the junk point (junk rows vanish). This gives $\Pi_{-q}\psi=\lvert\ell\rangle\otimes u+\lvert p\rangle\otimes u'$, where $u=\Pi^{Q}_{\epsilon}g$ and $u'=g-u$.

**Lemma 10.1 (Proved).** Shape (II) with $Q=\pm Z^{w_B}$ is always bad. The vectors $u$ and $u'$ are the restrictions $g_K$, $g_{K^c}$ of $\mathbf 1_S$ to the two sides of a hyperplane. The five points $(\ell\text{-block},s)_{s\in K}$ and $(p,s)_{s\notin K}$ form one affinely independent family after an $A$-Clifford that sends $\ell\mapsto\lvert0{+}\rangle$ and $p\mapsto\lvert10\rangle$. The result is a copy of $g_4$ tensored with a stabilizer state, of rank 3.

**Lemma 10.2 (Proved).** In shape (I), suppose $Q'=Z^{w_B}$ with $w_B\ne0$. Put $K=\{s\in S:(-1)^{w_B\cdot s}=1\}$; it is proper and nonempty, because $S$ spans affinely. Then $h=(1+c)g_K+(1-c)g_{K^c}$.
- $c=1$: $R(h)=\tilde u\otimes g_K+\lvert1\rangle g_{K^c}$ with $\tilde u=2\lvert0\rangle+\lvert1\rangle$. The case $c=-1$ is the same with $K\leftrightarrow K^c$.
- $c=\pm i$: $h=(1+c)Dg$ with $D=i^{\mp\mathbf 1_{K^c}}$. On an affinely independent $S$ the indicator $\mathbf 1_{K^c}$ extends to an affine $\ell$, so $i^{\ell}$ is a Clifford diagonal. Then $R(h)=\lvert0\rangle(1+c)Dg+\lvert1\rangle g$. It is not a product up to Clifford, because the relative phase would need a controlled-$S$.

The case $K=S$ would be route 20 Lemma 4.5(c), $\chi(\tilde u\otimes g_4)\ge4$, but it does not occur here.

**10.3 Structure of $G$ (Proved from item 3).** Every nontrivial element of $G$ is (Z$_{\le3}$) or (P$_1$). Two disjoint pairs sum to a quadruple, which is excluded, so the $X$-parts $V$ of $G$ fall into one of three cases:
- (a) $V=0$. Then $\pi_B(\mathrm{supp}X)$ lies in a 2-flat $Y$ with $\lvert Y\cap S\rvert\le3$, and every hyperplane through $Y$ contains at least 2 points of $S$.
- (b) $V=\{0,s_a{+}s_b\}$, with one element of type (Z$_{\le3}$) and two of type (P$_1$).
- (c) $V=\{0,ab,ac,bc\}$, the direction space of $P_{abc}$, with all three elements of type (P$_1$).

In every case $X$ serves at most 3 grid columns, and by route 20 item 2 so does every product term. Each column needs at least 2 serving terms, since $\chi(g_2)=2$. That demands $\ge10$ incidences, while 4 terms supply up to 12. **So column counting alone does not close $b=5$.**

### Entry 11. What remains at $b=5$, and general $b$

**Reduction (Proved).** A 4-term decomposition is excluded as soon as some $k=2$ term has a shape-(I) or shape-(II) lift whose projection has rank $\ge4$.
- By Lemma 10.1, shape (II) with $Z$-type $Q$ never works.
- Shape (I) with $Z$-type $Q'$ gives the explicit 5-qubit states of Lemma 10.2.
- All other lifts have $v_B\ne0$ and give $R(g+cQ'g)$ with $Q'$ of pair or quadruple type; row 0 then has 8 to 10 support points.

I did not prove rank $\ge4$ for any of these families. I also did not exclude that all 60 non-local lifts of a $k=2$ term are bad. **So $\gamma(3,5)\in\{4,5\}$ is still open.**

**Row lemma (Conjecture; the single statement to hand to route 20).** Let $h=g_4+c\,Q'g_4$ with $c\in U$, $Q'$ a Pauli, and $h\notin(U\cup\{0\})\cdot g_4$. Then $\chi(\lvert0\rangle h+\lvert1\rangle g_4)\ge4$.

If the row lemma holds, the $k=2$ case closes. Take a lift with $v_A\ne0$ whose $Q'$ is not a scalar; one exists, since the lifts of a fixed $P_A$ form a coset of the rank-2 group $G$. That lift is good unless $h\in U\cdot g$, and the lifts with $h\in U\cdot g$ form a subgroup that can be avoided (Sketch). Cor 8.2 is empty at $b=5$, but route 20 item 5 (at most 3 products) and items 1–4 would then have to exclude the configurations in which every term has $k\le1$. I did not do that exclusion.

**General $b$.** Entry 10 carries over verbatim with $g=g_{b-1}$, and Lemma 10.1 holds for every $b$: shape (II) with $Z$-type $Q$ gives a copy of $g_{b-1}$, of rank $\lceil b/2\rceil$. So the widened Lemma MX is equivalent to a **row lemma for $W_b$**: $\chi(\lvert0\rangle h+\lvert1\rangle g_{b-1})\ge\lceil b/2\rceil+1$ for $h=g+cQ'g\notin U\cdot g$. One kill then certifies only $+1$. To iterate, and so beat slope $\tfrac12$ with Cor 8.2, one needs a projection-closed class of two-row targets $\{\lvert0\rangle h+\lvert1\rangle g\}$ with a potential that drops by less than 1 per kill. I did not set that class up.

## Summary 4

**Asked:** prove Lemma MX at $b=5$ and settle $\gamma(3,5)\ge5$, then general $b$. **Not achieved; $\gamma(3,5)\in\{4,5\}$ is still open.** Obtained:
1. **Lemma MX in its $B$-local form is vacuous at $b=5$.** Route 20 item 3 already makes every $B$-local kill bad in any 4-term decomposition. I widened Lemma MX to all stabilizers of a $k=2$ term.
2. **Entry 10 (Proved).** For a $k=2$ term, every $A$-Pauli has 4 lifts in the term's stabilizer group. Killing along a lift leaves one of three shapes:
   - (I) the two-row state $R(h)=\lvert0\rangle(g+cQ'g)+\lvert1\rangle g$;
   - (II) the split state $\lvert\ell\rangle u+\lvert p\rangle u'$;
   - (III) the $B$-local kills that route 20 already handles.
3. **Shape (II) with $Z$-type $B$-part is always bad (Lemma 10.1, every $b$).** Shape (I) with $Z$-type $B$-part reduces to two explicit 5-qubit families (Lemma 10.2). The group $G$ has one of three forms (a), (b), (c), and every term serves at most 3 of the 5 columns. Counting columns gives $10\le12$, which is not a contradiction.
4. **The remaining gap is one conjecture, the row lemma:** $\chi(\lvert0\rangle h+\lvert1\rangle g_4)\ge4$ for $h=g_4+cQ'g_4\notin U\cdot g_4$. It would settle the $k=2$ case at $b=5$. The $k\le1$ configurations would still have to be excluded with route 20 items 1–5.
5. **General $b$:** the widened Lemma MX is equivalent to a row lemma for $W_b$. Iterating it needs a projection-closed two-row class with a potential; this is not set up.

**Recommendation.** The row lemma is a statement about one weighted $W$ state stacked on another, which is route 20's toolkit (Lemmas 4.1, 4.2, 4.5). The cleanest first cases are the two families of Lemma 10.2: $\tilde u\otimes g_K+\lvert1\rangle g_{K^c}$ with $\lvert K\rvert\in\{2,3,4\}$, and $\lvert0\rangle(1\pm i)Dg+\lvert1\rangle g$.
