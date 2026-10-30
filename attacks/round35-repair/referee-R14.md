# Referee R14 (round 35)

Batch: S3063, S3064, S3065, S3066 (route 39); S3080-S3085 (route 40).

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3063 | Wrong | no | Route Thm 3.1 proves only outside-layer density and flat dichotomy; no optimality in text; X1/X2 give 20 points of non-empty pure locus, with $\tilde c_3\ne0$. If optimality intended: Overclaimed, unknown. |
| S3064 | Wrong | no | Route Thm 4.1 is about code dimension and common isotropic subspaces; clause 1 ($\Delta q_{ab}\equiv0$, universal form) fails on X3, clause 2 on X2; neither is in the route. |
| S3065 | Wrong | no | "Any stabilizer decomposition": X1, X2 ($n=14$, $k=3$, $d_{\max}=8$) contradict clauses 1 and 2; route Thm 5.1 is a density count that never claims them. |
| S3066 | Overclaimed | unknown | Route Thm 5.2 is a slicing bound; none of the four laws appears. They restate S3060-S3065; optimality is never used, no proof for optimal decompositions. |
| S3080 | Wrong | no | "$2^{e_{\mathrm{cut}}}2+e_{\mathrm{cut}}+2=e_{\mathrm{cut}}+4$" false at 1, 2; S2668(2) only $e\le2$; clause 3 not the route's and fails at $k=5$, $n=10$ ($252\le221$) unless vacuous. Clause 1 true. |
| S3081 | Wrong | no | Clause 2: $u=(1,-1+2i,1)$ has $\eta_3=+1$, card says $-i$; branch table misses $\delta=2$, $\Phi=+1$. Clauses 1, 3, 4 hold; route Thm 2.1 is the correct form. |
| S3082 | Wrong | no | Residue bullet false ($c_1=c_2=\varpi^{-4}+1$, $c_3=\varpi c_1$: $g_1=1$, $g_3=\varpi$); clause 2 fails for unnormalized third piece; sketch's $\eta$ algebra false. True under route normalization. |
| S3083 | Wrong | no | Clause 1 proved. Clause 2 says outside-layer only at $\delta\ge2$; false: $c=(\varpi^{-6},\varpi^{-6}(1+\varpi^3-\varpi^6),\varpi^{-3})$ gives a pure in-layer point in branch 1. Route keeps that case. |
| S3084 | Wrong | no | Clause 3 "any root shift" false at $d_{l_1}=d_{l_2}=0$; clause 2 false with no $\varpi^3$-normalization ($c'_3=-c_3$). Clause 1 true; route Thm 5.1(1) correct when normalized. |
| S3085 | Minor | yes | (6.1)-(6.3) and the induction check. Setup's threshold $e_{\mathrm{cut}}+2$ and $\varpi^{-(e_{\mathrm{cut}}+1)}R$ are wrong, unused: forest pieces have depth $\ge e_{\mathrm{cut}}+3$, S2342(3) applies. Re-point away from S3080, S3084. |

Coordinator note: S3080-S3084 are garbled restatements of route theorems that are mostly right; successors can take route Theorems 2.1, 3.1, 4.1(1)-(2), 5.1 with all pieces $\varpi^3$-normalized. S3063-S3066 have no such fallback: the route theorems are different statements.

## Counterexample family X (used for S3063, S3064, S3065)

$k=3$, $n=14$, $\tau(y):=(-1)^{1+\sigma_2(y)}$ ($=+1$ on every weight-3 word). $W$, $W'$: even-weight words on $[7]$, $[6]$; $u_0=1^30^{11}$. $A_1=u_0+W+\langle e_8,e_9\rangle$, $A_2=u_0+W+\langle e_{10},e_{11}\rangle$, $A_3=u_0+W'+\langle e_{12},e_{13},e_{14}\rangle$: all of dimension $8=d_{\max}$. $A_{12}=u_0+W$ ($r=6$, $\delta=2$), $\mathrm{rank}(\Omega|_W)=6$ ($m=3$; dot form on $E_7$, nondegenerate). $A_{123}=u_0+W'$ (dimension 5, $\delta'=1$), $\mathrm{rank}(\Omega|_{W'})=4=2(m-1)$.

X1: $\mathbf 1_{\Lambda_3}=\frac18\tau\mathbf 1_{A_1}+\frac18\tau\mathbf 1_{A_2}+\frac34\tau\mathbf 1_{A_3}+\sum_y e_y\delta_y$, the $e_y$ being the residual. On the 20 words of $A_{123}\cap\Lambda_3$ the three terms sum to 1, so $e_y=0$: these points lie on exactly three flats. $q_1=q_2=q_3$; $A_{12}^\circ=\emptyset$.

X2: replace by $\frac12\tau\mathbf 1_{A_1}+\frac12\tau(-1)^{1+y_7}\mathbf 1_{A_2}+\tau\mathbf 1_{A_3}$. On $A_{123}\cap\Lambda_3$: $\frac12-\frac12+1=1$. On the 15 words of $(A_{12}\setminus A_3)\cap\Lambda_3$: $\frac12+\frac12=1$. So $A_{12}^\circ\ne\emptyset$ and $A_{123}^\circ\ne\emptyset$ with $\tilde c_3=2\tilde c_2\ne0$: the relative sign of 1 and 2 differs between the two loci, which the subtraction in S3060(2) ignores.

X3: $\frac12\tau\mathbf 1_{A_1}+\frac12\tau(-1)^{y_1y_2}\mathbf 1_{A_2}$ plus point states. $\Delta q_{12}=y_1y_2\not\equiv0$ on $A_{12}$, with polar rank 2; the pure 2-cell locus is every word of $A_{12}\cap\Lambda_3$ with $y_1y_2=0$.

None of X1-X3 is optimal: all are padded with point states. They refute sealed texts that do not assume optimality.

## Notes on S3063

Pointer Theorem 3.1 proves something else: $\dim F_*(T)\le T_*+1$ (S2802(2)), a $\frac34$ density of *outside-layer* points in $\mathrm{Ov}_4$, and a dichotomy on subflats $B$ with constant ratios. Subcase 2a explicitly allows $(B\cap C^H_T\setminus U)\cap\Lambda_k\ne\emptyset$ with $C_{123}\in\mu_4$, so the route does not claim $A_{123}^\circ=\emptyset$. Route hypotheses ($T_*$, $E\ge3$, $d_{123}\ge T_*+4$) are not those of the card ($d_{\max}$, $\mathrm{rank}\,\Omega$).

Clause 1, first bullet: S2861(3), S2863 give isotropy for $B_{\beta_{12}}$ only for cells avoiding $\ge\frac14$ overlap, and neither S2863 nor S2865 states $\Delta q_{13}\equiv0$. Second bullet: the appeal to S3060(2) needs a shared sign; X2 breaks it. "Even if bypassed" has no proof anywhere. No optimality in the Statement: X1 gives 20 points in $A_{123}^\circ$, refuting clause 1 and the dichotomy of clause 2. If optimality was intended, the verdict is Overclaimed and the truth unknown.

## Notes on S3064

Pointer Theorem 4.1 is about something else: tree bounds on $\dim\mathcal C(C)$, a common isotropic $U_{\mathrm{iso}}(C)$ of the *relative* forms, full-support collapse. It neither claims nor implies $\Delta q_{ab}\equiv0$, a universal form, merging, or a capacity bound.

Clause 1: "a Dicke stabilizer decomposition", no optimality; X3 has $\Delta q_{12}=y_1y_2$ on a 2-cell meeting every hypothesis, so it is false, and S2861/S2863/S2865 allow $r_{12}>0$ throughout. Clause 2: no route text; "their linear phases coincide" fails by X2 (shift $u_1-u_2=0\in W^\perp$, relative phase $(-1)^{1+y_7}$ non-constant on $W$), and "unless blocked" is not a checkable claim. Clause 3 first part is standard if $\Omega|_{W_a}$ is the polar form of $q_a$ (not stated); the inequality $2m_a\ge d_a-(n-k)$ is not in the route and "meeting $\Sigma$ densely" is undefined.

## Notes on S3065

Pointer Theorem 5.1 is a density count ($\frac18$, $\frac{13}{16}$ of $A_{12}$ outside-layer in $\mathrm{Ov}_4$) under the component-link dichotomy. It says nothing on emptiness of pure 3-cells on $\Sigma^n_k$, nor on a cascade to rank 0, and hypotheses differ.

The Statement says "any stabilizer decomposition". X1, X2 ($n=14\ge2k+2$, $d_{\max}=8$, $r=6$, $2m=6$) refute clause 1 (non-empty isolated pure 3-cell, $\tilde c_3\ne0$) and clause 2 (coverage by 4-cells fails at those 20 points). The first bullet is S3060(3), whose proof cites S2861 for a prohibition that S2861 does not state. The "iterated cascade" and the collapse to $\lambda_{\mathcal C}$ are not proved in the pointer.

## Notes on S3066

Pointer Theorem 5.2 proves a different statement: a pruned slicing bound $\binom nk\le(|L|+|\mathcal F^{\max}_{\mathrm{lo,unlinked}}|)D_k(T_*)+h_{E_{\mathrm{ov},4}}(k)$, properties of residual cells, and a $k=7$ corollary. None of the four "laws" appears. Each restates S3060-S3065, of which S3063, S3064, S3065 fall as above; "optimal" saves it from X1-X3 literally but no proof uses optimality (no exchange or minimality step). Law 1 for optimal decompositions has no support: S2863, S2865 give only rank/overlap alternatives, Regime I keeps $r_{12}>0$. Law 3 rests on S3061-S3062 as carded, whose route forms are 2-adic congruences mod $\varpi^{-e_{\mathrm{sh}}}R$, not exact equalities.

## Notes on S3080

Pointer Theorem 1.1 has other objects: $T_*=a_{N_{\mathrm{eff}}}-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$, $L$ the low flats, $D_k$ summing to $k$, $\mathcal E$ the $\mathrm{Ov}_2\cap\mathrm{Ov}_3$ locus. The card has a hull $T_*$, $L$ all pieces, $D_k$ summing to $k-1$, a pair-union $\mathcal E$, undefined $e_{\mathrm{diff}}$, $v_l$, $S_{\le e_{\mathrm{cut}}+1}$, and $R=\mathbb Z[1/2,i]$, where $\varpi$ is a unit.

Clause 1: exact expansion of $|\sum g_l|^2$, true (the card's sketch suffices; not in the route). Clause 2: the display "$2^{e_{\mathrm{cut}}}\cdot2+e_{\mathrm{cut}}+2=e_{\mathrm{cut}}+4$" is false at $e_{\mathrm{cut}}=1$ ($7\ne5$) and $2$ ($12\ne6$); the "general" bound gives $8,16$, not $5,6$. S2668(2) covers $e\le2$ only, so the route's $e_{\mathrm{cut}}+4$ at depth 4 has no proof. Read globally on $\mathbb F_2[x_1,\dots,x_n]$ with $S$ the Clause 1 right side, point pieces at $k=3,n=7$ give bit $\mathbf 1_{\Lambda_3}$ of degree 7 ($\binom73$ odd). Clause 3: not the route's inequality. With $h_\emptyset=0$ it fails: $k=5,n=10$, $F=\{x_{2i-1}+x_{2i}=1\ \forall i\}\subset\Lambda_5$ plus 220 points gives $T_*=0$, $\mathcal E=\emptyset$, $252\le221$. If $\mathcal H$ is free the clause is vacuous.

## Notes on S3081

Route Theorem 2.1 and (2.1)-(2.5) are correct: all pieces $\varpi^3$-normalized, branches $\delta\ge3$ ($-1$), $\delta=2$ ($+1$), $\delta=1$ ($\pm i$). Clauses 1, 3, 4 of the card hold on pure cores in any normalization ($\mu_4$ injects mod $\varpi^3$, $e_3\ge3$; then $\tilde c\,\tau_3=\mathbf 1_{\Lambda_k}$).

Branch table false: card has one Phi for all $\delta\ge2$, none for the other. $c_1=c_2=\varpi^{-5}$, $c_3=\varpi^{-3}$, $\tau_2=\tau_1$, $\tau_3=i\tau_1$ at $x_0\notin\Lambda_k$: sum 0, $\delta=2$, $u_j=1$, $\zeta_{12}=1$, $\Phi=+1$, in no branch; $b=2$ is empty ($v(u_1+u_2)\ge2\ne1$). Clause 2 formulas false: $u=(1,-1+2i,1)$, $e=(4,4,3)$: $s_{12}=1,q_{12}=1,\varepsilon_1=0$; $c_1+ic_2+c_3=0$ gives $\eta_3=+1$ (route formula agrees), card gives $-i$; true $\eta_4=-i$, card gives $+1$. Card formulas imply $\eta_4=+i\eta_3$, against S3082(1). Undefined at $u_1=u_2$. Independence of $l_3$ fails mod $\varpi^2$: $(c_3,\tau_3)\to(-c_3,-\tau_3)$ keeps $u_3\equiv1$ and flips $\eta$. All examples embed in exact decompositions by point padding (as in X).

## Notes on S3082

Route Theorem 3.1 is right with all pieces $\varpi^3$-normalized and route $r_l$, though its step "$r_{l_1}-r_{l_2}\in\varpi^{e_3-e_{\mathrm{sh}}-2}R$" is one short (true value $e_3-e_{\mathrm{sh}}-3$); harmless here, since outside-layer points on $b=3,4$ give $c_1=c_2$ exactly.

Clause 1: true for actual constants when $s_{12}\ge1$ (checked: ratio $\equiv-i$ mod $\varpi^3$), but the card's proof sketch "$(-1)^{\varepsilon_1}i^{s_{12}-1}=-i\eta_3$" is false algebra (it gives $+i\eta_3$). Clause 2: both residuals vanish here, so the swapped residual signs are harmless; but third pieces are not normalized: with $u=(1,-1+2i)$, $c_3=\varpi^{-3}$, $c'_3=\varpi^{-3}(1+2i)$ ($\eta'=i$) one gets $c_3-c'_3=-\varpi^{-1}$ against $i\bar\eta_3\varpi(c_1-c_2)=-i$, not congruent mod $R$. Clause 3 bullet 2 false as sealed: S2683 has no "residue decomposition"; $c_1=c_2=\varpi^{-4}+1$, $c_3=\varpi c_1$, $e_{\mathrm{sh}}=0$ (both atoms outside-layer) has $g_1=1$, $g_3=\varpi$, so $r_1\not\equiv r_3$ mod $\varpi^2$ (route $r_l$ would be equal). Here $s_{12}=\infty$; if $s_{12}$ must be finite, clause 3's hypothesis is empty and only clause 2's counterexample stands. Bullet 1, bullet 3 and the converse hold.

## Notes on S3083

Clause 1 is proved by route Theorem 4.1, with $\eta_b$ the constant of S3081(1) (not the S3081(2) formula). The intro's equi-depth remark holds vacuously (S2400).

Clause 2 is not in the route, which keeps a pure in-layer case. It says that at $\delta\ge2$, $e_3\ge3$ the core is all of $\Omega^H_{T,1}$ with $\mathbf 1_{\Lambda_k}=0$. False: $c_1=\varpi^{-6}$, $c_2=\varpi^{-6}(1+\varpi^3-\varpi^6)$, $c_3=\varpi^{-3}$, $\tau_2=-\tau_1$, $\tau_3=\tau_1=1$ at $x\in\Lambda_k$: sum $=1$, $\delta=3$, $u_2\equiv1$ mod $\varpi^3$, $\Phi=-1=-\bar\zeta_{12}$, so $x\in\Omega^H_{T,1}$ with value 1. Point padding gives an exact decomposition with $x$ pure. Also the first sentence fails at $\delta=2$ by the S3081 example. Only the "never mixed" conclusion survives.

## Notes on S3084

Clause 1 holds: the outside-layer point gives $c_1+\zeta_bc_2+\eta c_3=0$ exactly. Clause 2 is route Theorem 5.1(1), which needs third pieces $\varpi^3$-normalized so that $\eta$ is common (then $c_3=c'_3$ exactly). The card states no normalization and S3081's is mod $\varpi^2$: for $c'_3=-c_3$, $\tau'_3=-\tau_3$, $\eta'=-\eta$, one gets $c_3-c'_3=2c_3$ of valuation $2-e_3<-e_{\mathrm{sh}}$. Clause 3 is not in the pointer and "any root shift" is false: $d_{l_1}=d_{l_2}=0$ gives $d_{l_0}=0$ and $c_{l_3}$ stays deep. It needs $c'_{l_1}+\zeta_bc'_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$ (that is S3085(1)). The sketch cites the false S3081(2).

## Notes on S3085

Clause 1: (6.1)-(6.3) verified with $c'=c+d$; $\tilde c^{(b)}\in\varpi^{-e_{\mathrm{cut}}}R$ needs only a point of the branch. Clause 2: induction of Theorem 6.1(1)-(2a) checked. For a hypothetical third piece of opposite $\varpi^3$-sign, $\eta_b$ must be read as that $T$'s constant, as the setup says; $d_u=\zeta_{l_3,u}d_{l_3}$ stays consistent.

Slip: the setup's "threshold $e_{\mathrm{cut}}+2$" and $\varpi^{-(e_{\mathrm{cut}}+1)}R$ are in neither S2643 nor the route, and that module is too weak for bullet 1. Repair: every piece in the forest has depth $\ge e_{\mathrm{cut}}+3$, components are equi-depth (S2342(2)), and S2342(3) gives $c_u-\zeta_{l_3,u}c_{l_3}\in\varpi^{-e_{\mathrm{cut}}}R$; then (6.3). The proof needs only S3081(1),(3) and S2342: re-point `uses` if S3080, S3081, S3084 fall.
