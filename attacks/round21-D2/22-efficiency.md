# Route 22: the efficiency ceiling (junk rank, self-similarity)

Pure reasoning, hand checks only. Notation as in `04-constructions.md`: $\Lambda_2$ weight-2 layer, sieve pair on $A=V_{\rm even}(S)$, junk $1_S$, $\mathrm{eff}=\lvert E\rvert/\chi$.

## Plan
1. Formalise junk as "$W_t$ modulo a relation code" ($\Omega(R)$); invariance and monotonicity.
2. Compute the junk rank for $PG(2,5)$.
3. Exact rank of the one-relation configuration $\Xi_m$ (points with a single even affine relation). Exploit length-8 relations.
4. Build a $K_6$ packing whose junk has length-8 relations. Tile efficiency. Recursion and fixed points.
5. Caps and a conjecture.

## Log

### Entry 1. Junk as $W_t$ modulo a code (Proved, elementary)

Given points $p_1,\dots,p_t\in\mathbb F_2^N$, let $M:\mathbb F_2^t\to\mathbb F_2^N$, $e_i\mapsto p_i$. The **relation code** is $R=\ker M$, and $\Omega(p):=\sum_i\delta_{p_i}=M_*W_t$ (pushforward, $M_*f(y)=\sum_{Mx=y}f(x)$).

**Lemma 1.1.**
(a) If $\phi$ is an injective affine map, then $\chi(\phi_*\psi)=\chi(\psi)$.
(b) For any linear $M$, $\chi(M_*\psi)\le\chi(\psi)$.
(c) So $\chi(\Omega(p))$ depends only on the *affine* configuration, i.e. on the even-weight part $R_{\rm ev}$ of $R$ together with $t$. If $R'\supseteq R$ and the points stay distinct, then $\chi(\Omega(R'))\le\chi(\Omega(R))$: **more relations never cost more.**

*Proof.*
(a) The image of a flat is a flat, and a phase $i^{\ell}(-1)^q$ transported by an affine bijection onto its image is again of that form. Restriction to the image flat and pulling back gives the reverse inequality.
(b) After a linear change of basis (a Clifford), $M$ is a coordinate projection. $M_*$ is then contraction with $\sqrt2^{k}\langle+\rvert^{\otimes k}$, which maps stabilizer states to stabilizer states or $0$.
(c) This follows from (a) and (b). $\square$

Examples in this language:
- $D^n_2=\Omega(\text{cycle code of }K_n)$, and a graph tile $\Psi_G=\Omega(\text{cycle code of }G)$.
- $K_6$-packing junk is $\Omega(R_{\mathcal S})$, where $R_{\mathcal S}=\{I:\sum_{B\in I}1_B=0\}$ is the kernel of the point-block incidence matrix $N$ over $\mathbb F_2$.
- Lemma 3.1 of route 4 says $d(R_{\mathcal S})\ge7$. This is correct: I re-derived it, since each point of $S_i$ needs a distinct partner block.

**Definition.** $\chi_6(\mathcal S):=\chi(\Omega(R_{\mathcal S}))$. The self-similarity is literal. $D^n_2$ is $W$ modulo a code with $d=3$ (triangles), and the junk is $W$ modulo a code with $d\ge7$.

### Entry 2. $PG(2,5)$: no gain, junk is an affine $W_{31}$ (Proved)

$N$ is the $31\times31$ incidence matrix of $PG(2,5)$. Over $\mathbb Z$, $NN^T=5I+J$. Mod 2 this is $I+J$, whose kernel on $\mathbb F_2^{31}$ is $\langle\mathbf 1\rangle$ because $J\mathbf 1=31\mathbf 1=\mathbf 1$. So $\mathrm{rk}_2N\ge30$. Also $N\mathbf 1=6\cdot\mathbf 1=0$, so $\mathrm{rk}_2N=30$ and $R=\{0,\mathbf 1\}$. The only relation has length 31, which is odd, so $R_{\rm ev}=0$ and the 31 junk points are affinely independent. By Lemma 1.1(a), junk $\cong$ affine $W_{31}$ and $\chi=16$.

So Cor. 2.2 of route 4 ($\chi(D^{31}_2)\le78$) is optimal *for that packing*. In general, junk savings need the relation code to have many even words. For $b\gg n$ this is automatic ($\dim R\ge b-n$), but for projective planes it is not.

### Entry 3. One even relation saves one term: $\chi(\Xi_m)=m/2$ (Proved)

Let $m$ be even and $\Xi_m:=\{0,e_1,\dots,e_m,1^m\}\subseteq\mathbb F_2^m$, a set of $m+2$ points. Any $m+2$ points of $\mathbb F_2^N$ whose only affine relation is their total sum are affinely equivalent to $\Xi_m$. To see this, send $0\mapsto p_{m+2}$ and $e_i\mapsto p_i$; then $1^m\mapsto p_{m+2}+\sum_{i\le m}(p_i+p_{m+2})=\sum_{i\ne m+1}p_i=p_{m+1}$.

**Sign freedom.** For every $\pm1$ pattern $\sigma$ on $\Xi_m$ with $m\ge2$, $\chi(\sum\sigma_p\delta_p)=\chi(\mathbf 1_{\Xi_m})$. Multiply by $(-1)^{q}$ with $q=c+\sum a_ix_i+b_{12}x_1x_2$. Then $q(0)=c$ and $q(e_i)=c+a_i$ are free, and $q(1^m)=c+\sum a_i+b_{12}$ is free through $b_{12}$.

**Base cases.**
- $\Xi_2=\mathbb F_2^2$ is a 2-flat, so $\chi=1$.
- $\Xi_4=\{x\in\mathbb F_2^4:\lvert x\rvert\in\{0,1,4\}\}=\{e_2(x)=0\}$. Hand check: $\binom w2=0,0,1,3,6$ for $w=0,\dots,4$. So $\mathbf 1_{\Xi_4}=\tfrac12(\mathbf 1+(-1)^{e_2})$ and $\chi=2$. (Lower bound: it is not a flat.)

**Recursion (Proved): $\chi(\Xi_m)\le2+\chi(\Xi_{m-4})$.** Let $F=\{x_5=\dots=x_m=0\}$ and $r=1^40^{m-4}$. The rank-2 piece $\tfrac12(\mathbf 1_F+(-1)^{e_2}\mathbf 1_F)$ is $1$ exactly on $\{0,e_1,\dots,e_4,r\}$, since on $F$ the weights are $\le4$. The remainder
$$\mathbf 1_{\Xi_m}-(\text{piece})=\delta_{e_5}+\dots+\delta_{e_m}+\delta_{1^m}-\delta_r$$
lives on $m-2$ points whose sum is $e_5+\dots+e_m+1^m+r=0$, and that is their only relation. So by sign freedom it is a copy of $\Xi_{m-4}$ (or, for $m=4$, it is $\delta_{1^4}-\delta_r=0$).

**$m=6$ written out.** This is the case used below.
$$\mathbf 1_{\Xi_6}=\tfrac12\mathbf 1_F+\tfrac12(-1)^{e_2}\mathbf 1_F+(-1)^{\lambda\mu}\mathbf 1_K,\qquad F=\{x_5=x_6=0\},$$
where $K=\{e_5+\lambda(e_5+e_6)+\mu(e_5+1^6)\}$. Check the flat $K$: $(\lambda,\mu)=(0,0),(1,0),(0,1),(1,1)$ give $e_5,e_6,1^6,111100$. The values of the last term are $+,+,+,-$.

Pointwise:
- $0,e_1,\dots,e_4$: $1+0$.
- $111100$: $1-1=0$.
- $e_5,e_6,1^6$: $0+1$.
- Weight-2 and weight-3 points of $F$: $0$.
- Everything else: $0$. ✓

So $\chi(\Xi_6)\le3$.

**Lower bound.** Restricting to $\{x_m=0\}$ leaves $\{0,e_1,\dots,e_{m-1}\}$, which is $m$ affinely independent points. That is an affine $W_m$, so $\chi\ge m/2$.

**Theorem 3.1.** $\chi(\Xi_m)=m/2$ for even $m\ge2$. The upper bound follows by induction from $1,2$ at $m=2,4$ (so $m=6\to3$, $8\to4$, and so on). Hence $m+2$ points with one even relation cost exactly one term less than pairing, and **a length-$L$ even relation gives junk rate $(L/2-1)/L$: $3/8$ at $L=8$.**

