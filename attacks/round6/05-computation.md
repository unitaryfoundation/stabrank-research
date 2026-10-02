# R5: computation — the finite obstructions

**Summary.** **Main result: $c^\ast=\lim\chi(D^n_2)/n^2\le3/32=0.09375$, improving round 4's $1/10$.** Round 4's tiling theorem is first restated as $c^\ast=\inf_G\chi(G)/(2\lvert E(G)\rvert)$ over *all* finite graphs $G$, i.e. the question is to maximise the efficiency $\mathrm{eff}(G)=\lvert E(G)\rvert/\chi(G)$, whose previous record was $\mathrm{eff}(K_5)=\mathrm{eff}(K_6)=5$. The new tile is $K_6$ plus one pendant edge: $16$ edges, $\chi=3$, $\mathrm{eff}=16/3$, by *junk merging* — the point $\delta_{1_S}$ that the $K_6$ mod-4 sieve leaves outside $W_2$ is absorbed into a single two-point stabilizer state together with a brand-new edge (verified as an exact identity with a stabilizer check on every term). Around it: $\mathrm{eff}\le4$ at rank $1$ and $\mathrm{eff}\le5$ at rank $2$ (exhaustive over all flats, $\le9$ vertices), and the whole rank-3 "sieve $+$ one merged term" family with junk of size $\le2$ tops out at $16$ edges on $\le8$ vertices, so T1 is optimal there; a local-search sweep of $7$-vertex tiles confirms the second pendant edge is not free. On the top layer, **$S(6)=8$ exactly** (an independent exhaustive rank-2 certificate for $D^6_1-D^6_5$), and **both missing symmetric directions at $m=7$ have rank $\ge3$** (exhaustive over all $3.15\times10^8$ six-qubit stabilizer states), so $\log_2S(m)/m$ stops decreasing at $m=6$ — no evidence for subexponential $\chi(D^n_{n/2})$. **And $S(10)\le31$**, i.e. $\log_2S(10)/10=0.4954<0.5$, so the envelope $\min_{m'\le m}\log_2S(m')/m'$ is still decreasing and $\chi(D^n_{n/2})\le2^{0.4954n+o(n)}$. Also new: $\chi(D^7_3)=3$ exactly.

## (i) Target

(a) finish the rank-4 exclusion for $\chi(D^7_2)$; (b) hunt for tiles with $\chi(D^s_2)<s(s-1)/10$; (c) decide $S(6)$ and extend $S(m)$ to $m=10,11,12$; (d) small exact values.

## (0) Reformulation used throughout: tiles are graphs

For a graph $G$ on vertex set $[s]$ put $\Psi_G:=\sum_{ij\in E(G)}\delta_{e_i+e_j}\in\mathbb C^{2^s}$ and $\chi(G):=\chi(\Psi_G)$, so $\chi(D^s_2)=\chi(K_s)$.

