# Route 27: can deep structures buy pieces of a Dicke layer?

Status: COMPLETE. (A) negative: no deep tile beats $3/16$. (B) answered: depth is nearly free, $f_e(n)\le\chi+n/2+2e$, so deep-specific lower bounds are equivalent to $c^*_2>0$. (C) best deep ($e^{\min}=4$) decompositions found: 5, 6, 6, 7 pieces at $n=5..8$; the $n=7$ one is rigid and matches $\chi(D^7_2)\le6$. The layer-4/5/6 record tiles are lattice-deep. Cards S1140 to S1144.

## 0. Setup and notation

$t=\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$; a *graph tile* is $\mathbf 1_{E(G)}$ for a graph $G$ on $m$ vertices (points $e_u+e_w$, $uw\in E(G)$), and $r(G)=\chi(\mathbf 1_{E(G)})$. Depth: presented depth $-\min v_\varpi(c_i)$ of a decomposition with independent pieces, and lattice depth $e^{\min}(V,t)$ ([[S0100]]), computed as the least $e$ with $\varpi^et\in L_S(V)$ (`emin_in_span` of `scripts/r29_06_layer.py`, re-implemented box-safe in `scripts/r29_27_lib.py`). Adding pieces to $V$ never raises $e^{\min}$ ($L_S$ grows), so a deep decomposition must be deep from the start.

**Tiling principle** (S0309, S0310, S0312): $c^*_2\le r(G)/|E(G)|$ for every graph $G$ (asymptotic $G$-decompositions of $K_n$), and $\chi(D^n_2)\le c^*_2\binom n2+o(n^2)$. Record $3/16$ from $G_{16}=K_6+$pendant edge. So (A) at $k=2$ asks for a graph $G$ with $r(G)/|E(G)|<3/16$, i.e. $\ge22,27,33,38,43$ edges with $4,5,6,7,8$ pieces. Any such $G$ is a new record (a card).

## 1. The layer-$4,5,6$ records are already deep

The records $c^*_4\le9/256$, $c^*_5\le1/64$, $c^*_6\le27/4096$ of [[S0312]] come from the tensor products $G_{16}\otimes G_{16}$, $G_{16}\otimes G_{36}$, $G_{16}^{\otimes3}$ of the two depth-2 tiles (the $k$-uniform hypergraph tile is $\mathbf 1_{E_1}\otimes\mathbf 1_{E_2}$ on disjoint vertex sets). Their coefficients are $\pm\frac14$ and $\pm\frac18$, so they are presented-deep. They are also lattice-deep:

**Computed 1.1** (`scripts/r29_27_tiles.py`, exact). The spans of $G_{16}$ (7 qubits) and $G_{36}$ (8 qubits) are rigid: $|\Sigma|=3=M$, exponents $[0,0,2]$, $e^{\min}=2$. The span of $G_{16}\otimes G_{16}$ (14 qubits, 9 pieces, 256 edges) and of $G_{16}\otimes G_{36}$ (15 qubits, 9 pieces, 576 edges) has $K=17$ atoms, $|\Sigma|=9$, exponents $[0^4,2^4,4]$, $a_{\max}=4$ and $e^{\min}(V,t)=4$.