This is the point-set version of route 9's graph bound $\lceil m/2\rceil-\mu$. Route 4's Entry 3 "each junk point costs $\ge\tfrac12$" holds only for disjointly supported pieces. Here the rank-2 piece and the 2-flat overlap at the auxiliary point $r$.

### Entry 4. NEW RECORD: the line graph of $K_{2,2,2,2}$, $\mathrm{eff}=120/19\approx6.316$ (Proved)

**Construction.** Let $H=K_{2,2,2,2}$ on the vertex set $[8]$, with parts $\{1,2\},\{3,4\},\{5,6\},\{7,8\}$. It is 6-regular with 24 edges. The qubits are the 24 edges of $H$. For each $a\in[8]$ let $B_a$ be the set of the 6 edges of $H$ at $a$, and let $\Gamma=\bigcup_aK_6(B_a)=L(H)$, the line graph.

**Structure of the blocks.**
- $\lvert B_a\cap B_b\rvert=1$ if $ab\in E(H)$, and $0$ otherwise. So the blocks pairwise share $\le1$ vertex.
- Two distinct edges of $H$ that share an endpoint share exactly one, so every edge of $\Gamma$ lies in exactly one $K_6(B_a)$.
- Therefore $\lvert E(\Gamma)\rvert=8\cdot15=120$.

**Decomposition.** By (T5) of route 4, with $A_a=V_{\rm even}(B_a)$ pairwise meeting only in $0$:
$$\Psi_\Gamma=\sum_{a=1}^8\tfrac12\big(\mathbf 1_{A_a}-(-1)^{e_2}\mathbf 1_{A_a}\big)\ -\ g,\qquad g=\sum_{a=1}^8\delta_{p_a},\ \ p_a=1_{B_a}.$$
The pointwise check is identical to Entry 2 of route 4.

**Junk relations.** For $U\subseteq[8]$, $\sum_{a\in U}p_a$ is the indicator of the cut $\delta_H(U)$: an edge is counted once iff exactly one endpoint lies in $U$. Since $H$ is connected, the cut vanishes only for $U=\emptyset$ or $U=[8]$. So $R=\{0,\mathbf 1_8\}$, a single relation of **even length 8**.

(Check against Lemma 3.1: $\sum_ap_a$ counts every edge twice, so it is $0$. ✓)

**Junk rank.** By Entry 3 the affine map
$$\phi(x)=p_8+\sum_{i\le6}x_i(p_i+p_8)$$
sends $\Xi_6$ bijectively onto $\{p_1,\dots,p_8\}$, with $1^6\mapsto p_7$. It is injective because the only relation involves $p_7$. So $g=\phi_*\mathbf 1_{\Xi_6}$ and $\chi(g)\le3$ by Lemma 1.1(a) and Theorem 3.1.

Explicitly, the three terms are $\phi_*$ of:
- $\tfrac12\mathbf 1_F$ and $\tfrac12(-1)^{e_2}\mathbf 1_F$, which cover $p_8,p_1,\dots,p_4$ and the auxiliary point $r=p_1+p_2+p_3+p_4+p_8$;
- the signed 2-flat $\{p_5,p_6,p_7,r\}$ with values $+,+,+,-$. Its points sum to $0$ because all 8 do.

**Theorem 4.1.** $\chi(\Psi_{L(K_{2,2,2,2})})\le16+3=19$. Hence
$$\mathrm{eff}\ge\frac{120}{19}\approx6.316>6,\qquad c^\ast\le\frac{19}{240}\approx0.07917<\frac1{12}\approx0.0833,$$
and $\chi(D^n_2)\le\frac{19}{240}n^2+o(n^2)$.

This follows from the tiling theorem $c^\ast=\inf_G\chi(\Psi_G)/(2\lvert E(G)\rvert)$. Concretely, Wilson's theorem gives an exact $\Gamma$-decomposition of $K_n$ for large $n$ with $10\mid n-1$ and $120\mid\binom n2$ ($\Gamma$ is 10-regular). For such $n$, $\chi(D^n_2)\le\tfrac{19}{120}\binom n2$.

**This refutes route 4's Conjecture 8.1** ($c^\ast=1/12$) **and its "cap 6" for the sieve-plus-corrections class.** The class $\mathcal S$ reduction of Theorem 11.1 is correct. Its condition is met here: $6\chi(g)=18<3j_{\rm tot}=24$.

*Sanity checks.*
- The rank of an 8-point junk set cannot be $\le2$. Its affine dimension is 6, and a rank-2 state supported on 8 points spanning a 6-flat would need two terms on flats covering them with exact cancellation elsewhere. In any case $\chi(\Xi_6)\ge3$ by restriction.
- The tile has 24 vertices and 120 edges. It is consistent with the known $f(r)$: $f(19)\ge120$, while $6\cdot19=114$.

### Entry 5. Families around the record; recursion and fixed points

**5.1 Line graphs of 6-regular graphs (Proved).** Let $H$ be connected and 6-regular on $h$ vertices, and give $\Gamma=L(H)$ star blocks. By the cut argument of Entry 4, the junk relation code is $\{0,\mathbf 1_h\}$. So the junk is $\Xi_{h-2}$ when $h$ is even (rank $h/2-1$, Theorem 3.1), and an affine $W_h$ when $h$ is odd (rank $\lceil h/2\rceil$). The resulting efficiency is
$$\mathrm{eff}\ \ge\ \frac{15h}{2h+h/2-1}=\frac{30h}{5h-2}\ \ (h\text{ even}),\qquad \frac{30h}{5h+1}\ \ (h\text{ odd}).$$
The even case is decreasing in $h$ and needs $h\ge8$. So $h=8$, i.e. $H=K_8-$perfect matching $=K_{2,2,2,2}$, is best, with $120/19$. For comparison, $h=10$ gives $6.25$, and $h=7$ ($H=K_7$, relation of odd length 7) gives $210/36<6$.

Within this family the sieve-plus-junk count is exact: the junk rank equals $h/2-1$ by the lower bound in Theorem 3.1. Whether $\chi(\Psi_{L(H)})$ itself is lower is open.

**5.2 Aux accounting: why the length-8 relation gives exactly $3/8$ (Sketch).** The junk-killing pieces available when relations have length $\ge7$ are:
- **E**: rank 2, an affine $\Xi_4$, covering 5 junk points and 1 aux point;
- **P**: rank 1, a 2-flat, covering 3 junk points and 1 aux point;
- **lines**: rank 1, covering 2 points.

Each aux point must be cancelled. Every piece has unit modulus there, because the junk values are $-1$. Three units from $\{\pm1,\pm i\}$ never sum to $0$, so each aux point lies in 2 or 4 pieces. Two **P** pieces cannot share an aux point, since that would give a 6-term relation. The options:
- aux in 2 pieces: E+P gives $3/8$; E+E gives $2/5$;
- aux in 4 pieces: E,E,E,P gives $7/18$.

A connected tree of pieces (sharing aux points) yields a single relation among its junk points, so it is a $\Xi$ and costs at least $L/2-1$ (Theorem 3.1). **To beat $3/8$ one needs clusters whose junk has $\ge2$ independent even relations, used jointly.**