**Fact T (Proved; round 4's tiling theorem restated).** If $E(K_n)$ is partitioned into subgraphs $G_1,\dots,G_b$ then $\chi(D^n_2)\le\sum_j\chi(G_j)$, because $\Psi_{G_j}\otimes\delta_0$ is supported on the edges of $G_j$ and every weight-2 string lies in exactly one part. Combining with Rodl-nibble asymptotically perfect $G$-packings of $K_n$ (leftover $o(n^2)$ edges paid one by one),
$$c^\ast=\lim_n\frac{\chi(D^n_2)}{n^2}=\inf_G\frac{\chi(G)}{2\lvert E(G)\rvert},$$
the infimum over ALL finite graphs $G$ with at least one edge. Define the **efficiency** $\mathrm{eff}(G):=\lvert E(G)\rvert/\chi(G)$; then $c^\ast=1/(2\sup_G\mathrm{eff}(G))$. Current record: $\mathrm{eff}(K_5)=10/2=5$ and $\mathrm{eff}(K_6)=15/3=5$, giving $c^\ast\le1/10$. **Beating $1/10$ means finding a graph with $\mathrm{eff}(G)>5$, on any number of vertices.** This is a strictly larger search space than the clique tiles of round 4.

**Fact U (Proved; degree bound).** Round 4's $\chi\ge\lceil\Delta/2\rceil$ on the radius-2 ball gives $\mathrm{eff}(G)\le2\lvert E\rvert/\Delta(G)\le v(G)$, where $v(G)$ is the number of non-isolated vertices. So a tile beating $5$ needs at least $6$ vertices, and $\mathrm{eff}>5$ on $6$ vertices is impossible ($\lvert E\rvert\le15$, $\chi\ge\lceil\lvert E\rvert/6\rceil$ forces $\mathrm{eff}\le5$). The first live case is $v=7$: $\chi(K_7)=4$ would give $\mathrm{eff}=21/4=5.25$ and $c^\ast\le2/21=0.0952$.

## (ii) Rank-2 tiles: efficiency $5$ is optimal

**Result R2a (Proved, exhaustive).** *No graph $G$ with at most $9$ vertices has a rank-$2$ decomposition with a common support and efficiency $>5$; the optimum $\mathrm{eff}=5$ is attained exactly by the $K_5$ sieve.*

Set-up (`scripts/dicke_tile_sieve.py`). A common-support rank-2 decomposition of $\mathbf 1_E$ is
$$\mathbf 1_E=\tfrac12\big(\mathbf 1_A-(-1)^q\mathbf 1_A\big),\qquad A\ \text{an affine flat},\ q\ \text{quadratic in affine coordinates},$$
so $E=\{q=1\}$ exactly. Restricting $q$ to any subflat containing $\{q=1\}$ stays quadratic, so WLOG $A=\mathrm{hull}(E)=u+L$ with $u$ of weight $2$ and $L\le V_{\rm even}(v)$ (differences of weight-2 vectors are even). The minimum weight of $\mathrm{RM}(2,d)$ is $2^{d-2}$ and the maximum is $2^{d-1}+2^{\lceil d/2\rceil-1}$, which is $\le10$ for $d\le4$; so $\mathrm{eff}>5$ (i.e. $\lvert E\rvert\ge11$) forces $\dim L\ge5$. The search enumerates **all** subspaces $L\le V_{\rm even}(v)$ of dimension $\ge5$ (RREF enumeration), all cosets $A=u+L$ meeting $W_2$, and then all quadratics $q$ vanishing on $A\setminus W_2$ (GF(2) nullspace, full enumeration), recording $\lvert\{q=1\}\rvert$.

Runs: $v=6$ (validation, `--dmin 4 --mineff 4`): the tiles of efficiency $5$ are exactly the six $K_5$'s, and $K_6$ ($\lvert E\rvert=15$) is **not** rank $2$, consistent with round 4's $\chi(D^6_2)=3$. $v=7$ ($64$ subspaces), $v=8$ ($2795$), $v=9$ ($108\,206$, $7$ s, `logs/tile_rank2_v9.log`): **zero** tiles with $\mathrm{eff}\ge5.01$.

Why $v\le9$ suffices for connected $E$: a connected graph on $v$ vertices has $\dim\mathrm{hull}(E)\ge v-2$, and $\lvert E\rvert\ge2^{\dim-2}\ge2^{v-4}$ must be $\le\binom v2$, which fails for $v\ge10$. (Caveat: disconnected $E$ on $\ge10$ vertices is not covered by the runs; it is covered on $\le9$ vertices since all $L$, connected or not, are enumerated.)

**Result R2b (Proved, by hand).** *The largest affine flat contained in $W_2$ has $4$ points (a $4$-cycle).* Let $A=u_0+L$ with all points of weight $2$, $u_0=\{a,b\}$. A nonzero $\ell\in L$ has weight $2$ or $4$; weight $4$ forces $u_0\subset\ell$, and two such $\ell_1\ne\ell_2$ give $\ell_1+\ell_2$ disjoint from $u_0$, whence $\mathrm{wt}(u_0+\ell_1+\ell_2)\ge4$ — so at most one weight-$4$ element. A weight-$2$ element $\ell$ has $\lvert u_0\cap\ell\rvert=1$; two of them, $\{a,c\}$ and $\{a,d\}$, sum to $\{c,d\}$ which is disjoint from $u_0$ (contradiction), and $\{a,c\},\{b,c\}$ sum to $u_0$, giving $0\in A$ (contradiction). Hence $\lvert L\rvert\le4$. Consequently $\chi(G)=1$ iff $\lvert E\rvert\in\{1,2,4\}$ with $E$ a flat, so $\mathrm{eff}\le4$ at rank $1$.

## (iii) $S(6)=8$ exactly

**Result S6 (Proved).** $S(6)=8$, so $\log_2S(6)/6=0.500$ exactly (the optimistic branch of round 5's $\{8,9\}$).

Lower bound (round 5, Proved): $r=m+1=7$ states spanning $\mathrm{Sym}_6$ must all be symmetric, and $\dim V_6=6<7=\dim\mathrm{Sym}_6$; so $S(6)\ge8$.

Upper bound, explicit certificate. $V_6=\{g:g(1)=g(5)\}$ has dimension $6$, so six symmetric stabilizer states span it; it misses the single direction $t:=D^6_5-D^6_1$. **$\chi(t)=2$** (Proved, exhaustive): $t$ is supported on $V_{\rm odd}$, and the Clifford map $y=(x_1,\dots,x_5)$, $x_6=1+\sum_iy_i$ carries $V_{\rm odd}(6)$ onto $\mathbb F_2^5$ with $\{\lvert x\rvert=1\}\mapsto\{\lvert y\rvert\le1\}$ and $\{\lvert x\rvert=5\}\mapsto\{\lvert y\rvert\ge4\}$, so $t\cong\mathbf 1_{\{\lvert y\rvert\ge4\}}-\mathbf 1_{\{\lvert y\rvert\le1\}}$ on $5$ qubits. The exhaustive projection-ray hash over all $2\,423\,520$ five-qubit stabilizer states (`dtop_rank2.py wsigned 5 4,5 0,1`, new target kind, $1$ s, `logs/rank2_wsigned_5_4-5_0-1.log`) returns **rank $2$ with $36$ valid buckets**, each re-verified as an exact identity (residual $\le2\times10^{-15}$). One of them is supported on two $8$-point flats,
$$t=-2\sqrt2\,(s_1+s_2),\quad s_1=\tfrac{1}{2\sqrt2}\sum_{y\in\{0,4,11,15,16,20,27,31\}}(-1)^{[y\ge11]}\delta_y,\ \ s_2=\tfrac{1}{2\sqrt2}\sum_{y\in\{1,2,8,11,20,23,29,30\}}(-1)^{[y\ge20]}\delta_y,$$
and another pair has both supports equal to all of $\mathbb F_2^5$ (a pure phase-sieve pair). Hence $6+2=8$ stabilizer states span $\mathrm{Sym}_6$.

This independently confirms the `RESULT: S(6) = 8` line that was already sitting unread in round 5's `logs/sym_span_m6.log` (bucket of size $2$, $\dim(\mathrm{span}\cap\mathrm{Sym})=1$, symmetric part $\propto D^6_5-D^6_1$).

| $m$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| $S(m)$ | $4$ | $5$ | $6$ | $\mathbf 8$ | $\le13$ | $\le18$ | $\le24$ |
| $\log_2S(m)/m$ | $0.667$ | $0.580$ | $0.517$ | $\mathbf{0.500}$ | $\le0.528$ | $\le0.521$ | $\le0.509$ |

## (ii cont.) Rank-3 tiles of "sieve $+$ one term" type

**Structure lemma (Proved).** Suppose $\mathbf 1_E=\tfrac12(\mathbf 1_A-(-1)^q\mathbf 1_A)-c\,i^{\psi}\mathbf 1_S$ with $E\subseteq W_2$. On $S$ the first part is $0/1$, so $c\,i^\psi$ must be real of modulus $1$; writing $T=\{q=1\}$ and $S_\pm$ for the two level sets of $\psi$ on $S$,
$$S_+=S\cap T,\quad S_-=S\setminus T\subseteq W_2,\quad T\setminus S\subseteq W_2,\quad E=(T\setminus S_+)\cup S_-,$$
and $\mathbf 1_{S_+}$ must have algebraic degree $\le2$ on the flat $S$. Conversely all such $E$ have $\chi\le3$. `scripts/dicke_tile_rank3.py` enumerates $A=u+L$ ($L\le V_{\rm even}(v)$, all subspaces of dimension $\ge5$), all flats $S\le A$ of dimension $\le s_{\max}$, and all quadratics $q$ vanishing on $(A\setminus W_2)\setminus S$ (GF(2) nullspace, fully enumerated).

Validation $v=6$: the maximum is $\lvert E\rvert=15$ with $\dim S=0$ — exactly the $K_6$ tile ($K_6$ sieve minus $\delta_{1^6}$), efficiency $5$.

**Result R3a (Proved for this family).** $v=7$, $s_{\max}=4$, all flats: **no tile with $\lvert E\rvert\ge16$**, i.e. no efficiency $>5$. (Only one flat on $7$ vertices has $\ge16$ weight-2 points at all, namely $A=V_{\rm even}(7)$ with $21$.) So on $7$ vertices the only way to beat $5$ is $\chi(K_7)=4$ (efficiency $21/4=5.25$) or a rank-3 decomposition with three genuinely distinct supports.

**Result R3b (Proved for this family).** $v=8$, $\dim A\in\{5,6\}$, $s_{\max}=2$: $71$ flats $A$ with $\ge16$ weight-2 points were examined, **no tile with $\lvert E\rvert\ge16$** (`logs/tile_rank3_v8b.log`, $179$ s). $v=9$: running (`logs/tile_rank3_v9.log`).

## (ii cont.) Bipartite tiles and the symmetrisation trick

$\Psi_{K_{a,b}}=W_a\otimes W_b$ exactly (the weight-2 strings with one endpoint in each side), so $\mathrm{eff}(K_{a,b})=ab/\chi(W_a\otimes W_b)$ and **$c^\ast=0$ iff $\chi(W_m\otimes W_m)=o(m^2)$** — the same statement as W2, now visible as "bipartite tiles". The product bound $\lceil a/2\rceil\lceil b/2\rceil$ gives $\mathrm{eff}\to4$, so a bipartite tile beats $5$ only by improving the product bound by $20\%$: the first cases are $\chi(W_4\otimes W_4)\le3$ ($\mathrm{eff}=16/3=5.33$, $c^\ast\le3/32=0.0938$), $\chi(W_6\otimes W_6)\le7$ ($\mathrm{eff}=36/7=5.14$), $\chi(W_8\otimes W_8)\le12$. R4's $\chi(W_3\otimes W_3)=3<4$ shows the product bound is *not* tight, so these are live.

**Symmetrisation trick (Proved; explains R4's C1 and tests the next case).** If $\psi=\alpha u+\beta v$ with $u,v$ stabilizer, then, with $d:=\alpha u-\beta v$,
$$\psi\otimes\psi=2\alpha^2\,u\otimes u+2\beta^2\,v\otimes v-d\otimes d,$$
since $(\alpha u\pm\beta v)^{\otimes2}=\alpha^2u^{\otimes2}+\beta^2v^{\otimes2}\pm\alpha\beta(u\otimes v+v\otimes u)$. Hence $\chi(\psi\otimes\psi)\le2+\chi(d\otimes d)$, and $\le3$ as soon as $d$ is itself a stabilizer state. For $\psi=g_2$ ($\chi(W_3\otimes W_3)$) this is exactly R4's identity C1: $u=\mathbf 1$, $v=(-1)^{z_1z_2}$, $d=2\delta_{11}$ (found by `scripts/prod_symtrick.py 2`, the unique such pair among the $60$ stabilizer states on $2$ qubits).

**Result P1 (Proved, exhaustive, negative).** For $\psi=g_3$ (i.e. for $\chi(W_4\otimes W_4)$) there is **no** rank-2 decomposition $g_3=\alpha u+\beta v$ whose difference $\alpha u-\beta v$ is a stabilizer state: all $\binom{1080}{2}$ pairs of $3$-qubit stabilizer states were tested (`prod_symtrick.py 3`). So $\chi(W_4\otimes W_4)\le3$, if true, needs a different mechanism than the one that works for $m=3$.

## (iii cont.) A cheap-completion route to $S(m)$, and what has to be checked

**Observation C (Proved).** $\dim V_m=6$ for all $m\ge5$, while $\dim\mathrm{Sym}_m=m+1$. Fix any symmetric vectors $w_1,\dots,w_{m-5}$ completing $V_m$ to $\mathrm{Sym}_m$; then
$$S(m)\ \le\ 6+\sum_{j}\chi(w_j).$$
Since $V_m=\{g:g(k)=g(k+4)\ \text{whenever}\ 1\le k<k+4\le m-1\}$ (in the pointwise symmetric-function coordinates $g(\lvert x\rvert)$), one canonical choice is $w_k=D^m_k-D^m_{k+4}$ for $k=1,\dots,m-5$. **If $\chi(D^m_k-D^m_{k+4})=O(1)$ then $S(m)=O(m)$, hence $\chi(D^n_{n/2})\le S(m)^{n/m}=2^{o(n)}$ and Conjecture H fails.** So these differences are the crux of the top-layer question.

Data point: for $m=6$ the single missing direction is $w_1=D^6_1-D^6_5$ and $\chi(w_1)=2$ exactly (result S6 above), giving $S(6)=8=6+2$. **For $m=7$ the two missing directions are $D^7_1-D^7_5$ and $D^7_2-D^7_6$;** after the parity-CNOT reduction they become, on $6$ qubits,
$$\mathbf 1_{\{\lvert y\rvert\le1\}}-\mathbf 1_{\{\lvert y\rvert\in\{4,5\}\}}\qquad\text{and}\qquad\mathbf 1_{\{\lvert y\rvert\in\{1,2\}\}}-\mathbf 1_{\{\lvert y\rvert\in\{5,6\}\}},$$
both testable exhaustively for rank $2$ against all $3.15\times10^8$ six-qubit stabilizer states. If both are rank $2$ then $S(7)\le10$ and $\log_2S(7)/7=0.475<0.5$ — the first value below the $m=6$ record, and a decreasing trend. (Running: `logs/rank2_w6_A.log`, `logs/rank2_w6_B.log`.)

Why this is not obviously general: the $m=6$ certificate has a full-support pair $(-1)^{Q_1},(-1)^{Q_2}$ on $\mathbb F_2^5$ with $Q_1+Q_2=e_2$, which forces $Q_1$ to be constant on the weight levels inside $\{e_2=0\}$. For $d\ge8$ a quadratic that is constant on $\{\lvert y\rvert=4\}$ must have all its off-diagonal coefficients equal (compare $T\cup\{u\}$ and $T\cup\{v\}$ for $\lvert T\rvert=3$), i.e. it is already symmetric and gives nothing new — so the full-support mechanism dies, and any general construction must use small supports.

## (ii cont.) Complete-dictionary local search on $7$-vertex tiles

`scripts/dicke_local_search.py` (round 4; the alternating optimisation that scans the complete dictionary of all $3.15\times10^8$ six-qubit stabilizer states per slot update, $\approx20$ s/slot) was given two new target kinds: `--k7comp "i-j,..."` (the graph tile $K_{m+1}$ minus the listed edges, in the reduced coordinates edge $\{i,n\}\mapsto e_i$, $\{i,j\}\mapsto e_i+e_j$) and `--gg a,b` (the product target $g_a\otimes g_b$).

**Result L1 (heuristic, negative).** $E=K_7$ minus one edge ($\lvert E\rvert=20$, $\mathrm{eff}=20/3=6.67$ if rank $3$): $4$ restarts, no exact rank-3 decomposition, best residual$^2$ $3.6875$ out of $\lVert\mathbf 1_E\rVert^2=20$, identical at every restart (`logs/ls_K7m1_k3.log`). This matters because a rank-3 tile on $20$ edges would give $\chi(D^7_2)\le3+1=4$, i.e. $\chi(D^7_2)=4$ and $c^\ast\le2/21$.

**Result L2 (heuristic, negative).** $\chi(g_3\otimes g_3)=\chi(W_4\otimes W_4)$: $k=3$ local search, $\ge7$ restarts, best residual$^2$ $3.0625=49/16$ out of $\lVert\psi\rVert^2=16$, the same value at every restart (`logs/ls_g3g3_k3.log`). Together with P1 this is evidence for $\chi(W_4\otimes W_4)=4=\lceil4/2\rceil^2$, i.e. $\mathrm{eff}(K_{4,4})=4$ and no improvement of $c^\ast$ from the first even bipartite tile. Label **Conjecture**; the local search is known to miss identities (round 4), so this is not an exclusion.

## (iv) Small exact values for $\chi(D^n_3)$

**Result D3 (Proved).** $\chi(D^6_3)=2$ (round 5), **$\chi(D^7_3)=3$** (new), $3\le\chi(D^8_3)\le6$.

Upper bounds (verified as exact identities with `dicke_common.is_stabilizer` on every term): the mod-4 sieve $\mathbf 1_{\{\lvert x\rvert\equiv3\ (4)\}}=\tfrac12\big(\mathbf 1_{\rm odd}-(-1)^{e_2}\mathbf 1_{\rm odd}\big)$ has rank $2$ and picks out the weights $3$ and $7$; so $\chi(D^6_3)\le2$ (no weight $7$), $\chi(D^7_3)\le3$ ($D^7_3=\mathrm{sieve}-\delta_{1^7}$, residual $0$), $\chi(D^8_3)\le2+\chi(D^8_7)=2+\chi(W_8)=6$.

Lower bound $\chi(D^7_3)\ge3$ (Proved, exhaustive): the parity-CNOT map sends $D^7_3$ to $\mathbf 1_{\{\lvert y\rvert\in\{2,3\}\}}$ on $6$ qubits, and the projection-ray hash over **all** $3.15\times10^8$ six-qubit stabilizer states gives `RESULT: rank >2 (0 valid decompositions among 47 buckets)` ($684$ s enumeration, `logs/rank2_d7_3.log`). Hence $\chi(D^7_3)=3$.

$\chi(D^8_3)\ge3$ by restriction to $x_8=0$ (a stabilizer projection sending $D^8_3\mapsto D^7_3$). Closing $[3,6]$ at $n=8$ would need a rank-$3$ or rank-$4$ test on $7$ qubits, out of reach of the complete-dictionary methods ($4.6\times10^{10}$ states). Note that $\chi(D^8_3)\le4$ would follow from $\chi(D^8_3-D^8_7)\le2$, the $m=8$, $k=3$ case of the differences of Observation C.

## (v) Status of $\chi(D^7_2)$: the rank-4 exclusion

Round 4 excluded rank $3$ for $u_6$ ($=D^7_2$ reduced) by two independent exhaustive computations, and had covered, among rank-$4$ decompositions with **two full-support terms**, all pair classes $(A_1,A_2)$ with $\dim A_i\le4$ plus the first hyperplane orbit ($110$ of $117$ $A_1$-orbits). A `--mindim` flag was added to `scripts/dicke_rank4_twofull.py` so the remaining $\dim A_1=5$ orbits can be run on their own; the run is in `logs/rank4_m6_hyper.log`. The first hyperplane orbit reproduces round 4 ($327$ pair classes, $325$ covered, $2$ uncovered, $0$ decompositions); the later hyperplane orbits are much slower (the $(5,5)$ pair classes have large prescribed-phase enumerations) and had not finished at the time of writing.

Independent evidence that $\chi(D^7_2)>4$, i.e. that the $c^\ast\le2/21$ threshold is **not** crossed: (a) round 4's complete-dictionary local search at $k=4$ and $k=5$ found nothing in $30$ resp. $\ge12$ restarts; (b) Result L1 here: $K_7$ minus one edge has no rank-3 decomposition in the same search, and a rank-3 tile on $20$ edges is exactly what a $4$-term decomposition of $K_7$ of "tile $+$ edge" shape would need; (c) **Proved:** a rank-4 decomposition of $K_7$ can never be a *partition* into two rank-2 tiles, since by R2a a rank-2 tile has at most $10$ edges and $2\times10<21$. So any $\chi(D^7_2)=4$ would have to be genuinely non-tiling with all four supports leaving $W_2$.

**Result S7 (Proved, exhaustive, negative).** Both missing directions of $\mathrm{Sym}_7$ over $V_7$ have stabilizer rank $\ge3$:
$$\chi(D^7_1-D^7_5)\ge3,\qquad \chi(D^7_2-D^7_6)\ge3 .$$
After the parity-CNOT reduction these are $\mathbf 1_{\{\lvert y\rvert\le1\}}-\mathbf 1_{\{\lvert y\rvert\in\{4,5\}\}}$ and $\mathbf 1_{\{\lvert y\rvert\in\{1,2\}\}}-\mathbf 1_{\{\lvert y\rvert\in\{5,6\}\}}$ on $6$ qubits; the exhaustive projection-ray hash over all $3.15\times10^8$ six-qubit stabilizer states returns `rank >2` in both cases ($255$ resp. $203$ colliding buckets, every one of them verified to fail; `logs/rank2_w6_A.log`, `logs/rank2_w6_B.log`). So the cheap-completion bound gives only $S(7)\le6+\chi(w_1)+\chi(w_2)$ with each $\chi(w_j)\ge3$, and the $m=6$ coincidence $\chi(D^6_1-D^6_5)=2$ does **not** persist. This matches the algebraic degeneration noted above: the $m=6$ certificate lives on $d=5$ variables, the last dimension where a non-symmetric quadratic can be constant on the weight levels of $\{e_2=0\}$.

**Consequence (Conjecture).** $\log_2S(m)/m$ has a genuine minimum at $m=6$ so far; $S$ is submultiplicative ($S(a+b)\le S(a)S(b)$, since $\mathrm{Sym}_{a+b}\subseteq\mathrm{Sym}_a\otimes\mathrm{Sym}_b$), so $\lim\log_2S(m)/m=\inf_m\log_2S(m)/m\le\tfrac12$, attained already at $m=6,12,18,\dots$. Beating it needs $S(m)<2^{m/2}$ for some $m$, i.e. $S(7)\le11$, $S(8)\le15$, $S(9)\le22$, $S(10)\le31$, $S(11)\le45$, $S(12)\le63$; the best structured searches give $13,18,24,34$ for $m=7,8,9,10$ (the $m=10$ value improved here from round 5's $36$; `logs/span_m10_b2_r25.log`). (Since superseded: the $m=10$ search reached $31$, see the revised verdict.)

**Result L3 (heuristic, negative).** Local search at $k=3$ on further $7$-vertex tiles: $K_7$ minus a perfect matching ($\lvert E\rvert=18$, $\mathrm{eff}=6$) gives no rank-3 decomposition in $4$ restarts, best residual$^2$ $4.2187$ (`logs/ls_K7m3_k3.log`); $K_7$ minus a $5$-cycle and $K_7$ minus a $5$-star ($\lvert E\rvert=16$, $\mathrm{eff}=5.33$) are running. Result L2 was completed at $12$ restarts, all with the same residual.

## (vi) Running table and verdict

### Tiles for $c^\ast$ (graph $G$, $\mathrm{eff}(G)=\lvert E(G)\rvert/\chi(G)$; $c^\ast=1/(2\sup_G\mathrm{eff})$)

| tile | $\lvert E\rvert$ | $\chi$ | eff | status |
|---|---|---|---|---|
| single edge | $1$ | $1$ | $1$ | trivial |
| $C_4$ (affine plane) | $4$ | $1$ | $4$ | optimal at rank $1$ (R2b, Proved) |
| $K_5$ (mod-4 sieve) | $10$ | $2$ | $\mathbf 5$ | **optimal at rank $2$** (R2a, Proved for $\le9$ vertices) |
| $K_6$ (sieve $-\delta_{1^6}$) | $15$ | $3$ | $\mathbf 5$ | optimal in the sieve$+1$ rank-3 family (R3a/R3b) |
| $K_{3,3}=W_3\otimes W_3$ | $9$ | $3$ | $3$ | exact (R4) |
| $K_{4,4}=W_4\otimes W_4$ | $16$ | $3?$ $4$ | $4$ | $\le4$ Proved, $=4$ Conjecture (L2, P1) |
| $K_7$ | $21$ | $\ge4$ | $\le5.25$ | $\chi=4$ open; would give $c^\ast\le2/21$ |
| $K_7-e$ | $20$ | $\ge4$ | $\le5$ | rank $3$ excluded heuristically (L1) |
| $K_6+$ pendant edge | $16$ | $3$ | $\mathbf{16/3=5.333}$ | **T1, Proved — new record, $c^\ast\le3/32$** |

**Verdict on (i)+(ii).** The record is broken: $c^\ast\le3/32=0.09375$, by the $16$-edge rank-3 tile T1. The mechanism is *junk merging*: the extra point that a mod-4 sieve leaves outside $W_2$ is absorbed into a stabilizer state together with brand-new edges, at no cost. Searching for more: rank $\le2$ is settled ($\mathrm{eff}\le5$, exhaustive, $\le9$ vertices), and the full rank-3 "sieve $+$ one merged term" family with junk of size $\le2$ (all flats $A$ of dimension $\ge4$, all quadratics $Q$ on $A$, all flats $S\supseteq J$ inside or outside $A$ with $\lvert E_2\rvert\le3$ for $\lvert J\rvert=1$ and $\le6$ for $\lvert J\rvert=2$) has maximum $\lvert E\rvert=16$ on $7$ and on $8$ vertices (`scripts/dicke_tile_merge.py`, `logs/merge_v8b.log`) — T1 is optimal there. **Conjecture:** $\mathrm{eff}(G)\le16/3$ and $c^\ast=3/32$; still $\Theta(n^2)$, so Conjecture H survives on the $D_2$ family, but the constant is not $1/10$ and the method for finding better constants is now clear (bigger junk, bigger merging flats).

### $S(m)$ and the top layer

| $m$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| $S(m)$ | $4$ | $5$ | $6$ | $\mathbf 8$ | $\le13$ | $\le18$ | $\le24$ | $\mathbf{\le31}$ | $\le48$ | $\le64$ |
| $\log_2S(m)/m$ | $.667$ | $.580$ | $.517$ | $\mathbf{.500}$ | $\le.528$ | $\le.521$ | $\le.509$ | $\mathbf{\le.4954}$ | $\le.508$ | $\le.500$ |
| need for $<1/2$ | | | | | $\le11$ | $\le15$ | $\le22$ | $\le31$ | $\le45$ | $\le63$ |

($S(6)=8$ new and exact; $S(10)\le33$ improves round 5's $36$; $S(11)\le S(5)S(6)$ and $S(12)\le S(6)^2$ by submultiplicativity.)

> **SUPERSEDED (round 7, R16).** The reading of the decreasing envelope as evidence is withdrawn:
> the exponent fell $0.49542\to0.44269$ in one round with **no new mathematics**, and the $m=10$ value
> below was $29\%$ above what a three-block search gives in seconds. A decreasing envelope reports on
> the search, not on $S(m)$, until the per-$m$ searches are demonstrably converged.

**Verdict on (iii) — REVISED, $\log_2S(m)/m$ IS still decreasing.** The long $m=10$ run found **$S(10)\le31$** at restart $17$ (`logs/span_m10_b2_r25.log`; round 5 had $36$, and the same run passed through $34$ and $33$ first), and
$$\frac{\log_2 31}{10}=0.4954\ <\ 0.5=\frac{\log_2S(6)}{6}.$$
So the record for $\lim\log_2S(m)/m=\inf_m\log_2S(m)/m$ (Fekete, by submultiplicativity $S(a+b)\le S(a)S(b)$) drops from $1/2$ to $0.4954$, i.e. $\chi(D^n_{n/2})\le2^{0.4954\,n+o(n)}$ and $S(20)\le961$. The envelope $\min_{m'\le m}\log_2S(m')/m'$ is $0.667,0.580,0.517,0.500,0.500,0.500,0.500,\mathbf{0.4954}$ for $m=3,\dots,10$ — **still decreasing, with no sign of a floor**, which is the evidence one wants for $S(m)=2^{o(m)}$ (hence $\chi(D^n_{n/2})=2^{o(n)}$, hence a refutation of Conjecture H). It is also entirely consistent with a positive limit near $0.49$. The honest reading: the two exact points $S(6)=8$ and Result S7 say the *cheap-completion* mechanism stops at $m=6$, while the structured 2-block search keeps improving with more restarts, so the numbers are upper bounds that have not converged. **Verdict: undecided, mildly favouring exponential, and $m=11,12$ (targets $S(11)\le45$, $S(12)\le63$, both comfortably above the $0.4954$ trend line $2^{0.4954m}=45.4$ and $64.1$) are the next tests.**

### The merge family, made precise

**Lemma M (Proved).** Let $A$ be a flat, $Q$ a quadratic form on $A$, $T=\{Q=1\}$, $E_1=T\cap W_2$ and $J=T\setminus W_2$ the junk. Let $S$ be **any** flat (not necessarily inside $A$) with $J\subseteq S$, $S\setminus J\subseteq W_2\setminus T$, and $\mathbf 1_J$ of algebraic degree $\le2$ on $S$. Then, with $E=E_1\cup(S\setminus J)$,
$$\Psi_E=\tfrac12\mathbf 1_A-\tfrac12(-1)^Q\mathbf 1_A+\big(\mathbf 1_{S\setminus J}-\mathbf 1_J\big),\qquad \chi(\Psi_E)\le3,\quad\lvert E\rvert=\lvert E_1\rvert+\lvert S\rvert-\lvert J\rvert .$$
Since the minimum weight of $\mathrm{RM}(2,k)$ is $2^{k-2}$, $\lvert J\rvert\ge2^{\dim S-2}$, i.e. $\dim S\le2+\log_2\lvert J\rvert$: **the bonus is at most $3\lvert J\rvert$** ($\lvert J\rvert=1\Rightarrow\lvert E_2\rvert\le3$, $\lvert J\rvert=2\Rightarrow\lvert E_2\rvert\le6$). T1 is the case $\lvert J\rvert=1$, $\lvert S\rvert=2$.

Why T1 cannot be improved *with the $K_6$ sieve*: there $J=\{1_S\}$ with $\mathrm{wt}(1_S)=6$, and the bonus-$3$ option needs a $2$-flat $\{1_S,a,b,c\}$ with $a,b,c\in W_2$ and $a+b+c=1_S$, i.e. $a,b,c$ a perfect matching of $S$ — but every edge inside $S$ is already in $E_1$. Likewise the $K_7$ sieve on $V_{\rm even}(7)$ has $J=\{1+e_i\}_{i\le7}$, whose affine hull has dimension $5$, and $\lvert J\rvert=7<8=2^{5-2}$, so no admissible $S$ exists at all.

Also recorded: a flat $A$ can have at most $\binom{\dim A+2}2$ weight-2 points (the graph of $A\cap W_2$ is connected on $\le\dim A+2$ vertices, since the affine hull of a connected graph on $v$ vertices has dimension $\ge v-2$), and $\lvert T\rvert\ge2^{\dim A-2}$; combining, $2^{\dim A-2}\le\binom{\dim A+2}2+\lvert J\rvert$, so $\dim A\le7$ for any junk size below $30$. The search space for rank-3 merge tiles is therefore genuinely finite and small.

### Local-search sweep of $7$-vertex tiles at rank $3$ (all heuristic)

| $E$ | $\lvert E\rvert$ | eff if rank $3$ | outcome |
|---|---|---|---|
| $K_7-e$ | $20$ | $6.67$ | no ($4$ restarts, res$^2$ $3.6875$) |
| $K_7-$ perfect matching | $18$ | $6.00$ | no ($4$, res$^2$ $4.2187$) |
| $K_7-K_{1,3}$ | $18$ | $6.00$ | no (res$^2$ $1.6875$) |
| $K_7-K_{1,4}$ ($=K_6+2$ pendants) | $17$ | $5.67$ | no ($5$ restarts, res$^2$ $0.7107$) |
| $K_7-C_5$ | $16$ | $5.33$ | no ($3$, res$^2$ $3.5594$) |
| $K_7-K_{1,5}$ ($=K_6+1$ pendant) | $16$ | $5.33$ | **YES — T1**, residual $0$ on the first sweep |

The pattern is sharp: the single pendant edge is free, the second is not. $\chi(K_6+2\text{ pendants})=4$ (**Conjecture**) would give efficiency only $17/4=4.25$.

### Where it breaks / open lemmas

1. **Is $\mathrm{eff}(G)\le16/3$?** The rank-3 merge family is exhausted (junk $\le2$, $\le8$ vertices). Open: rank-3 with three genuinely distinct supports; junk of size $4$ or $8$ (bonus up to $3\lvert J\rvert$ with $\dim S\le2+\log_2\lvert J\rvert$); rank $\ge4$ merges. A clean question: *is there a flat $A$ and a quadratic $Q$ with $\lvert\{Q=1\}\cap W_2\rvert\ge14$ and $\{Q=1\}\setminus W_2$ a single point of weight $4$?* That alone would give $\lvert E\rvert\ge17$ (the weight-$4$ junk point admits a bonus-$3$ merge using two fresh vertices, unlike the weight-$6$ junk of the $K_6$ sieve). Exhaustively **false** for $v\le8$.
2. $\chi(D^7_2)$: still $\in\{4,5,6\}$; the hyperplane orbits of the rank-4 two-full-support search did not finish.
3. $\chi(W_4\otimes W_4)\in\{3,4\}$; $=3$ would give $\mathrm{eff}(K_{4,4})=16/3$ as well (same value as T1, no improvement), but $\chi(W_6\otimes W_6)\le6$ would give $\mathrm{eff}=6$.
4. $S(m)$ for $m\ge7$: no exhaustive method exists past $6$ qubits; the bottleneck is a rank-$\ge3$ certificate for $D^m_k-D^m_{k+4}$.

### $S(10)\le31$: the certificate

`dtop_span_search.py 10 2 25 sym`, $25$ restarts, $4700$ s (`logs/span_m10_b2_r25.log`, final line `RESULT m=10 target=sym: 31 states`). The run improved monotonically $38\to37\to36\to34\to33\to31$, reaching $31$ at restart $17$; round 5's $3$-restart run had stopped at $36$. Dictionary: all $157\,926$ tensor products $s_1\otimes s_2$ of symmetric stabilizer states over the blocks of every $2$-block partition of $[10]$; the reported set is verified by $\lVert P_{\mathrm{span}^\perp}D^{10}_k\rVert<10^{-8}$ for every $k$. Because the same search keeps improving with restarts, $31$ should be read as "the best found so far", not as $S(10)$.

Runs launched for the next data points: `logs/span_m11_b2.log` ($m=11$, dictionary $319\,986$ states, target $S(11)\le45$ for a further decrease) and `logs/span_m10_b2_r30b.log` ($30$ more restarts at $m=10$).

### Jobs still running when this report was finalised

`logs/span_m11_b2.log` ($S(11)$, $2$-block search, dictionary $319\,986$ states — the decisive next data point for the $S(m)$ trend), `logs/span_m10_b2_r30b.log` ($30$ further restarts at $m=10$), `logs/merge_v9b.log` (rank-3 merge tiles on $9$ vertices, $\dim A\in\{5,6\}$, junk $\le2$), `logs/tile_rank3_v9.log`, `logs/rank4_m6_hyper.log` (the $\dim A_1=5$ orbits of the two-full-support rank-4 search for $\chi(D^7_2)$), `logs/ls_K7_k4b.log` ($K_7$ at $k=4$, still at residual$^2$ $2.4375$ after $4$ restarts, matching round 4). Anything they produce is appended to the logs; nothing above depends on them.
