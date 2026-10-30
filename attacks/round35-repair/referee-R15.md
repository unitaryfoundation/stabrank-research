# Referee R15, round 35

Batch: S3086-S3093 (route 40), S3100, S3101 (route 41). Referee: R15.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3086 | Minor | yes | Both clauses are unit-coefficient algebra, checked directly. Route 7.1(2) is narrower than sealed clause 2; repair: set extra fresh pieces to $c'=0$ and read $e_{\mathrm{sh}}=e_{\mathrm{cut}}$. |
| S3087 | Overclaimed | unknown | Clause 1 holds when the slice is a flat. Clause 2's disjointness of $F_*(T)$ from every other $A_l$ means $\Omega_T^\circ$ is a flat; S2802 and route 8.1(2) give disjointness only outside $\mathrm{Ov}_4$. |
| S3088 | Wrong | no | Clause 1: $v_\varpi(c_{l_1}+c_{l_2})=-(e_1-2)$, and 3-cells on $Q_{12}(+1)$ have $\delta=2$ (S2403, route 9.1(2)); explicit example below. Atoms are quadrics, not flats. |
| S3089 | Wrong | no | Clause 2 omits the $+1$ atom of depth $e_1-2$: explicit pure-core point off $\Lambda_k$ at depths $(6,6,4,1)$. Clause 3 fails at $\varpi^{-e}(-3,1,1,1)$ with equal phases. Clause 1(b) contradicts itself. |
| S3090 | Wrong | no | With the card's hull $T_*$ and $L$ all pieces, CE-A gives $\binom nk\le\binom nk-1$. Route 11.1 is a different theorem (threshold $T_*$, low $L$); the sealed 4-cell list also rests on S3089's false pruning. |
| S3091 | Wrong | no | CE-A at $k=5$ refutes clause 2. Clause 1 (each piece spans at most $D_5(T_*(0))$) is nowhere in the route, whose Theorem 11.2 uses the threshold $a_2+12$. |
| S3092 | Wrong | no | CE-A at $k=3$ refutes clause 1. Also $\mathcal E_1^{\mathrm{pruned}}$ is undefined, S2671 is the $k=5$ card, and carry degree 4 exceeds $k-1=2$. |
| S3093 | Wrong | no | CE-A at $k=7$ refutes clause 2. Clause 1's display is false: the max is 16, not 6; $4\cdot\mathbf 1\equiv0$ mod $\varpi^4$; S2668(2) stops at depth 2. |
| S3100 | Overclaimed | unknown | Clauses 1, 2 and the polylog bounds hold. Last sentence fails: with $a_2=a_N$ the cutoff $a_2\le C_k$ is unsatisfiable, not vacuous, and S2805(3)'s $O_k(1)$ factor and $\Omega(n^{k/3})$ lose a polylog. |
| S3101 | Overclaimed | no | The source gives $H_{\ge1}$ at $T_*=a_N+17$, or $H_{\ge3}$ at $a_N+24$; the seal mixes $H_{\ge3}$ with $a_N+17$. Clause 3's "$=\Omega_\delta(n^{2.333\dots})$" is false as written. |

## Notes per card

Common to S3090-S3093. The cards define $T_*(e_{\mathrm{cut}})$ as the hull parameter of S3080 (S3091, S3093 restate it), with $L$ the whole index set. The route's Theorems 11.1-11.4 use the threshold $a_{N_{\mathrm{eff}}}-1+\lceil k(e_{\mathrm{cut}}+5)/2\rceil$ and $L$ the low pieces. The sealed text is therefore not what the route proves.

Counterexample family (CE-A). Let $x,y\in\Lambda_k$ differ by one swap. Take the piece $\mathbf 1_{\{x,y\}}$ and singletons for the other points, all coefficients $1$. Pieces are pairwise disjoint, so every span is $0$, $T_*=0$, $D_k(0)=1$, no 3-cells, defect locus empty. The sealed bound reads $\binom nk\le\binom nk-1$.