**Proved 1.2.** $e^{\min}$ of the span of $G_{16}^{\otimes3}$ (the $c^*_6$ tile, 27 pieces) is $6$; more generally a tensor product of $j$ rigid depth-$2$ tiles with unique bases has $e^{\min}=2j$. *Proof.* Rigidity is multiplicative ([[S0123]]); for rigid spans with unique bases $e^{\min}(V\otimes V',t\otimes t')=-\min v(c)-\min v(c')$ ([[S0124]]); induct, using Computed 1.1 for the factors. $\square$

So at layers $4,5,6$ the cheapest known tiles are lattice-deep. By Note 6g of the Dicke series (quoted in [[S0312]]) these products are the best bounds available from the known ingredients for $k\le6$. The small witnesses at $k=4$ are more expensive per edge: $D^8_4$ costs $3/70\approx0.0429$ (depth $2$, [[S0725]]) and $D^9_4$ costs $6/126$ (depth not computed, [[S0370]]), against $9/256\approx0.0352$. The depth here is *product depth* (sieve-tower mechanism, [[S0125]]): each factor is shallow. At $k=2$ the analogous product is $W_a\otimes W_b$ (edges of $K_{a,b}$), whose factors have depth $0$, so it gives nothing deep (and its rate $1/4$ is worse than $3/16$, [[S0319]], [[S0320]]).

## 2. (A) Deep character-family tiles at $k=2$ (Section 2)

Family: pieces $(-1)^{\sigma\cdot\Phi}\mathbf 1_A$, $\sigma\in\mathbb F_2^j$, on one flat $A$, $\Phi=(q_1,\dots,q_j)$ quadratic; for a set $C$ of cells, $\mathbf 1_{\Phi\in C}\mathbf 1_A=\sum_\sigma\hat g(\sigma)(-1)^{\sigma\cdot\Phi}\mathbf 1_A$ uses $|\mathrm{supp}\,\hat g|$ pieces with presented depth $2j-v_2$ of $\hat g$; $j=1$ is the tile mechanism (depth 2), $j\ge2$ is deliberately deep (the $V_4$ cell mechanism of [[S0940]]). Weight-2 points in $C$-cells are the edges; every other point in $C$-cells is an *extra*, removed by two-point pieces ($|b\rangle+|b'\rangle$ for two extras, $|f\rangle-|b\rangle$ with a new pendant edge $f$).

Cost model (an upper bound, every record re-verified exactly by `r29_27_verify.py`): pieces $=|\mathrm{supp}\,\hat g|+\lceil X/2\rceil$, edges $=E+(X\bmod2)$; rate $=$ pieces/edges; target $<3/16$. With $j=2$ and $|C|$ odd there are $4$ main pieces, so beating $3/16$ needs $E\ge22$ with $X=0$, or $E\ge26$ with $X\le2$; with $j=3$ ($\le8$ pieces) $E\ge43$, so $A$ must have $\ge10$ vertices. A flat of dimension $d$ meets $\Lambda_2$ in at most $\binom d{\le2}$ points, and $E_v$ (dimension $v-1$, $\binom v2$ weight-2 points) is essentially the densest choice.

**Sanity (Computed).** At $j=1$ on $E_6\subset\mathbb F_2^7$ the annealer recovers rate $3/16$ (the quadric $\binom{|x|}2$, $E=15$, $X=1$, i.e. $G_{16}$) from random starts (`r29_27_cf.py tile 7 5 1 60000 2 3 0 E`). Quadrics are parametrised in ambient coordinates, so a move changes the edges through one pair or one vertex. A first version in flat coordinates did not recover $3/16$.

**Sketch 2.1** (why $j=2$ on $E_8$ with $q_1=\binom{|x|}2$ fails). On $E_8$ the cell $\{q_1=1\}$ is the weight-$2$ and weight-$6$ points ($28+28$). For a single cell $\{q_1=1,q_2=\beta\}$, write $q_2=\sum_{H}x_ax_b+\ell+c$ and $\delta_a=\deg_H(a)\bmod2$. Then $q_2(\mathbf 1+y)=q_2(\mathbf 1)+q_2(y)+\delta_a+\delta_b+c$ for $y=e_a+e_b$. Put $\tau=q_2(\mathbf 1)+c$. A pair with $\delta_a+\delta_b=\tau$ puts $y$ and $\mathbf 1+y$ both in or both out (one edge and one extra, or nothing). A pair with $\delta_a+\delta_b\ne\tau$ puts exactly one of them in. So $E\le\#\{\delta_a+\delta_b\ne\tau\}+s$ and $X\ge s$, where $s$ counts the "both in" pairs. The opposite-type pairs number $o(8-o)\le16$ ($\tau=0$) or $\binom o2+\binom{8-o}2$ ($\tau=1$, $o$ odd-degree vertices), which is $\le21$ unless $o\in\{0,8\}$. Then the rate is $\ge4/21$ if $X=0$ and $\ge(4+\lceil X/2\rceil)/(22+X)\ge5/24$ if $X\ge1$, both $>3/16$. In the remaining case (all degrees even, $\tau=1$) $E+X=28$. $X=0$ forces $H$ to be a switching of $K_8$ (namely $K_{P,P^c}$ or $K_P\cup K_{P^c}$), and the even-degree and $\tau=1$ conditions are then incompatible by a parity count. $X=1$ forces $H$ to be such a switching plus or minus one edge, which is again incompatible. So $X\ge2$ and the rate is $\ge5/26>3/16$. A cell set with $|C|=3$ contains both $q_1=0$ cells, hence all $72$ points of weight $0,4,8$. So this family never beats $3/16$, and the annealer's best in it is $5/22$ (below).

**Computed 2.2** (box, `r29_27_cf.py` tile mode, presented depth $\ge4$ required). Best rates found: $j=2$ on $E_8$: $5/22\approx0.227$ ($E=22$, $X=2$); $j=2$ on $E_9$: $9/30=0.30$; $j=3$ on $E_{10}$ (9 restarts, stopped): $14/28=0.50$. The random-flat runs (tile mode `t8R`, layer mode `n5R`) had an aliasing bug: `State.dump` returned the live `rows` list, so stored records drifted. Every printed record is still verified as printed, but the search itself was compromised, so those runs were stopped and are not used. The bug is fixed in `r29_27_cf.py` (`rows=list(self.rows)`); fixed-flat modes E and F never move rows and are unaffected. None comes near $3/16=0.1875$. This is a heuristic search over one natural family of deep tiles, so it is evidence, not a theorem: **no deep single-flat character tile beats the shallow record**, and no new value of $c^*_2$ or of $\chi(D^n_2)$, $7\le n\le12$, came out of route 27.

## 3. (B) Depth is nearly free at the layer: gluing a deep gadget

**Lemma 3.1** (restriction to a flat). Let $R\subseteq\mathbb F_2^n$ be an affine flat and $V=V_0\oplus V_R$ with $V_0,V_R$ stabilizer-spanned, $\mathrm{supp}\,V_R\subseteq R$, $\mathrm{supp}\,V_0\cap R=\emptyset$. Then $e^{\min}(V,t)\ge e^{\min}(V_R,t\mathbf 1_R)$ for every $t\in V$. **Proved.** For $u\in\Sigma(V)$ write $u=v_0+v_R$; then $u\mathbf 1_R=v_R\in V_R$, and $u\mathbf 1_R$ is $0$ or a stabilizer state (support $\mathrm{supp}\,u\cap R$ is a flat, the phase restricts to a Clifford phase). So restriction to $R$ maps $L_S(V)$ into $L_S(V_R)$, and $\varpi^et\in L_S(V)$ gives $\varpi^et\mathbf 1_R\in L_S(V_R)$; $e^{\min}(V,t)$ is the least such $e$ (Nakayama, [[S0101]]; same mechanism as [[S0586]]). $\square$ (With nested hyperplane splits, equality $e^{\min}(V,t)=\max$ over the parts holds by [[S0543]] after an affine change of coordinates; only $\ge$ is used.)

**Theorem 3.2** (deep decompositions at near-optimal cost). Let $n\ge7$, $L\ge1$ with $a(L):=L+3+\lceil\log_2(L+1)\rceil\le n-2$, and let $r'$ be the size of any decomposition of $D^{n-1}_2$ with linearly independent pieces (e.g. an optimal one). Then there is a decomposition of $\mathbf 1_{\Lambda_2}$ on $n$ qubits with $r'+\lceil(n-5)/2\rceil+4L+2$ linearly independent pieces whose span $V$ has $e^{\min}(V,\mathbf 1_{\Lambda_2})\ge2(L+1)$. With the $V_4$ gadget instead ($n\ge6$): $r'+\lceil(n-6)/2\rceil+4$ pieces and $e^{\min}\ge4$. Consequently, writing $f_e(n)=\min\{\dim V:\mathbf 1_{\Lambda_2}\in V,\ e^{\min}(V,\mathbf 1_{\Lambda_2})\ge e\}$,
$$\chi(D^n_2)\le f_e(n)\le\chi(D^{n-1}_2)+\lceil\tfrac{n-5}2\rceil+2e-2\le\chi(D^n_2)+\tfrac n2+2e\qquad(4\le e\le2(L_{\max}(n)+1),\ e\text{ even}),$$
with $L_{\max}(n)=\max\{L:a(L)\le n-2\}=n-5-\log_2n+O(1)$, so every even depth up to $2n-2\log_2n-O(1)$ is available.

*Proof* (**Proved**, given [[S0663]]). Coordinates $0,\dots,n-1$. Let $R=\{x_{n-1}=1,\ x_0+x_1+x_2+x_3=1\}$, a flat of dimension $n-2$. A weight-2 point of $R$ has $x_{n-1}=1$ and one more coordinate $i$, which must lie in $\{0,1,2,3\}$; so $R\cap\Lambda_2=\{e_{n-1}+e_i:i\le3\}$, four points with $\sum\ne0$, i.e. affinely independent. Gadget: the non-degenerate two-strand chain of the [[S0662]] example ($m=L+3$, levels coded in binary on $\lceil\log_2(L+1)\rceil$ coordinates, the encoding of `scripts/r29_03_halving.py` used for the exact checks of S0663), on $a(L)$ qubits, with $M=4L+2$ pieces, target $t_L=\pm\mathbf 1_{Z_L\times L}$, $Z_L$ two disjoint non-coplanar lines, and $e^{\min}(V_{\rm ch},t_L)=2(L+1)$ (S0663). An affine injection $\phi:\mathbb F_2^{a(L)}\to R$ with $\phi(Z_L\times L)=R\cap\Lambda_2$ exists (map one point and the three independent differences, extend a basis; $\dim R\ge a(L)$), and push-forward along $\phi$ is a lattice isomorphism onto its image (stabilizer states of the image span live on $\phi(\mathbb F_2^a)$ and pull back). Remaining pieces, all outside $R$: a decomposition of $\mathbf 1_{\Lambda_2(n-1)}\otimes|0\rangle$ in $\{x_{n-1}=0\}$ ($r'$ pieces) and the $n-5$ points $e_{n-1}+e_i$, $4\le i\le n-2$, in two-point states inside $\{x_{n-1}=1,\ x_0+\dots+x_3=0\}$. The pieces are independent (three disjoint-support families, each independent). Lemma 3.1 gives $e^{\min}(V,t)\ge e^{\min}(\phi_*V_{\rm ch},\mathbf 1_{R\cap\Lambda_2})=2(L+1)$. The $V_4$ version uses $R=\{x_{n-1}=1,\ x_0+\dots+x_4=1\}$ (dimension $n-2\ge4$), whose five layer points are the image of the affinely independent cell $(1,1)$ of $V_4$ (Computed 3.3), $e^{\min}(V_4,\mathbf 1_{\rm cell})=4$. Last inequality: $\chi(D^{n-1}_2)\le\chi(D^n_2)$ ([[S0314]]). $\square$

**Corollary 3.4** (what (B) can and cannot say). A lower bound "every decomposition of $\mathbf 1_{\Lambda_2}$ of lattice depth $\ge e$ has $\ge f(n,e)$ pieces" holds with $f=\chi(D^n_2)$ trivially, and *no* $f$ larger than $\chi(D^n_2)+n/2+2e$ is true. In particular "depth $\ge4$ forces $\ge Cn^2$ pieces" is **equivalent** to $\chi(D^n_2)\ge Cn^2-O(n)$, i.e. to the positivity of the second layer constant ([[S0338]]), and no argument specific to deep decompositions can be easier than that. Combined with [[S0620]] ($k=2$: $M\,D_2(a_N+e+2)\ge\binom n2$), every optimal decomposition is either of depth $\ge e_0$ or has $\ge\binom n2/D_2(a_N+e_0+1)$ pieces, while Theorem 3.2 shows deep ones are never more than $O(n+e)$ more expensive than optimal.

**Remark 3.5** (every layer; **Proved**, same proof). For $k\ge2$ take $R=\{x_{n-1}=\dots=x_{n-k+1}=1,\ x_0+x_1+x_2+x_3=1\}$ (dimension $n-k$); $R\cap\Lambda_k$ is again four affinely independent points, and $\mathbf 1_{\Lambda_k}$ minus them splits over the fibres $\{x_{n-1}=\dots=x_{n-j}=1,\ x_{n-1-j}=0\}$ ($0\le j\le k-2$, target $\Lambda_{k-j}$ on $n-1-j$ coordinates) and the pairs of the last fibre, all outside $R$. So for $a(L)\le n-k$
$$f^{(k)}_{2(L+1)}(n)\le\sum_{j=0}^{k-2}\chi(D^{n-1-j}_{k-j})+\lceil\tfrac{n-k-3}2\rceil+4L+2\le\chi(D^n_k)+O_k(n^{k-1})+4L+2 .$$
Reading against [[S0620]]: a span of dimension $K$ containing $\mathbf 1_{\Lambda_k}$ must have depth $\gtrsim\frac2{k^2}nK^{-1/k}$, and Remark 3.5 shows that the converse direction carries no information: depth up to about $2n$ costs only $O_k(n^{k-1})+2e$ pieces over the optimum. Depth is a necessary feature of cheap decompositions, never a cost.

## 4. (C) Deep decompositions at n = 5..8 vs the shallow optimum

**Computed 3.3** (`scripts/r29_27_glue.py gadgets amax`, exact). The four cells of $V_4$ ([[S0940]]) have sizes $5,3,3,5$ and affine ranks $3,2,2,4$; each has $e^{\min}(V_4,\mathbf 1_{\rm cell})=4$ ($|\Sigma|=4$, exponents $[0,2,2,4]$). The two-strand chains of the S0662 example with binary level coding: $L=1$ ($a=5$, $M=6$): $|\Sigma|=6$, exponents $[0^5,4]$, $e^{\min}(V,\mathbf 1_{Z_1\times1})=4$; $L=2$ ($a=7$, $M=10$): $|\Sigma|=12$, $[0^9,6]$, $e^{\min}=6$; $L=3$ ($a=8$, $M=14$): identity checked, $e^{\min}$ not recomputed (S0663 gives $8$). In each case the telescoped sum is $(-1)^L\mathbf 1_{Z_L\times L}$, $Z_L$ two non-coplanar lines.

**Computed 4.1** (`scripts/r29_27_glue.py v4n6 v4n7 chain1n7 amax`, exact identity at all points, exact $\Sigma$ and $e^{\min}$):

| config | $n$ | pieces | $K$ | $\lvert\Sigma\rvert$ | exponents | $e^{\min}(V,t)$ | shallow optimum |
|---|---|---|---|---|---|---|---|
| $D^5_2$ + $V_4$ cell in $\{x_5=1\}$ | 6 | 6 | 7 | 10 | $[0,0,2,2,2,4]$ | 4 | $\chi=3$ ([[S0371]]) |
| $D^6_2$ + $V_4$ + 1 point | 7 | 8 | 9 | 12 | $[0^4,2,2,2,4]$ | 4 | $\chi\in\{5,6\}$ |
| $D^6_2$ + chain $L=1$ + 1 pair | 7 | 10 | 12 | 10 | $[0^8,2,4]$ | 4 | $\chi\in\{5,6\}$ |
| $D^7_2$ (6 own pieces) + $V_4$ + 1 pair | 8 | 11 | 12 | 11 | $[0^7,2,2,2,4]$ | 4 (box, `r29_27_glue_v4n8.log`) | $\chi\in\{5,6\}$ |

The $n=8$ shallow part is my own six-term decomposition $D^6_2\otimes|0\rangle+W_6$-pairs on $\{x_7=0\}$ (no private witness used). Identities at $n=9,10$ with chains $L=2,3$ ($M=22,31$, presented depth $6,8$) are exact (`r29_27_glue.py chain2n9 chain3n10`); their lattice depth $\ge6,8$ is Theorem 3.2 (5^M enumeration out of reach).

**Computed 4.2** (single-flat character families with pair corrections, `scripts/r29_27_deep.py`, box; each candidate rebuilt and verified exactly by `r29_27_verify.build`, then $\Sigma$ and $e^{\min}$ computed exactly). Search space: $A=\mathbb F_2^n$, $A=E_n$ (even weight) or random flats, $j=2$ real quadrics in ambient coordinates, all four cells non-empty, cell set $C$ with $|C|$ odd, residual points paired into two-point states.
- $n=5$, $A=\mathbb F_2^5$: 4000 candidates with $\le7$ pieces. Histogram of $(M,e^{\min})$: $(5,4)$: 5; $(6,0)$: 2; $(6,2)$: 6; $(6,4)$: 222; $(7,0)$: 121; $(7,2)$: 217; $(7,4)$: 3427. **Five pieces suffice at $n=5$.** Example: $q_1=x_0x_3+x_1+x_1x_2+x_1x_4+x_2x_3+x_4+1$, $q_2=x_0+x_1+x_2x_3+x_2x_4+x_3+x_4+1$ on $\mathbb F_2^5$. The cell $\{q_1=0,q_2=1\}$ is exactly $8$ of the $10$ edges ($X=0$), so $\mathbf 1_{\Lambda_2}=\frac14\sum_\sigma\pm(-1)^{\sigma\cdot(q_1,q_2)}+(\text{one two-point state for the 2 missing edges})$. Exact: $K=5$, $|\Sigma|=5$ (rigid), exponents $[0,0,2,2,4]$, $e^{\min}=4$ (laptop re-verification `r29_27_verify.py - '<json>' amax`, the first `"M": 5` line of the log). Rigid example with $M=6$: $|\Sigma|=6$, exponents $[0,0,0,2,2,4]$, $K=8$, rate $3/5$. It is the record $\{q_1=x_0+x_0x_1+x_1+x_1x_4+x_2x_3+x_3x_4+1,\ q_2=x_0+x_0x_3+x_0x_4+x_1+x_1x_3+x_2+x_2x_3+1,\ C=\{(0,1)\}\}$, i.e. the `"mask": 4` line with `"c": [1, 1]` of `logs/r29_27_deep_n5F.log`, re-verified on the laptop by `r29_27_verify.py - '<json>' amax`.
- $n=5$, $A=E_5$ (laptop, 1225 candidates, $\le6$ pieces): no candidate with $e^{\min}\ge4$; all collapse to $e^{\min}\le2$ through extra rays. (The random-flat run `n5R` is void, see Computed 2.2.)
- $n=6$, $A=\mathbb F_2^6$: 34 candidates with $\le6$ pieces, 32 of them with $e^{\min}=4$ at $M=6$, one rigid. $A=E_6$: 2998 candidates, $\ge238$ with $e^{\min}=4$ at $M=6$ (250 rigid ones when last polled), none at $M=5$. A rigid $E_6$ record ($K=8$, exponents $[0,0,0,2,2,4]$, $E=12$, $X=0$) was re-verified on the laptop.

**Computed 4.3** (follow-up runs, box). $n=6$, $A=\mathbb F_2^6$, $\le5$ pieces (`n6F5`: 80 restarts): 31 candidates, all $e^{\min}=2$. $n=6$, $j=3$ (`n6F3`): 1759 candidates; 694 at $M=5$, all $e^{\min}=2$; 1065 at $M=6$, all $e^{\min}=4$. $n=7$, $A=\mathbb F_2^7$, $\le7$ pieces (`n7F`): no candidate at all within the cost bound. $n=7$, $A=E_7$ (`n7E`, $\le7$ pieces): 3000 candidates, $\ge716$ with $e^{\min}=4$, of which $\ge484$ have **$M=6$**, none $M=5$.

Example at $n=7$ (rigid): $A=E_7$, the cell $\{q_1=1,q_2=0\}$ of two quadrics (ambient coordinates, the first $M=6$ record of `logs/r29_27_deep_n7E.log`) is exactly $18$ of the $21$ edges with no extra point. One two-point state and one point mass add the other three edges. Exact (laptop, `r29_27_verify.py - '<json>' amax`): identity at all $128$ points, $K=7$, $|\Sigma|=6$, exponents $[0,0,0,2,2,4]$, $e^{\min}(V,t)=4$. So **$\chi(D^7_2)\le6$ is attained by a lattice-deep decomposition with a rigid span**. If $\chi(D^7_2)=6$, this $V$ is a rank-attaining span of a Dicke layer with $e^{\min}(V,t)=4$, alongside the depth-2 six-term witness of [[S0726]]. The depth of an optimal decomposition of a layer is then not determined by the layer (compare the worst-case form [[S0381]]), while $e^{\min}(t)\le2$ ([[S0727]]) is unaffected. If $\chi(D^7_2)=5$, it says nothing about optimal spans.

$n=8$, $A=E_8$, $\le7$ pieces (`n8E`): 35 candidates, all with $M=7$ and $e^{\min}=4$. Example: the first `DEEP` line of `logs/r29_27_deep_n8E.log` (cell with $25$ edges and $3$ extras, $3$ missing edges, six residual points in three pairs). Laptop re-verification: identity at all $256$ points, $K=11$, $|\Sigma|=11$, exponents $[0^4,2,2,4]$, $e^{\min}=4$. This beats the glued $11$. With $j=3$ quadrics (`n7E3`, $\le6$ pieces; `n8E3`, $\le7$ pieces) the deep records at $n=7$ again have $M=6$ ($\ge698$, none at $M=5$), and at $n=8$ none has $M\le6$. A dedicated $n=7$, $\le5$-piece run on $E_7$ (`n7E5`, 100 restarts of 60000 steps) never reached cost $5$, so this family gives no five-term decomposition of $D^7_2$ at any depth: no new value of $\chi(D^7_2)$. (Jobs `n7E`, `n7E3`, `n8E3` were still running their exact checks at hand-back; the counts above are lower bounds from the logs.)

**Summary of (C)** (best deep decomposition built, $e^{\min}(V,t)\ge4$ exactly computed unless noted):

| $n$ | shallow optimum $\chi(D^n_2)$ | best deep $M$ found | lower bound for deep $M$ |
|---|---|---|---|
| 5 | 2 (unique, $e^{\min}=2$) | 5 (single flat + 1 pair, rigid) | 4 |
| 6 | 3 (unique, $e^{\min}=2$) | 6 (glue; single flat, rigid) | 4 |
| 7 | 5 or 6 | 6 (two quadrics on $E_7$ + 2 corrections, rigid) | 5 |
| 8 | 5 or 6 | 7 (two quadrics on $E_8$ + 3 pairs) | 5 |

Lower bounds: a span of dimension $\le3$ has $a_{\max}\le2$ ([[S0183]]), and $e^{\min}\le a_{\max}$; at $n=5,6$ the optimal decompositions are unique and of depth $2$ ([[S0371]], [[S0721]], [[S0722]]), and $\chi\ge5$ at $n=7,8$. So deep costs at least $2$ and $1$ extra pieces at $n=5,6$, and at most $3,3,1,2$ extra pieces at $n=5,\dots,8$ (at $n=7$: $0$ extra if $\chi(D^7_2)=6$; at $n=8$: $1$ extra if $\chi(D^8_2)=6$). Asymptotically the extra cost is $O(n+e)$ (Theorem 3.2).


## 5. Commands and logs

Scripts (all mine, public mathematics; exact arithmetic for every claim): `scripts/r29_27_lib.py` (helpers, $e^{\min}$ via Smith exponents, imports `r26_04_amax.py`), `r29_27_tiles.py`, `r29_27_glue.py`, `r29_27_cf.py` (annealer), `r29_27_verify.py` (exact rebuild + lattice report of an annealer record), `r29_27_deep.py` (collector), `r29_27_dbg.py` (sign check of the chain).

Laptop:
- `uv run --with numpy python scripts/r29_27_tiles.py tile16 tile36`
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_27_tiles.py p44 p45 > attacks/round29-depth/logs/r29_27_tiles.log 2>&1 &` (peak RSS 0.24 GiB)
- `uv run --with numpy python scripts/r29_27_glue.py gadgets v4n6 v4n7 chain1n7 amax`
- `uv run --with numpy python scripts/r29_27_glue.py v4n8 chain2n9 chain3n10`
- `uv run --with numpy python scripts/r29_27_verify.py - '<json>' amax` for the $n=5$ and $n=6$ records of Computed 4.2
- `uv run --with numpy python scripts/r29_27_cf.py tile 7 5 1 60000 2 3 0 E` (sanity: finds $3/16$, the $G_{16}$ tile, at $j=1$)

Box (`~/stabrank-research/logs/`, for the coordinator to fetch):
- `r29_27_deep_n5F.log`: `r29_27_deep.py 5 5 2 20000 40 11 4 7 F 4000`
- `r29_27_deep_n5R.log`: `r29_27_deep.py 5 4 2 20000 40 15 4 6 rand 3000`
- `r29_27_deep_n6E.log`: `r29_27_deep.py 6 5 2 20000 40 12 4 6 E 3000`
- `r29_27_deep_n6F.log`: `r29_27_deep.py 6 6 2 20000 40 13 4 6 F 3000`
- `r29_27_cf_t8E.log`, `r29_27_cf_t9E.log`, `r29_27_cf_t10E3.log`, `r29_27_cf_t8R.log`: `r29_27_cf.py tile 10 7 2 400000 30 21 4 E`, `tile 11 8 2 400000 30 22 4 E`, `tile 12 9 3 400000 30 23 4 E`, `tile 11 8 2 400000 30 24 4 rand`
- `r29_27_glue_v4n8.log`: `r29_27_glue.py v4n8 amax` (result: $K=12$, $|\Sigma|=11$, $[0^7,2,2,2,4]$, $e^{\min}=4$)
- follow-ups (after the `rows` fix): `n6F5`: `r29_27_deep.py 6 6 2 40000 80 31 4 5 F 3000`; `n6F3`: `6 6 3 40000 40 34 4 6 F 2000`; `n7F`: `7 7 2 40000 60 32 4 7 F 3000`; `n7E`: `7 6 2 40000 60 33 4 7 E 3000`; `n7E5`: `7 6 2 60000 100 42 4 5 E 3000`; `n7E3`: `7 6 3 40000 60 44 4 6 E 2000`; `n8E`: `8 7 2 40000 60 41 4 7 E 3000`; `n8E3`: `8 7 3 40000 40 43 4 7 E 2000` (logs `logs/r29_27_deep_<name>.log`)

## 6. Proposed cards (cards-27/)

- S1140 (theorem, proved): the record tiles of S0312 at layers 4, 5, 6 are lattice-deep ($e^{\min}=4,4,6$). The tiles $G_{16}$, $G_{36}$ are rigid with $e^{\min}=2$.
- S1141 (lemma, proved): the gadget lemma (restriction to a flat; Lemma 3.1).
- S1142 (theorem, proved, priority high): deep decompositions at near-optimal cost at every layer (Theorem 3.2, Remark 3.5).
- S1143 (theorem, proved, priority high): $\lim f^{(k)}_e(n)/\binom nk=c^*_k$ for every fixed $e$. "Depth $\ge4$ forces $Cn^2$ pieces" is equivalent to $c^*_2>0$.
- S1144 (computation): exact deep decompositions at $n=5,\dots,8$ (5, 6, 6, 7 pieces) against the shallow optimum, including the rigid six-piece depth-4 decomposition of $D^7_2$.

No card settles an existing one. S1142 and S1143 bear on [[S0727]]: they show that "the layer's depth stays at $0$ or $2$" can only hold for rank-attaining spans.

## Hand-back

Status: COMPLETE. Every number below is exactly verified. Three box collectors (`n7E`, `n7E3`, `n8E3`) were still running their exact checks at hand-back; they can only add records.

**Results.**
1. **Proved/Computed (S1140).** The record tiles at layers $4,5,6$ (products of $G_{16}$, $G_{36}$; $c^*_4\le9/256$, $c^*_5\le1/64$, $c^*_6\le27/4096$) are lattice-deep, with $e^{\min}=4,4,6$. They are cheaper per edge than the known small shallow witnesses (e.g. $D^8_4$). So at $k\ge4$ the cheapest known structures are deep, by product depth (sieve-tower mechanism).
2. **Proved (S1141, S1142).** Depth is nearly free at every layer. Glue a two-strand chain ($4L+2$ pieces, $e^{\min}=2L+2$, S0663) into a flat $R$ that meets $\Lambda_k$ in four affinely independent points, and decompose the rest off $R$. The result is a span containing $\mathbf 1_{\Lambda_k}$ with $e^{\min}\ge2L+2$ and dimension $\chi(D^n_k)+O_k(n^{k-1})+4L+2$. At $k=2$: $f_e(n)\le\chi(D^n_2)+n/2+2e$ for every even $e$ up to about $2n-2\log_2n$.
3. **Proved (S1143), answering (B).** For every fixed $e$, $f^{(k)}_e(n)/\binom nk\to c^*_k$. "Depth $\ge4$ forces $\ge Cn^2$ pieces" is equivalent to $c^*_2>0$ (S0338). No lower bound specific to deep decompositions can beat $\chi+O(n+e)$. With S0620: depth is a necessary symptom of cheapness, never a cost.
4. **Computed (S1144), answering (C).** Best deep ($e^{\min}=4$ exactly) decompositions: $n=5$: 5 pieces; $n=6$: 6; $n=7$: 6; $n=8$: 7. The shallow optima are $2$, $3$, $\{5,6\}$, $\{5,6\}$. Lower bounds for deep: $4,4,5,5$. Rigid deep spans exist at $n=5$ (exponents $[0,0,2,2,4]$, two quadrics on $\mathbb F_2^5$ plus one pair), $n=6$ and $n=7$. The $n=8$ record is two quadrics on $E_8$ plus three pairs. At $n=7$ the cell of two quadrics on $E_7$ is exactly $18$ of the $21$ edges. If $\chi(D^7_2)=6$, this is a rank-attaining layer span with $e^{\min}(V,t)=4$, the first deep optimal-size span at a Dicke cell (S0726 saw only depth $\le2$).
5. **Computed, negative (A).** The annealer over deep single-flat character tiles ($j=2,3$ quadrics, $|C|$ odd, pair corrections) found best rate $5/22$ ($j=2$ on $E_8$). Sketch 2.1 proves that the natural subfamily on $E_8$ with $q_1=\binom{|x|}2$ cannot go below $5/26$. No improvement of $3/16$, of $c^*_k$, or of $\chi(D^n_2)$ for $7\le n\le12$.

**For the dichotomy.** The upper-bound side is answered: deep spans containing a layer exist at essentially optimal dimension. So the route-01 depth inequality cannot be inverted by showing that deep decompositions are costly. Any exchange-route upper bound on depth must use rank-attainment (S0727 asks it for optimal spans) or the target, as route 07 argues. The layer-$4$ records and the $n=7$ six-piece span show that record-size decompositions can be deep. Since $e^{\min}(t)$ is a minimum over rank-attaining spans, this alone does not contradict S0727. It would only do so if every near-optimal decomposition at $k\ge4$ were product-like. Testing that needs the span of a whole tiled decomposition, not just a tile.

**Next steps.** (i) Compute $e^{\min}$ of the span of a decomposition of $\mathbf 1_{\Lambda_4}$ that uses several product tiles together. This shows whether product depth survives when tiles overlap off the layer. (i') Decide $\chi(D^7_2)$: if it is $6$, Computed 4.3 is a deep rank-attaining layer span. (ii) Exhaust 4- and 5-dimensional spans at $n=5$ to decide whether $f_4(5)\in\{4,5\}$. (iii) Search graph tiles with $r(G)\le5$ and $\ge27$ edges in multi-flat families; this is the only way left for (A).

**Needs from other routes.** A referee for S1142/S1143. Check in particular that S0663 is stated for the binary level coding used here (my exact checks cover $L=1,2$).