**5.3 Fixed points.**
- For $K_6$ blocks with junk rate $\rho$ (terms per junk point), $\mathrm{eff}=15/(2+\rho)$. This gives $6$ at $\rho=1/2$, $120/19$ at $\rho=3/8$, and a hard ceiling $15/2$ at $\rho\to0$. So **the $K_6$-sieve class can never beat $7.5$, i.e. $c^\ast_{\mathcal S,K_6}\ge1/15$.**
- Naive self-similar recursion: kill junk with E pieces and leave the aux points as second-order junk killed at rate $\rho'$. Then $\rho=(2+\rho')/5$, whose fixed point is $\rho=1/2$ (no gain). P pieces give $\rho=(1+\rho')/3$, again fixed point $1/2$. Only *sharing* of aux points gains.
- **Correction to route 4 Entry 12.** The graphic-matroid recursion $x\mapsto15/(2+1/x)=15x/(2x+1)$ has fixed point $2x+1=15$, i.e. $x=7$ ($c^\ast=1/14$), not the root $7.43$ of $2x^2-15x+1$. It is still blocked by the girth/Moore argument.

### Entry 6. Denser relation codes: the next candidate (Proved construction, open rank)

**6.1 General block configurations.** Let the $K_6$ blocks be the vertices of a linear hypergraph $\mathcal H$ in which every vertex has degree 6. The qubits are the hyperedges, and $B_v$ is the set of hyperedges at $v$. Linearity gives $\lvert B_v\cap B_w\rvert\le1$. The junk relation code is
$$R=\{U\subseteq V(\mathcal H):\ \lvert e\cap U\rvert\text{ even for all }e\}=C_{\mathcal H}^{\perp},$$
where $C_{\mathcal H}$ is spanned by the hyperedge vectors. Graphs, i.e. points in 2 blocks, only give $R=$ components (Entry 5.1). **Rich $R$ needs hyperedges of size $\ge3$.**

**6.2 Candidate: $PG(3,2)$ minus a spread.** Let $\mathcal H$ consist of the 30 lines of $PG(3,2)$ outside a fixed spread (5 disjoint lines). Every point then lies on $7-1=6$ lines, so there are 15 blocks, 30 qubits, and a tile $\Gamma'$ with $15\cdot15=225$ edges. Two blocks meet in the line $vw$ if it is not a spread line, and are disjoint otherwise.

Every line meets a plane in 1 or 3 points, so it meets the complement $C_a$ of a plane in 0 or 2 points. Hence $R\supseteq$ the simplex code $[15,4,8]$, whose 15 words of weight 8 are the plane complements.

- **Upper bound.** $\Xi_6$ on one $C_a$ costs 3; the other 7 points cost $\le4$. So $\chi(\Psi_{\Gamma'})\le30+7=37$ and $\mathrm{eff}\ge225/37\approx6.08$.
- **What would beat Entry 4.** Junk rank $\le5$, giving $225/35\approx6.43$. Rank 4 would give $6.62$.

**6.3 The junk is a Veronese set (Proved, if $R$ equals the simplex code).** Represent $v\in\mathbb F_2^4\setminus0$ by $q_v=(v,(v_iv_j)_{i<j})\in\mathbb F_2^{10}$. The linear relations of the vectors $(1,q_v)$ are
$$\{U:\ 1_U\perp\mathrm{RM}(2,4)^\ast\}=\text{shortened }\mathrm{RM}(1,4)=\text{linear functionals}=\text{simplex}.$$
So the junk is affinely $\sum_{v\ne0}\delta_{(v,v^{(2)})}$, the Veronese image of $\mathbb F_2^4$ minus one point. If the 30 non-spread lines span less than the full line code, then $R$ is larger and the junk can only be cheaper (Lemma 1.1(c)).

**Open lead, and the precise test of whether $120/19$ is the truth for sieve tiles.** Is
$$\chi\Big(\sum_{v\in\mathbb F_2^4\setminus0}\delta_{(v,v^{(2)})}\Big)\le5\,?$$

Partial analysis (Sketch):
- Two plane complements $C_a,C_b$ split into three "petals" of 4 points with a common sum $s$. The relations supported off $H_a\cap H_b$ are exactly $\{0,C_a,C_b,C_{a+b}\}$.
- The E/P aux calculus of Entry 5.2 then gives only $5/12$ on the 12 petal points: $\Xi_6$ on two petals plus an affine $W_4$.
- So a rank $\le5$ decomposition must use pieces beyond E/P, e.g. rank-2 terms on 6-flats or larger with several aux points.

I could not decide this by hand.

### Entry 7. Caps and conjectures

**7.1 Route 4's claims re-checked.**
- Lemma 3.1 (no zero sums of length $<7$) is correct.
  - Length 7 is attained by $L(K_7)$, but it is odd, so it is not affine and gives no saving.
  - Length 8 is attained by $L(K_{2,2,2,2})$.
- 3-flats (8 points, 7 relations of length 4) can never lie in the junk.
- Rank-2 terms on 3-flats are therefore useless. The length-8 relation is exploited instead by a rank-2 term on a 4-flat plus a rank-1 term on a 2-flat that share one aux point: $\Xi_6$, Entry 3.
- Route 4's Entry 3 "Consequence" and Entry 11 Cor. 3 are correct as stated, since they cover disjointly supported pieces only. The broader reading "junk costs $\ge1/2$" is **False**.
- Entry 9's "$M(r)\le6r$" is **False**: $M(19)\ge120>114$.

**7.2 Caps (Proved).**
- (a) For tiles made of edge-disjoint $K_6$ sieves pairwise sharing $\le1$ vertex, with no fresh edges: $\mathrm{eff}=15s/(2s+\chi(g))<15/2$.
- (b) In the line-graph family of Entry 5.1, the sieve-plus-junk cost is exactly $2h+h/2-1$ for even $h$, since the junk rank is exact. So $120/19$ is optimal there.
- (c) Any junk set whose even relation code is spanned by pairwise disjoint words of length $\ge8$ is killed at rate $\ge3/8$ **by E/P/line pieces**. This holds because each connected cluster is a $\Xi$. It is a statement about the mechanism, not about $\chi$, because additivity over disjoint unions fails in general ($\chi(2K_3)=2$).

**7.3 Item (3) of the brief: a different mechanism.** No rank-4 tile with $\ge22$ edges was found. The new record is a high-rank tile (rank 19, 120 edges). This suggests the right objects are *clusters* of sieves glued through junk relations, not small-rank tiles. A rank-$r$ tile beating 6 needs $>6r$ edges. We have $f(1),f(2),f(3)=4,10,16$, all $\le6r-2$, and $f(19)\ge120=6\cdot19+6$.

**7.4 Conjectures.**
- **Conjecture 22.A (low confidence): $c^\ast=19/240$**, i.e. $\sup_G\mathrm{eff}(G)=120/19$. The decisive test is the Veronese question of Entry 6.3: rank $\le5$ refutes it.
- **Conjecture 22.B (moderate confidence): $\mathrm{eff}(G)\le15/2$ for every graph, i.e. $c^\ast\ge1/15$.**
  - $15/2$ is the ceiling of the $K_6$-sieve class (7.2(a)).
  - Larger sieves do worse: a $K_m$ sieve's junk is itself a Dicke-type layer. For example, for $K_8$ the junk is the 28 weight-6 points, $=X^{\otimes8}D^8_2$, costing $\ge4$. So $K_7$ and $K_8$ blocks need junk rates below $0.114$ and $0.062$ to reach $7.5$ ($21/(2+7\rho)$ and $28/(2+28\rho)$).

## Summary

- **Proved, new record: $\mathrm{eff}\ge120/19\approx6.316$, so $c^\ast\le19/240\approx0.0792$, which beats $1/12$** (Entry 4).
  - The tile is $\Gamma=L(K_{2,2,2,2})$ on 24 vertices: 8 blocks $K_6$, the stars of $K_{2,2,2,2}$, pairwise sharing $\le1$ vertex, 120 edges.
  - The 8 junk points have exactly one relation, of length 8 (the cut argument), so they form an affine $\Xi_6$ of rank 3. Cost $16+3=19$.
  - By Wilson's theorem, $\chi(D^n_2)\le\tfrac{19}{120}\binom n2$ for admissible $n$.
  - This refutes route 4's Conjecture 8.1 and the "junk costs $\ge1/2$" reading.
- **Proved:** $\chi(\Xi_m)=m/2$ for even $m$ (Entry 3). Points with a single even relation of length $L$ cost $L/2-1$. The key identity is $\mathbf 1_{\Xi_6}=\tfrac12\mathbf 1_F+\tfrac12(-1)^{e_2}\mathbf 1_F+(-1)^{\lambda\mu}\mathbf 1_K$, with overlapping supports.
- **Proved:** the junk is $W_t$ modulo the relation code, and $\chi$ is monotone in the code (Entry 1). For $PG(2,5)$ the relation code is $\{0,\mathbf 1\}$ of odd length, so the junk is an affine $W_{31}$ and there is no gain (Entry 2).
- **Proved:** among line graphs of 6-regular graphs, $h=8$ is optimal. The $K_6$-sieve class is capped at $15/2$.
- **Correction:** route 4's graphic recursion has fixed point $7$, not $7.43$.
- **Sketch:** with E/P/line pieces, junk rate $3/8$ is optimal unless clusters carry $\ge2$ independent relations.
- **Open, the decisive test:** $PG(3,2)$ minus a spread gives 15 blocks and a 225-edge tile. Its junk is the Veronese set $\{(v,v^{(2)}):v\in\mathbb F_2^4\setminus0\}$ with relation code the simplex code. Junk rank $\le5$ would give $\mathrm{eff}\ge6.43$. The current bound is 7, giving $6.08$.
- **Conjectures:** 22.A (low confidence) $c^\ast=19/240$; 22.B (moderate confidence) $c^\ast\ge1/15$.
- **Next step:** decide the rank of the Veronese junk, and search for 6-regular linear hypergraphs whose relation code is dense in length-8 words (Entry 6.1).
- **Correction to the candidate formula.** $\lceil n(n-1)/12\rceil$ is not the asymptotic truth. For $n$ admitting a $\Gamma$-design, $\chi(D^n_2)\le\tfrac{19}{120}\binom n2<\tfrac16\binom n2$.

---

# Part 2 (coordinator follow-up: Veronese junk, realisable relation codes)

### Entry 8. $PG(3,2)$ minus a spread: relation code and junk rank bounds

**8.1 The relation code is exactly the simplex code $[15,4,8]$ (Proved).**

*The 30 non-spread lines span the full line code.* Let $L$ be a spread line and $\pi\supset L$ a plane. Two spread lines are disjoint, and any two lines in a plane meet, so $L$ is the only spread line in $\pi$. In the Fano plane $\pi$:
- the sum of all 7 lines is $\mathbf 1_\pi$, since every point is on 3 lines;
- for any point $p$, the sum of the 3 lines through $p$ is also $\mathbf 1_\pi$.

So the 4 lines not through $p$ sum to $0$. Choose $p\notin L$. Then $L$ is the sum of the other three lines missing $p$, and those are non-spread.

*The sets meeting every line evenly are the plane complements.* Let $U$ meet every line of $PG(3,2)$ evenly and put $W=\mathbb F_2^4\setminus U$ (so $0\in W$). If $a,b\in W$ are nonzero and distinct, the line $\{a,b,a+b\}$ has 0 or 2 points in $U$, and $a,b\notin U$, so $a+b\notin U$. Hence $W$ is a subspace.
- If $\operatorname{codim}W=c\ge2$, pick $a,b\in U$ whose images in $\mathbb F_2^4/W$ are linearly independent. Then $a+b$ has nonzero image, so $a+b\in U$ and the whole line lies in $U$: 3 points, odd. Contradiction.

So $W$ is a hyperplane or all of $\mathbb F_2^4$, and $R=\{0\}\cup\{\text{plane complements}\}=$ simplex. Its nonzero words all have weight 8, so every relation is affine. By Entry 6.3 the junk is affinely the Veronese set $Y=\{(v,v^{(2)}):v\ne0\}\subseteq\mathbb F_2^{10}$ ($t=15$, $\eta=4$).

**8.2 Lower bound $\chi(Y)\ge5$ (Proved).**
- An affine functional on $\mathbb F_2^{10}$, $f(v,w)=c+a\cdot v+\sum b_{ij}w_{ij}$, restricts to $Y$ as an arbitrary quadratic function $q(v)=c+a\cdot v+\sum b_{ij}v_iv_j$. So **hyperplane sections of $Y$ are zero sets of quadratic functions on $\mathbb F_2^4\setminus0$.**
- Take $q=1+Q'$ with $Q'$ an elliptic quadratic form, $Q'(0)=0$. Its zero set is $Z=\{Q'=1\}$: 10 points, not containing $0$.
- $Z$ contains no plane complement. Such a complement is an affine hyperplane $\{a\cdot v=1\}$, and containing it would put the 6 zeros of $Q'$ inside the complementary hyperplane. But an elliptic quadric in $AG(4,2)$ affinely spans $\mathbb F_2^4$ (route 4, Lemma 3.3 example).
- So $Y\cap\{f=0\}$ is 10 affinely independent points, an affine $W_{10}$, and $\chi(Y)\ge5$.

The bound cannot be pushed with a single section: a 12-point zero set such as $\{v_1\vee v_2\}$ contains the plane complement $\{v_1=1\}$.

**8.3 Upper bound 7, and the E/P/line calculus cannot do better (Proved for that calculus).**
- The only relations are the 15 weight-8 plane complements, and any two of them intersect.
- In a decomposition by E/P/line pieces with each junk point covered once, each cluster of pieces joined through aux points has junk sum $0$. Aux points occur an even number of times, so the cluster's junk set is a codeword, of size 8.
- So there is at most one cluster, costing $\ge3$ (Theorem 3.1), and the other $\ge7$ points cost $\ge4$. That gives exactly **7**.
- Covering a junk point 3 times with values $+1,+1,-1$ is the only way to escape. Counting coverage capacity ($2e+p+l=5$ gives capacity $\le15$ only with $e=0,p=5$, and then P pieces would have to share aux points, which creates a 6-relation) rules out rank 5 inside the calculus.

**Verdict (Sketch/Plausible): $5\le\chi(Y)\le7$.** Rank 5 would need a genuinely non-E/P decomposition that is tight on every elliptic hyperplane section simultaneously, and there are many such sections. I think $\chi(Y)\ge6$ is likely, with moderate confidence.

**Consequence.** The $PG(3,2)$-minus-spread tile has efficiency $225/(30+\chi(Y))\in[6.08,\,6.43]$. It beats $120/19$ **only if $\chi(Y)=5$**, since $225/36=6.25<6.316$. So it is probably not a record.

### Entry 9. General lower bound in terms of the relation code (Proved), for route 36

**Theorem 9.1 (section bound).** Let $J$ be $t$ distinct points with affine relation space of dimension $\eta$ (the even words of the relation code). Fix an affine basis $\mathcal B\subseteq J$, which has $t-\eta$ points. Each $p\in J\setminus\mathcal B$ is an odd affine combination of basis points; call its support $S_p\subseteq\mathcal B$. Let $\tau$ be the minimum size of a set $X\subseteq\mathcal B$ meeting every $S_p$. Then
$$\chi\Big(\sum_{p\in J}c_p\delta_p\Big)\ \ge\ \Big\lceil\frac{t-\eta-\tau}{2}\Big\rceil\ \ge\ \Big\lceil\frac t2\Big\rceil-\eta\qquad(\text{all }c_p\ne0).$$

*Proof.* Let $U=\mathrm{aff}(\mathcal B\setminus X)$. A point $p\notin\mathcal B$ lies in $U$ iff $S_p\subseteq\mathcal B\setminus X$, which never happens. So $U\cap J=\mathcal B\setminus X$, which is affinely independent. Restricting to $U$ gives an affine, reweighted $W_{t-\eta-\tau}$. For $c_p\in\{\pm1\}$, the signs on affinely independent points can be removed by $(-1)^{\text{affine}}$, a Clifford operation, so the restriction is an affine $W_{t-\eta-\tau}$ of rank $\lceil(t-\eta-\tau)/2\rceil$. For general nonzero weights, this needs round 3-W's lower bound to hold for weighted $W$. Route 13 uses it that way; I did not re-check it. Finally $\tau\le\eta$. $\square$

**Upper bound (Entry 3).** $\chi\le\lceil t/2\rceil-\mu$, where $\mu$ is the maximum number of pairwise disjoint even relations. So
$$\lceil t/2\rceil-\eta\ \le\ \chi(J)\ \le\ \lceil t/2\rceil-\mu .$$
**Route 36: "junk rank $\ge t/2-O(\dim R)$" is therefore a theorem with constant 1, and no counterexample can exist.** The real question is how close $\chi$ gets to the lower end when $\eta$ is large.

Examples with $\tau=1$:
- $\Xi_m$: exact.
- Petals (Entry 10): exact, 5.
- Veronese: 5.

**Corollary 9.2 (necessary condition).** A junk configuration with rate $\rho=\chi/t<3/8$ needs $\eta>t/8$, and $\eta>t/4-1$ when $\tau=1$. The $L(H)$ graph family has $\eta=1$, so it is capped at $3/8$ for large $h$ and reaches it only at $h=8$.

**Remark.** For a dense $K_6$ packing of $K_n$ (blocks $b\approx n^2/30$, junk in dimension $\le n$), $\eta\ge b-n-1$. So Theorem 9.1 gives only $\chi\ge$ about $n/2$, the same linear barrier as for $D^n_2$ itself. The self-similarity is exact at the level of these tools.

### Entry 10. Which relation codes are realisable, and what they give

**10.1 Characterisation (Proved).** $K_6$ blocks pairwise sharing $\le1$ vertex are the same thing as a linear hypergraph $\mathcal H$ on the block set with every vertex of degree 6: the qubits are the hyperedges. The relation code is $R=\ker N$, where $N$ is the hyperedge-by-block incidence matrix. So:

> **Realisable relation codes = binary LDPC codes whose parity-check matrix has column weight 6 and a 4-cycle-free Tanner graph.**

- The Gallager-type bound $d\ge\gamma+1=7$ recovers Lemma 3.1.
- The rate satisfies $\eta/t\ge1-(\#\text{hyperedges})/t=1-6/\bar k$, where $\bar k$ is the mean hyperedge size (qubits in $\bar k$ blocks on average).
- Hence by Cor. 9.2, **beating $3/8$ needs $\bar k$ large or a rank-deficient $N$.**
  - Graphs ($\bar k=2$) are capped at $3/8$.
  - The dense-packing limit is $\bar k\approx n/5$: there the section bound is void, and the question is as hard as the original.

**10.2 Realised codes (all Proved except where marked).**

| configuration | blocks $t$ | $R$ | junk rank | tile edges | eff |
|---|---|---|---|---|---|
| $L(K_{2,2,2,2})$ | 8 | $\{0,\mathbf 1\}$, length 8 | 3 (exact) | 120 | **6.316** |
| petals (below) | 12 | $[12,2,8]$ | 5 (exact) | 180 | 6.207 |
| $PG(3,2)$ minus spread | 15 | simplex $[15,4,8]$ | $5..7$ | 225 | 6.08..6.43 |
| $T_2^\ast(O)$, $GQ(3,5)$ | 64 | $\eta\ge16$ (below) | open | 960 | record iff junk rank $\le23$ |

**Petal hypergraph (Proved).**
- Blocks: $A\cup B\cup C$ with $A,B,C\cong\mathbb Z_4$.
- Hyperedges:
  - the 16 triples $\{a,b,c\}$ with $a+b+c\equiv0$ (each vertex in 4);
  - a 4-cycle inside each petal (each vertex in 2).
- Linearity:
  - a cross pair lies in exactly one triple;
  - a petal pair lies in at most one 4-cycle edge;
  - no pair lies in both.
  So the hypergraph is linear and 6-regular, with 28 qubits.
- Relation code:
  - the 4-cycles force $U$ to be a union of petals;
  - the triples force an even number of petals.
  So $R=\{0,A\cup B,B\cup C,A\cup C\}$.
- Junk rank:
  - upper bound: $\Xi_6$ on $A\cup B$ (3) plus the 4 independent points of $C$ (2) gives 5;
  - lower bound: Theorem 9.1 with basis $x_1..x_4,y_1..y_3,z_1..z_3$ and $X=\{x_1\}$ ($\tau=1$) gives $\lceil9/2\rceil=5$.
- Efficiency: $180/29$.
- Lesson: overlapping relations of equal length 8 do not help when $\eta/t$ is small.

**$GQ(3,5)=T_2^\ast(O)$ (Sketch).**
- Blocks: the 64 points of $AG(3,4)\cong\mathbb F_2^6$.
- Hyperedges: the 96 affine lines whose directions lie in a hyperoval $O$ (6 directions). Each point is on 6 lines, and each line has 4 points.
- A line in direction $d$ is a coset of the $\mathbb F_2$-plane $\langle d,\omega d\rangle$. So $U\in R$ iff $\Delta_d\Delta_{\omega d}\mathbf 1_U\equiv0$ for all $d\in O$.
- Every quadratic function whose alternating form $\beta$ satisfies $\beta(d,\omega d)=0$ on the 6 directions qualifies. That is $7+(15-6)=16$ dimensions at least, and cubics might add more.
- Beating $120/19$ needs $128+\chi<152$, i.e. $\chi\le23$. Theorem 9.1 then forces $\eta+\tau\ge18$, so **$\eta=16$ exactly would already kill it**. The known (quadratic) part of $R$ has minimum weight $\ge16$, so the Ξ calculus gains little; cubic words, if any exist, could have weight 8. Undecided.

## Summary 2

- **Proved:** for $PG(3,2)$ minus a spread, the relation code is exactly the simplex code $[15,4,8]$ (Entry 8.1). The spread lines lie in the span of the other lines via a Fano-plane identity, and the even-meeting sets are the plane complements.
- **Proved: $5\le\chi(\text{Veronese junk})\le7$.**
  - The lower bound restricts to an elliptic hyperplane section, 10 affinely independent points. Hyperplane sections of $Y$ are exactly the zero sets of quadratic functions.
  - The E/P/line calculus gives exactly 7, since any two relations intersect.
  - Rank 5, which is the only value that beats $120/19$, would require a non-E/P decomposition that is tight on every elliptic section. **Plausible: it is not a record** (I expect $\chi\ge6$).
- **Proved, for route 36 (Theorem 9.1):**
  $$\lceil t/2\rceil-\eta\le\Big\lceil\tfrac{t-\eta-\tau}2\Big\rceil\le\chi(\text{junk})\le\lceil t/2\rceil-\mu,$$
  where $\eta$ is the dimension of the affine relation space, $\tau$ the transversal number and $\mu$ the maximum number of disjoint even relations. **"Junk rank $\ge t/2-O(\dim R)$" holds with constant 1, so no counterexample exists.** It is exact for $\Xi_m$ and the petals. The proof is exact for $\pm1$ weights; general weights need round 3-W's bound for weighted $W$.
- **Proved:** realisable relation codes are exactly the column-weight-6, 4-cycle-free LDPC codes. Beating rate $3/8$ needs $\eta>t/8$, so large hyperedges (qubits in many blocks) or rank-deficient incidence.
  - The petal code $[12,2,8]$ gives exactly $180/29\approx6.21$.
  - $GQ(3,5)$ (64 blocks, $\eta\ge16$) is a record iff its junk rank is $\le23$. That needs $\eta+\tau\ge18$. Open.
- **Record unchanged: $120/19$, $c^\ast\le19/240$.** The mechanism's supremum lies in $[120/19,15/2)$ and is not decidable with section bounds. Dense packings make the question self-similar to $c^\ast>0$.
- **Next steps:**
  - compute $\eta$ exactly for $T_2^\ast(O)$, checking whether cubic words exist;
  - decide $\chi(Y)\in\{5,6,7\}$ via Lemma A on an elliptic section.

---

# Part 3 (coordinator follow-up: $\eta$ for $T_2^\ast(O)$, $\chi(Y)$, a recursion)

### Entry 11. $T_2^\ast(O)$ with $q=4$: $\eta=18$ exactly (Proved, hand computation)

Setup:
- Blocks are the points $z\in\mathbb F_4^3$.
- Hyperedges are the lines $x+\mathbb F_4d$ with $d\in O=\{e_1,e_2,e_3,(1,1,1),(1,\omega,\omega^2),(1,\omega^2,\omega)\}$.
- $O$ is a hyperoval: every triple has nonzero determinant. Two $e$'s plus one point leaves a nonzero coordinate. One $e_k$ plus two full points gives a $2\times2$ minor with distinct ratios. The three full points give a Vandermonde with $1,\omega,\omega^2$ distinct.
- $R=\{f:\mathbb F_4^3\to\mathbb F_2:\ \sum_{\lambda\in\mathbb F_4}f(x+\lambda d)=0\ \ \forall x,\forall d\in O\}$.

Write $f=\mathrm{Tr}(G)$ with $G$ a polynomial whose exponents are $\le3$. Then $\sum_\lambda\lambda^k=1$ if $3\mid k>0$ and $0$ otherwise. So the line sum is $\mathrm{Tr}$ of the $\lambda^{3},\lambda^6,\ldots$ coefficients of $G(x+\lambda d)$. The $\mathbb F_2$-degree of $z^k$ is $\sum\mathrm{wt}_2(k_i)$, and $\mathrm{Tr}(cz^k)=\mathrm{Tr}(c^2z^{2k})$ halves the monomial list.

**Degree $\le1$: 7 dimensions.** A line is a coset of a 2-dimensional $\mathbb F_2$-space, so affine functions sum to $0$ on it.

**Degree 2: 10 dimensions.**
- The line sum of a quadratic $f$ is $\beta_f(d,\omega d)$, where $\beta_f$ is its alternating form.
- The alternating forms on $\mathbb F_2^6$ split as $\mathrm{Tr}(\text{F}_4\text{-alternating})\oplus\mathrm{Tr}(\text{Hermitian})$, of dimensions $6+9$. The sum is direct: if $\mathrm{Tr}\beta=\mathrm{Tr}h$, then substituting $y\to\mu y$ gives $\beta=h^2$, which is conjugate-linear in $x$ unless $h=0$.
- $\mathrm{Tr}\beta(d,\omega d)=\mathrm{Tr}(\omega\beta(d,d))=0$ always. $\mathrm{Tr}\,h(d,\omega d)=h(d,d)\mathrm{Tr}(\omega^2)=h(d,d)$.
- With $h(x,x)=\sum a_iN(x_i)+\sum_{i<j}\mathrm{Tr}(b_{ij}x_i\bar x_j)$, the six values on $O$ are
  $$a_1,\ a_2,\ a_3,\ \ \Sigma a+\mathrm{Tr}(c_1\cdot b),\ \ \Sigma a+\mathrm{Tr}(c_2\cdot b),\ \ \Sigma a+\mathrm{Tr}(c_3\cdot b),$$
  with $c_1=(1,1,1)$, $c_2=(\omega^2,\omega,\omega^2)$, $c_3=(\omega,\omega^2,\omega)=c_1+c_2$. So the evaluation has rank 5, and the Hermitian kernel has dimension 4.
- Quadratic part: $6+4=10$.
- Cross-check: expanding the six bivectors $\ell_d\wedge m_d$ by hand shows that they sum to $0$, and that is the only relation.

**Degree 3: exactly 1 dimension, $\mathrm{Tr}(z_1z_2z_3)$.** The representatives are $z^{111},z^{112},z^{121},z^{211}$ and $z_i^3z_j$ ($i\ne j$): 10 $\mathbb F_4$-coefficients, 20 $\mathbb F_2$-dimensions. Their line sums are:
- $z_1z_2z_3\mapsto d_1d_2d_3$, a constant;
- $z_1z_2z_3^2\mapsto d_1d_3^2x_2+d_2d_3^2x_1$, and cyclically;
- $z_i^3z_j\mapsto N(d_i)x_j+d_i^2d_jx_i$.

The $x$-linear part must vanish identically.
- $d=e_1,e_2,e_3$ kill all six $z_i^3z_j$ coefficients.
- $d=(1,1,1)$ forces $c_{112}=c_{121}=c_{211}=c$.
- $d=(1,\omega,\omega^2)$ then gives $c(\omega^2+\omega)=c=0$.

What remains is $\mathrm{Tr}(c\,z_1z_2z_3)$, whose line sums are $\mathrm{Tr}(c)$ on the three full directions. For $c=1$ this is $0$, so it is a word. For $\mathrm{Tr}(c)=1$, a quadratic correction would need constant vector $(0,0,0,1,1,1)$, which has odd sum. But quadratic constants have even sum, because the bivectors sum to $0$. Impossible.

**Degree $\ge4$: none.** At $d=e_1$, the degree-4 monomials give line sums
$$\mathrm{Tr}(c\,x_2x_3),\quad \mathrm{Tr}(c'x_2x_3^2),\quad N(x_2),\quad N(x_3)$$
from $z_1^3z_2z_3$, $z_1^3z_2z_3^2$, $N(z_1)N(z_2)$ and $N(z_1)N(z_3)$; the others vanish. These are independent functions of degree 2 in $x$, so all coefficients vanish, and $e_2,e_3$ finish the job. Degrees 5 and 6 work the same way: at $d=e_i$, $N(z_i)N(z_j)z_k^a$ gives $N(x_j)x_k^a$.

**So $\eta=1+6+10+1=18$ and $\mathrm{rk}_2N=46$.**

**Consequences for the $T_2^\ast(O)$ tile** (64 blocks, 96 qubits, 960 edges).
- Theorem 9.1 gives $\chi(\text{junk})\ge\lceil(46-\tau)/2\rceil$, which is 23 when $\tau=1$ and 22 when $\tau\in\{2,3\}$.
- Beating $120/19$ needs $\chi\le23$, so **the decomposition would have to be within 0 or 1 of the section bound.**
- Best construction:
  - Let $P\notin O$ and let $L_1,L_2,L_3$ be its three secants to $O$. Put $K=\ker\mathrm{Tr}(c_1L_1)\cap\ker\mathrm{Tr}(c_2L_2)$, with $c_1L_1+c_2L_2\propto L_3$.
  - Every $D_d$ meets $K$ nontrivially, so the 4 cosets of $K$ are disjoint weight-16 words of $R$.
  - The $\Xi$ bound then gives $4\cdot7=28$, and $\mathrm{eff}\ge960/156\approx6.15$.
- Verdict (Plausible): **not a record.** No 3-flat lies in $R$: the image of a 3-dimensional $\mathbb F_2$-space in $PG(2,4)$ is a Fano-type set, and it cannot contain a hyperoval. The gap between 28 and 23 has no mechanism in sight.

### Entry 12. Veronese junk $Y$: Lemma A gives 5 again (Sketch)

**Lemma A with $L_0=L_Z$.** $\mathrm{supp}\,Y=15$, so it suffices to bound $\chi(\Pi_{\pm X^q}g)\ge5$ for all $q\ne0$. $\Pi_{+X^q}g$ is, up to a $\lvert+\rangle$ factor, the pushforward $\pi_*g$ to $\mathbb F_2^{10}/\langle q\rangle$.
- Since $Y$ has no 4-relations, at most one pair $y_1+y_2=q$ merges.
- The new relations are the sets $S$ with $\sum_Sy=q$, which adds at most one dimension.

Cases:
- **$q$ not a difference:** 15 points, $\eta'\le5$. Theorem 9.1 gives $\lceil(10-\tau)/2\rceil$, which is 5 when $\tau=1$ and 4 when $\tau\in\{2,3\}$.
- **$q=y_1+y_2$:**
  - With the $+$ sign, 14 points with one doubled, $\eta'=5$ (the sets $C_a\setminus\{y_1,y_2\}$ become relations), so the bound is $\ge4$.
  - With the $-$ sign, 13 points, and the bound is again $\ge4$.

So Lemma A plus section bounds yields $1+4=5$. **This does not reach 6.** Deciding $\chi(Y)$ needs a genuine rank-4 exclusion for the projected 14-point states, which are the same kind of problem one size smaller.

**Graph tools do not apply (Proved).** Junk that is a graph layer, even via pushforward (Entry 13), needs $R\supseteq$ the cycle code of a graph on the same index set. The matroid of $Y$ (points up to affine structure) is $PG(3,2)$. Its relation code, the simplex code, is not the cycle code of any graph, since a cycle code's matroid is cographic and $PG(3,2)$ has an $F_7$ minor. Only subgraph codes fit: $C_8$ plus a forest gives 7, and $\theta(4,4,4)$ plus a forest gives $5+2=7$.

**Status: $5\le\chi(Y)\le7$, undecided.** The $PG(3,2)$ tile beats the record only at $\chi(Y)=5$.

### Entry 13. The recursion: junk as a pushforward of a graph layer (Proved), and why it stops after one level

**Lemma 13.1 (cut designs).** Let $G$ be a graph with $m$ edges. Let $U_1,\dots,U_s\subseteq V(G)$ be such that:
- every edge lies in exactly 6 of the cuts $\delta(U_i)$;
- any two edges lie together in at most one of them.

Put $B_e=\{i:e\in\delta(U_i)\}$, a 6-subset of $[s]$. Then:
- (i) the $B_e$ pairwise share $\le1$ element, so $\Gamma_G:=\bigcup_eK_6(B_e)$ is a tile on $s$ vertices with $15m$ edges;
- (ii) the junk is $\sum_e\delta_{1_{B_e}}=M_*\Psi_G$ for the linear map $M:e_v\mapsto\mu_v:=\sum_i[v\in U_i]e_i$, with no collisions;
- (iii) so $\chi(\Psi_{\Gamma_G})\le2m+\chi(\Psi_G)$ and $\mathrm{eff}(\Gamma_G)\ge\dfrac{15}{2+1/\mathrm{eff}(G)}$.

*Proof.* $\mu_a+\mu_b=\sum_i([a\in U_i]+[b\in U_i])e_i=\sum_i[ab\in\delta(U_i)]e_i=1_{B_{ab}}$. The $B_e$ are distinct because two edges share at most one cut but each lies in 6. So $M$ maps the $m$ edge points bijectively onto the junk, and Lemma 1.1(b) applies. $\square$

**Consistency check.** $L(K_{2,2,2,2})$ is the case $G=C_8$ with $U$ ranging over the 24 arcs whose cut is a chosen pair of edges ($K_{2,2,2,2}$ tells which pairs). Then $\chi(C_8)=3$ gives $15/(2+3/8)=120/19$. ✓

**Girth is forced (Proved).** A cut meets every cycle evenly, so cycles of $G$ map to junk relations, and Lemma 3.1 gives girth$(G)\ge7$. Directly: in a triangle $efg$, each of the 6 cuts through $e$ contains $f$ or $g$, so $e$ shares $\ge3$ cuts with one of them.

**The recursion and its fixed point.** Let $\varepsilon_7:=\sup\{\mathrm{eff}(G):\text{girth}(G)\ge7,\ G\text{ admits a cut design}\}$. Then
$$c^\ast\ \le\ \Phi:=\frac{2+1/\varepsilon_7}{30}.$$
- If the junk level could use *all* graphs, $\varepsilon=\mathrm{eff}^\ast$, then $x=15x/(2x+1)$ gives the fixed point $x=7$, i.e. $c^\ast=1/14$. That is the self-similar dream.
- **It is blocked.** Girth $\ge7$ graphs contain no $K_5$ or $K_6$, so the sieve step cannot be applied at the junk level. $\Phi$ does not depend on $c^\ast$, and the recursion terminates after one step.
- Known girth $\ge7$ mechanisms are only disjoint even cycles, giving $\lceil m/2\rceil-\mu$ with $\mu\le m/8$. This gives $\varepsilon_7\ge8/3$, attained by $C_8$.

**Conditional cap.** Route 9's Conjecture 6.1 says $\chi(G)=\lceil m/2\rceil-\mu$ for graphs without $K_{3,3}$ or $K_5-e$, which covers all girth $\ge7$ graphs. Under it, $\varepsilon_7=8/3$ asymptotically, and **the "$K_6$ sieves + graph-pushforward junk" mechanism is capped at exactly $120/19$.** So Conjecture 22.A follows from route 9's Conjecture 6.1 *within this mechanism*.

**Precise open question (Q7).** Is there a girth $\ge7$ graph with $\chi(\Psi_G)<3m/8$?
- Test case: the Tutte–Coxeter graph (girth 8, $m=45$). The bounds are $7\le\chi\le23-\mu$, where $\mu$ is the number of edge-disjoint 8-cycles ($\le5$; I did not verify that 5 is attained).
- $\chi\le16$ would give $\mathrm{eff}(G)=45/16$. Together with a cut design, that would give $15/(2+16/45)=675/106\approx6.37$, a new record.
- Cut designs for bipartite cubic $G$ need each edge in 6 cuts with pairwise $\le1$ overlap. I did not construct one.

## Summary 3

- **Proved (hand computation): $\eta=18$ for $T_2^\ast(O)$, $q=4$.**
  - The degree parts contribute $7+10+1+0$. The quadratic part comes from the $\mathrm{Tr}$(alternating) $\oplus$ $\mathrm{Tr}$(Hermitian) splitting, with Hermitian evaluation rank 5 on $O$.
  - There is exactly one cubic word, $\mathrm{Tr}(z_1z_2z_3)$, and no words of degree $\ge4$.
  - The section bound is 22–23 against a best construction of 28 (four disjoint weight-16 cosets), giving $\mathrm{eff}\ge6.15$. **It is not a record** unless the junk rank is within 1 of the section bound (Plausible: no).
- **Veronese $\chi(Y)$: still $5\le\chi(Y)\le7$.** Lemma A with section bounds reproduces 5. The matroid is $PG(3,2)$, which is not cographic, so graph tools do not reach $Y$. The $PG(3,2)$ tile is a record only if $\chi(Y)=5$.
- **Proved: the recursion lemma (13.1).**
  - A cut design on a graph $G$ gives a tile with $\mathrm{eff}\ge15/(2+1/\mathrm{eff}(G))$, whose junk is $M_*\Psi_G$.
  - $L(K_{2,2,2,2})$ is the case $G=C_8$.
  - $G$ must have girth $\ge7$.
  - The unrestricted fixed point would be $x=7$, i.e. $c^\ast=1/14$. But girth $\ge7$ graphs have no sieves, so **the recursion terminates after one level**: $c^\ast\le(2+1/\varepsilon_7)/30$.
- **Conditional:** route 9's Conjecture 6.1 implies $\varepsilon_7=8/3$, and hence that this mechanism is capped at exactly $120/19$. That is evidence for Conjecture 22.A.
- **The one open lever (Q7):** a girth $\ge7$ graph with $\chi(\Psi_G)<3m/8$, plus a cut design, would beat $120/19$. For example, Tutte–Coxeter with $\chi\le16$ would give $6.37$.

---

# Part 4 (coordinator follow-up: both sides of Q7)

### Entry 14. Construction side: Tutte–Coxeter and cubic girth-8 graphs

**14.1 Tutte–Coxeter $TC$ = incidence graph of $GQ(2,2)$ (Proved counts).** It has $v=30$, $m=45$, is cubic with girth 8, and $\eta=m-v+1=16$.
- Every even-size Eulerian subgraph has $\ge8$ edges, so $\mu\le\lfloor45/8\rfloor=5$.
- The $\mu$-mechanism therefore gives at best $\chi\le23-5=18$, i.e. rate $0.4>3/8$. A record needs $\chi\le16$.
- The section bound (Thm 9.1) gives $\chi\ge\lceil(29-\tau)/2\rceil$, where $\tau$ is the minimum number of spanning-tree edges meeting all 16 fundamental cycles. That is 14 if $\tau=1$, and less for larger $\tau$ (I did not compute $\tau$). The route-9 form $\lceil m/2\rceil-\eta$ gives 7.
- **So $\max(7,\lceil(29-\tau)/2\rceil)\le\chi(\Psi_{TC})\le23-\mu$, and a record needs a mechanism beating disjoint cycles by $\ge2$ terms.**

**14.2 Where such a mechanism would have to come from (Proved constraints).**
- **Rank-1 pieces.**
  - $\Lambda_2\cap(\text{2-flat})$ with 4 edges is a $C_4$, excluded by girth.
  - A $d$-flat meets the edge set in a subgraph $H$ with hull dimension $v_H-c_H-[H\text{ bipartite}]\le d$. For $d\le5$ and girth $\ge7$, $H$ is a forest, so $\lvert E(H)\rvert\le d+1$.
  - So a rank-1 piece carries at most $d+1$ edges on $2^d$ points. For $d\ge2$ it carries aux points that must be cancelled.
- **Rank-2 level-set pieces.**
  - On a $d$-flat these have $\ge3\cdot2^{d-3}$ points, but carry at most $d+1$ edges for $d\le5$ (at most $d+2$ once a cycle fits, $d\ge6$).
  - Only $d=4$ has one aux point (the E piece, 5 edges plus 1 aux).
  - This is exactly the junk calculus of Entry 5.2. **Graph edges of girth $\ge7$ behave exactly like $K_6$ junk:** relations have length $\ge7$, and the affine ones have length $\ge8$.
- **Consequence.** Every cluster of E/P/line pieces joined in a tree through aux points covers the edge set of an even Eulerian subgraph and costs $\ge L/2-1$ for $L$ edges. For $TC$ this reproduces $\ge$ (disjoint cycles). Beating $\mu$ needs aux points shared by 4 pieces, or junk points covered 3 times with values $1,1,-1$, or genuinely large pieces. None fits $TC$ by hand. I checked the shapes E,E,P,P around one aux point (P–P sharing is a 6-relation, excluded) and E,P,P,P (same exclusion).

**14.3 Cut design for $TC$ (Sketch, negative).**
- Stars $\delta(v)$ contain every pair of adjacent edges. If stars are used, every further cut must be an induced matching (each vertex has $\le1$ crossing edge), and each edge needs 4 more cuts.
- Counting pairs, $\sum_i\binom{\lvert\delta_i\rvert}2\le\binom{45}2=990$ with $\sum_i\lvert\delta_i\rvert=270$, which forces mean cut size $\le8.3$.
- I did not find a design. It is moot anyway: without $\chi(\Psi_{TC})\le16$ the tile would reach only $15/(2+18/45)=6.25$.

### Entry 15. Cap side: Conjecture 6.1 for girth $\ge7$ is a super-linear lower bound in disguise

**15.1 What the two-sided bound can prove (Proved).** For girth $\ge7$, Theorem 9.1 (applied to edge points, with a spanning tree as the basis) and route 9's upper bound give
$$\Big\lceil\frac{m-\eta-\tau}2\Big\rceil\ \le\ \chi(G)\ \le\ \Big\lceil\frac m2\Big\rceil-\mu .$$

Conjecture 6.1 therefore holds whenever the two sides meet. Cases where they do:
- **Forests** ($\eta=\mu=0$).
- **Unicyclic graphs with an even cycle** ($\eta=\mu=\tau=1$): $\lceil(m-2)/2\rceil=m/2-1$ with $m$ even. With an odd cycle, $\mu=0$ and $\eta_{\rm even}=0$, so both sides are $\lceil m/2\rceil$.
- **Thetas with $m$ even and an even cycle, e.g. the petals** ($\eta=2$, $\tau=1$, $\mu=1$): $\lceil(m-3)/2\rceil=m/2-1$.
- **More generally, whenever $\eta_{\rm even}+\tau\le2\mu+1$.**

Here $\eta$ means the even part of the cycle space, i.e. the affine relations. Odd cycles give linear relations only.

So Conjecture 6.1 holds for girth $\ge7$ graphs whose even cycle space is "almost disjoint". It fails to follow as soon as $\eta\gg\mu$.

**15.2 Why $\eta\approx\mu$ is false for the relevant graphs (Proved).**
- Girth $\ge7$ does not force $\eta\approx\mu$.
  - Every even Eulerian subgraph has $\ge8$ edges, so $\mu\le m/8$.
  - But $\eta\ge m-v$, which is $\Theta(m)$ as soon as the average degree exceeds 2 by a constant.
- For the girth-8 incidence graphs of $GQ(q,q)$: $v=2(q+1)(q^2+1)$, $m=(q+1)^2(q^2+1)$, and $\eta/m=1-2/(q+1)+o(1)$.
- So the section bound is only about $v/2$, while Conjecture 6.1 predicts about $3m/8$.

**15.3 Barrier (Proved as an implication).** Conjecture 6.1 for the $GQ(q,q)$ incidence graphs, or even $\chi(\Psi_G)\ge(3/8-\epsilon)m$ on them, implies
$$\chi(\Psi_{G_q})\ \ge\ c\,v^{4/3}\qquad(v=\text{number of qubits}),$$
a **super-linear stabilizer-rank lower bound for an explicit family with $0/1$ amplitudes.** Round 21's brief and route 8's survey record no such bound. The only super-linear exact-rank bound is Mehraban–Tahmasbi's, for $T^{\otimes m}$ via Haar counting, and it does not apply to $0/1$ states. The same holds for any dense girth $\ge7$ family ($m\gg v$).

So **capping the sieve-plus-graph-junk mechanism at $120/19$ is at least as hard as a super-linear lower bound.** This is the same kind of barrier as $c^\ast>0$ itself, one level down, and it confirms the self-similarity. The cap cannot be proved with route 9's tools, since they are exact only when $\eta\lesssim2\mu$.

**15.4 A cap that does hold (Proved).** Suppose the tile's graph $G$ has $\eta_{\rm even}+\tau\le2\mu+1$. This covers every $G$ whose cycle space has an edge-disjoint basis, including all cacti. Then $\chi(\Psi_G)=\lceil m/2\rceil-\mu\ge3m/8$, so $\mathrm{eff}(G)\le8/3$, and Lemma 13.1 tiles give $\le120/19$.

**Precise status.**
- For Lemma-13.1 tiles, Conjecture 22.A (low confidence) reduces to $\varepsilon_7=8/3$. This is a reduction, not an equivalence: the junk is a pushforward of $\Psi_G$, so it could be cheaper than $\Psi_G$.
- That in turn is implied by, and morally equivalent to, a super-linear lower bound for dense girth-8 layers.
- I lean towards $\varepsilon_7=8/3$ being true but unprovable now. No sub-$3/8$ mechanism for girth $\ge7$ exists in any calculus I tried.

## Summary 4

- **(a) Construction side: no record.**
  - Tutte–Coxeter: $m=45$, $\eta=16$, $\mu\le5$, so $\chi(\Psi_{TC})\le23-\mu$ (18 if 5 disjoint 8-cycles exist) and at least $\max(7,\lceil(29-\tau)/2\rceil)$. A record needs $\le16$, i.e. two terms beyond disjoint cycles.
  - **Proved:** on girth $\ge7$ edge sets, every flat of dimension $\le5$ carries a forest, so at most $d+1$ edges. Pieces are therefore exactly the E/P/line pieces of the junk calculus: **graph edges of girth $\ge7$ are "junk-like"**.
  - Tree clusters reproduce the disjoint-cycle count. I found no multi-cover or shared-aux configuration fitting $TC$. The cut design for $TC$ was not constructed; it is moot without $\chi\le16$.
- **(b) Cap side.**
  - **Proved:** Conjecture 6.1 holds for girth $\ge7$ graphs with $\eta_{\rm even}+\tau\le2\mu+1$: forests, unicyclic graphs, even thetas, cacti. For these, $\mathrm{eff}\le8/3$, and the Lemma-13.1 tiles are $\le120/19$.
  - **Proved (barrier):** girth $\ge7$ does not force $\eta\approx\mu$. $GQ(q,q)$ incidence graphs have $\eta/m\to1$ and $\mu\le m/8$. Conjecture 6.1 on them implies $\chi\ge c\,v^{4/3}$, a super-linear lower bound for an explicit $0/1$ state, beyond all known techniques.
  - So the mechanism cap at $120/19$ is the self-similar image of $c^\ast>0$, and it is not provable with route-9 tools.
- **Status:** the record stays $120/19$ ($c^\ast\le19/240$). Conjecture 22.A (low confidence) reduces, within sieve-plus-graph-junk tiles, to $\varepsilon_7=8/3$.
- **Most useful next step:** a hand or computer rank test on a small dense girth $\ge7$ layer ($TC$ is the smallest cubic girth-8 graph) for a decomposition below $\lceil m/2\rceil-\mu$.


**10.3 Supremum of the mechanism.**
- Within "$K_6$ sieves plus junk killing" we have $\mathrm{eff}=15/(2+\rho)$, and Theorem 9.1 gives $\rho\ge\tfrac12-\eta/t$.
- For every *bounded* configuration family with $\eta/t\le\epsilon$, this caps $\mathrm{eff}\le15/(2.5-\epsilon)$.
- The supremum over all configurations is **not determined by current tools**: it lies in $[120/19,\,15/2)$. Both ends are consistent with every proved statement.
- The upper end $15/2$ would need junk rate $\to0$, i.e. $\chi_6(\mathcal S)=o(b)$ for dense packings. That is the weight-6 analogue of $c^\ast=0$. I expect it to be false, for the same reason we expect $c^\ast>0$.