Null relation (NR), used for S3088 and S3089. On $A=\mathbb F_2^n$ put $y_1=x_1$, $y_2=x_2$, $B_{ab}=\{y=(a,b)\}$, $B=B_{00}$. Take $s_j=\tau_j\mathbf 1_A$ with each $\tau_j$ a $\mu_4$ constant times $(-1)^{\text{linear in }y}$, and let $g_{ab}$ be the value of $\sum_jc_j\tau_j$ on $B_{ab}$. If $g_{00}=0$ then $\sum_jc_js_j-\sum_{(a,b)\ne(0,0)}g_{ab}\mathbf 1_{B_{ab}}=0$. Add this to the point decomposition $\sum_{y\in\Lambda_k}\delta_y$. Then $0^n$ lies in exactly the pieces $s_j$, so they form a pure cell whose core meets the complement of $\Lambda_k$.

### S3086

- Checked clause 1 with $\tau_{l_2}=\zeta_b\tau_{l_1}$, $\tau_{l_3}=\eta_b\tau_{l_1}$: $d_{l_1}+\zeta_bd_{l_2}+\eta_bd_{l_3}=0$ gives $\Delta\equiv0$, and $c_{l_2}+d_{l_2}=\overline{\zeta_b}\eta_b\tilde c^{(b)}_{l_3}-\overline{\zeta_b}(c'_{l_1}+\eta_bc'_{l_3})$. The formula holds under the card's $c'=c+d$ as under the route's $\tilde c=c-d$.
- Clause 2 is wider than route 7.1(2): pieces not components, 2-edges allowed, "at least one fresh piece". Repair: at step $m$ set any fresh non-pivot piece to $c'=0$, then solve for $p_m$ with its unit coefficient. Induction gives the clause.
- $e_{\mathrm{sh}}$ in clause 2 must be read as $e_{\mathrm{cut}}$, as S3085 does; under S3080's $e_{\mathrm{sh}}=e_{\mathrm{cut}}+1$ the integrality would lose one level.
- For $u\in\widehat{\mathcal K}(l_2)$ the step needs $c_u-\zeta_{l_2,u}c_{l_2}\in\varpi^{-e_{\mathrm{cut}}}R$, which is S3084(1) and S2342(3), reached only through S3085 in `uses`.

### S3087

- Clause 1: under the reading that $\Omega_{T,b}^\circ=F_*(T,b)$ is a hypothesis, it follows from S3081(1,3,4) at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ and S3085(2a). "Subtracting $-\Delta$" is right with $c'=c-d$. If the equality is meant as an assertion, it is false: the route defines $F_*$ as the affine hull.
- Clause 2: $F_*(T)\subseteq A_T$ and $A_T\setminus\bigcup_{l\notin T}A_l=\Omega_T^\circ$, so the claimed disjointness is equivalent to $\Omega_T^\circ$ being a flat. Example of failure outside the preamble: another piece cuts $A_T$ in a proper subflat, $\Omega_T^\circ$ is the complement, the hull is $A_T$.
- The preamble makes single-branch cells flat, but a $\delta=1$ cell with two branches is not covered, and the route never treats it. S2802(1) and route 8.1(2) give only intersections inside $\mathrm{Ov}_4$.
- Route 8.1 is a different theorem: rank-1 pieces on affine hulls, with no "at most 3 compensating pieces" and no $D_k$ cost. Its parity separation of branches is proved only for $e_3\ge e_{\mathrm{cut}}+3$.

### S3088

- Clause 1, arithmetic: with $u_j\equiv1$ mod $\varpi^2$, $v_\varpi(u_1+u_2)\ge2$, so "$v_\varpi(c_{l_1}+c_{l_2})=-(e_1-1)$" is false. Route 2.1 and S2403's description both give $e_1-2$.
- Clause 1, counterexample by NR with $e_{\mathrm{cut}}=0$: $c=(\varpi^{-6},\ \varpi^{-6}+\varpi^{-2},\ \varpi^{-4}+i\varpi^{-2})$, $\tau=(1,(-1)^{y_1},i(-1)^{y_2})$. Then $e_{\mathrm{diff}}=2$, and at $0^n$ the sum is $\varpi^{-6}(2+i\varpi^2)=0$. This is a 3-cell on $Q_{12}(+1)\setminus\Lambda_k$ with $\delta=2$, not $\delta=1$.
- Preamble: atoms are not affine. For $\tau_{l_1}=1$, $\tau_{l_2}=(-1)^{x_1x_2+x_3x_4}$, the set $Q_{12}(+1)$ has density $10/16$ in the $x_1..x_4$ coordinates, not a power of 2. The dichotomy of hyperplanes or codimension-2 flats is nowhere in the route.
- Clause 2 has the range $e_1\ge e_{\mathrm{cut}}+2$ but S3081, S3082 need $e_3\ge e_{\mathrm{cut}}+3$. Clause 3's subcases are vacuous on a pure core. The route's Theorem 9.1 is correct and says $\delta=2$; the sealed text contradicts it.

### S3089

- Clause 2, bullet 2 omits the atom $\Phi=+1$. Card sketch says branch 2 has depth $e_1-1$; route 2.1 has $e_1-2$. The route claims extinction only for $\delta_{13}\ge3$ with $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{cut}}}R$.
- Counterexample by NR, $e_{\mathrm{cut}}=0$: $c=(\varpi^{-6},\ \varpi^{-6}+\varpi^{-1},\ \varpi^{-4},\ \varpi^{-1})$, $\tau=(1,(-1)^{y_1},i(-1)^{y_2},-(-1)^{y_1+y_2})$. Depths $6,6,4,1$; $e_{\mathrm{diff}}=1\ne e_3$; at $0^n$ the sum is $\varpi^{-6}(2+i\varpi^2)=0$. So $0^n\in\Omega_Q^\circ\setminus\Lambda_k$ with $e_1-e_3=2$, against "$\Omega_Q^\circ\subset\Lambda_k$".
- Clause 3 counterexample by NR: $c=\varpi^{-e}(-3,1,1,1)$, $\tau=(1,(-1)^{y_1},(-1)^{y_2},(-1)^{y_1+y_2})$. At $0^n$ all phases agree and $-3+1+1+1=0$: no cancelling pairs and no quartet. S2683(2) gives only the two parity laws.
- Clause 1(b) requires $e_{\mathrm{diff}}=e_3$ and $e_3-1=e_{\mathrm{diff}}$ together. "Lower pair must also cancel" fails when the upper pair has depth $e_3-1$ or $e_3-2$. "Only uncollapsed" cells is not in the route, which assumes component linkage.
- Clause 3's range $e\ge e_{\mathrm{cut}}+2$ exceeds the route's $e\ge e_{\mathrm{cut}}+3$.

### S3090

- Reading: $T_*(e_{\mathrm{cut}})$ is not defined in the card; the only card definition is S3080's hull parameter, repeated in S3091, S3093. CE-A with $k=5$, $e_{\mathrm{cut}}=0$ violates the displayed bound.
- Under the route's threshold reading the bound would need the defect locus inside the sealed $\mathcal E^{\mathrm{pruned}}$. It is not shown: the $(4,\mathrm{res})$ list drops non-linked Type $(2+2)$ with $\delta\ge2$ and Type $(2+1+1)$ with $\delta_{13}=2$ on $Q_{12}(+1)$, by S3089's false claims. Route 11.1 keeps all such cells.
- "$e_{\mathrm{cut}}=0$ for $k=3$" is not an instance of the degree hypothesis: the only bound is degree 4.
- Route proof is "immediate combination" of a different inequality, with no $\mathcal T_{3,\mathrm{high}}$ sum.

### S3091

- CE-A: pieces pairwise disjoint, $T_*(0)=0$, $D_5(0)=1$, $\mathcal T_{3,\mathrm{high}}=\mathcal E_2^{\mathrm{pruned}}=\varnothing$. Clause 2 reads $\binom n5\le\binom n5-1$.
- Clause 2's exclusion list repeats S3089's false Type $(2+1+1)$ pruning. Clause 1's subspace-span claim has no source. Clause 3 is correct arithmetic from clause 2, so it stands only conditionally.

### S3092

- CE-A at $k=3$: $T_*=0$, $D_3(0)=1$, and clause 1 reads $\binom n3\le\binom n3-1$.
- Citations are wrong: the cubic card is S2670, and S2671 is quintic. "$\mathcal E_1^{\mathrm{pruned}}$" would be $e_{\mathrm{cut}}=-1$. Route 11.3 uses $T_*=a_2+7$ with S2670's $D_3$.

### S3093

- CE-A at $k=7$: $T_*(2)=0$, $D_7(0)=1$, and clause 2 reads $\binom n7\le\binom n7-1$.
- Clause 1: $2^{2-j}(j+4)$ is $16,10,6$ for $j=0,1,2$, so the display "$=6$" is false, and S3080's general formula gives 16. The object "bit $b_2$ of $4\mathbf 1_{\Lambda_7}$ mod $\varpi^4R$" is trivial since $\varpi^4=-4$.
- The bound 6 in the route comes from S3080(3), which extends S2668(2), stated for $e\le2$, to depth 4 by "the proof of"; no such proof is given. Route 11.4 has $T_*=a_4+24$ and a different $D_7$.

### S3100

- Clause 1: matches `attacks/round24-k5/04-slack.md` Theorem 4.2 (threshold $\lceil\log_2N\rceil-1+\frac k2(e+3)$, refereed in `07-referee-04.md`) at $e=2$, and $a_N$ in route 03. Card S0052's sealed hypothesis is slightly stricter, but the clause cites the theorem itself.
- Clause 2: S2343(2) and S2640(3) at $e_{\mathrm{sh}}=0$, and S2669(1), each give depth at most 2 on the original flats; pieces with $e_l\le0$ are already there. No equality claim is made, and none is needed.
- Clause 3, first sentence: correct, $T_*=O_k(\log n)$ and $D_k(T_*)\le(1+T_*)^k$.
- Clause 3, last sentence: sealed S2805(2) has no such hypothesis. Sealed S2805(3) uses $a_2\le C_k$ for the constant factor $D_k(C_k-1+\lceil5k/2\rceil)$ and for $M=\Omega(n^{k/3})$, $\Omega(n^{k/2})$. With $a_2=a_N\to\infty$ the hypothesis cannot hold for large $n$; dropping it costs a polylog, as route Lemma 2.1(3) itself states. "Vacuous and may be omitted completely" is not what is proved.

### S3101

- Clause 1: the route cites Lemma 2.1(3), which rests on S2802, route 26 Theorem 3.1(2). That theorem has $H_{\mathrm{deep}}=H_{\ge e_{\mathrm{sh}}+1}$ and $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$. So $k=7$ gives $H_{\ge1}$ at $a_N+17$, or $H_{\ge3}$ at $a_N+24$.
- The seal takes $H_{\ge3}$ at $a_N+17$. A root shift at depth 3 or 4 has no phase lock when pieces of depth 1, 2 are active, so a depth-2 web is available only with exception locus in $\mathrm{Ov}_3(H_{\ge1})$. Mixed cells with two pieces in $H_{\ge3}$ and the rest in $H_{\le2}$ are in neither the 3-cell count nor $\mathrm{Ov}_4(H_{\ge3})$. Route section 4 (S3102) itself uses $\mathrm{Ov}_2(H_{\ge3})\cap\mathrm{Ov}_4(H_{\ge1})$.
- Clause 2: arithmetic correct. "A $1-o(1)$ fraction of $\Lambda_7$" needs $h=|\cdot\cap\Lambda_7|$, but the closure step gives only the Hilbert count of S0047; off-layer defect points are not excluded.
- Clause 3: $M\ge(\frac{3\delta}2\binom n7/D_7(T_*))^{1/3}$ follows from clause 1 for $M\ge2$. The final "$=\Omega_\delta(n^{2.333\dots})$" drops $(\log n)^{-7/3}$ and is false as an asymptotic equality.

## Note on CE-A

"Pauli-frame-aligned" is defined in no card (grep: only S3080, S3090-S3093 use it), and $v_l$ is undefined; CE-A depends on neither, since only $l'=l$ enters each span. S3080's sealed bound fails on CE-A too; that card is outside this batch.
