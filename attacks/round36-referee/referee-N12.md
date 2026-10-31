# Round 36 referee N12: S2840-S2845

Proof file: `attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md`.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2840 | Correct | yes | All three clauses follow from $|y|=\alpha_1+\alpha_3$ and $\alpha_1+2\alpha_2+3\alpha_3=3k$; translation is injective. |
| S2841 | Minor | yes | Route never proves $f(3,3)\le26$ (it reaches 36, then cites) nor $\mathcal S_3\ge|E|-f$. Short repairs in Notes; all numbers recomputed. |
| S2842 | Overclaimed | no (one inclusion) | The three numbered conclusions hold. The sealed inclusion $\mathrm{aff}(\Omega_T)\subseteq A_T^{(k)}$ is unproved and false in general; nothing uses it. |
| S2843 | Wrong | no | Explicit $n=3$, $k=2$ deep 2-cell: $B_{12}$ has rank 2 and $|Q_{12}(-\zeta_*)\cap F_*|=\frac12|F_*|$, not $(\frac12\mp\frac14)|F_*|$. Balanced case is missed. |
| S2844 | Wrong | no | Clause 2 drops $|E_T|\ge f(k,3)+1$: explicit $k=3$, $n=6$ cell has $|E_T|=4$, $Y_{\mathrm{sf}}=\emptyset$, positive right side. Also S2422(2) is cited backwards. |
| S2845 | Overclaimed | no (clause 3) | Script enumerates only $k=3$, $r\ge1$; $k=5$ and $(k,r)=(3,0)$ are formula evaluations with no assertion. Values themselves are correct. Script read, not run. |

## 2. Clauses that stand

- **S2842:** clause 1 in full; clause 2's conclusions (odd sums lie in $F_E$; $\mathrm{codim}_{F_E}(B_{l'}\cap F_E)\ge2$ with its dimension and $\frac14$ bounds); clause 3 in full. Only $F_*\subseteq A_T^{(k)}$ fails; $F_E\subseteq F_*\cap A_T^{(k)}$ is true.
- **S2843:** clause 1 in full. In clause 2: the $\omega_{12}$ identity with $y\in H_{12}^{\mathrm{even}}$; bullet 1; bullet 2; the flat-atom branch; and in the other branch, rank $2s\ge2$, $|Q_{12}(-\zeta_*)\cap F_*|\ge\frac14|F_*|$ and the sum $\ge\frac14$. The exact density is $\frac12\mp2^{-s-1}$ only when $q_{12}$ is constant on cosets of the radical, and is $\frac12$ otherwise.
- **S2844:** clause 1 for $\Omega_T=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$. For the $C_T^H$ branch, replace $H_{\mathrm{deep}}\setminus T$ by $H\setminus T$. In clause 2, given $\Omega_T\setminus\Lambda_k=\emptyset$: the empty term, the cover by translated flats, and $\sum\ldots\ge|Y_{\mathrm{sf}}(E_T)|$. The lower bound on $|Y_{\mathrm{sf}}(E_T)|$ stands when $|E_T|\ge f(k,3)+1$. Of the "holds for" list, 1-cells (vacuously) and co-locked 3-cells with $\delta\ge3$ stand; 2-cells and $e_3\ge3$ stand only if the cell meets $\Lambda_k$; S2422(2) does not.
- **S2845:** clauses 1, 2, 4, 5. In clause 3, the values are correct (recomputed by hand), and enumeration covers only $k=3$, $r\in\{1,2\}$.

## 3. `uses` corrections

- **S2840:** S0001, S2140, S2240 never invoked. S2541 supplies $A^{(k)}$. S2542 is cited only for the graph list, which the sealed text does not need.
- **S2841:** S0001, S2140, S2240, S2542, S2840 never invoked. S2541 supplies $A^{(k)}$. The Erdős-Rado bound is invoked and not listed (`literature:` pointer or a card).
- **S2842:** S0001, S2240, S2840 never invoked. S2841 is used in clause 3. S2541 supplies $A_T^{(k)}$ and is not listed.
- **S2843:** S0001, S2840, S3802 never needed (the sum bound is a union bound). S2400 only through S2401. S2842(2) covers $E\subseteq\Lambda_k$ only; S3801 is what gives codimension $\ge2$ on $F_*$, applied to the subfamily $T\cup(H_{\mathrm{deep}}\setminus T)\cup L$.
- **S2844:** S0001, S2140, S2401 never invoked. Nothing missing.
- **S2845:** S2840-S2844 are its subjects, not premises. They should be `related`, or the script record is tainted when S2843 and S2844 are refuted.

## 4. Notes

**S2840.** Checked: $\mathrm{Maj}$ decomposition; $|y|=3k-2(\alpha_2+\alpha_3)$; the three equivalences from $3k-2m$ versus $k$; $m\le4$ at $k=3$ from $9-2m\ge1$; $\alpha_3=2$ forces three distinct third points, so $\alpha_2=0$, $|y|=5$. Clause 3: $3k-2s$ with $s<k$ lies in $\{k+2,\dots,3k\}$ and $y\in\mathrm{aff}(A\cap\Lambda_k)$. "Fourth point of the plane" presumes distinct points, but the weight identity does not need it.

**S2841.** Clauses 1 and 2 checked; the count in 2 is exact, since the weight fixes $r$ and $\mathrm{supp}(y)=S\sqcup P_1\sqcup P_2\sqcup P_3$. All eight values recomputed. Sum bounds: $f(k,3)\le2kf(k-1,3)$ gives 208, 2080 and $2^kk!$.
Repair of $f(3,3)\le26$. Take a maximal matching. With one set, $|F|\le3\cdot6$. With $X,X'$, put $U=X\sqcup X'$ and $d_u=6-|F_u|$, so $|F|=36-\sum_ud_u-\sum_{Y\in F}(|Y\cap U|-1)$, since every $Y$ meets $U$. If $d_u=0$ the link is $2K_3$, so for $X=\{u,a,b\}$ the edge $ab$ lies in a triangle $abc$, giving $\{u,a,c\},\{u,b,c\}\in F$, each holding one pair of $X$. Counting $0,1,2,3$ vertices of $X$ with $d=0$ gives $\sum_{u\in X}d_u+\#\{Y\ne X:|Y\cap X|=2\}\ge3,4,4,3$. These sets differ for $X$ and $X'$. With $X,X'$ contributing $2$ each, the deficit is at least $10$.
Repair of $\mathcal S_3\ge|E|-f$: delete one point of a sunflower while $|E|>f$. Undefined in the sealed text but fixed by the route: $\mathcal S_3^{(r)}$, and $M_{\mathrm{sf}}(k)$ for $k\ne3,5$.

**S2842.** Conclusions checked: the complement of a hyperplane of $F_E$ cannot contain $E$, which spans $F_E$; $F_p\subseteq A_T$ gives $A_{l'}\cap F_p=B_{l'}\cap F_p$; $y_i+y_j=x_i+x_j$. The inclusion fails at $n=2$, $k=1$, $A_T=\mathbb F_2^2$, one puncture $\{00\}$: $\Omega_T=\{01,10,11\}$, $F_*=\mathbb F_2^2$, $A_T^{(1)}=\{01,10\}$. In a real decomposition: the S2843 example below, where $F_*=\mathbb F_2^3$ and $A_T^{(2)}$ is the even-weight plane. Not Wrong, because the inclusion sits in the "for any $E$ with" slot and no stated conclusion fails on either reading (brief, step 3). The coordinator should weigh this: read literally, the sealed text contains a false inclusion.

**S2843, counterexample.** $n=3$, $k=2$, $T_*=2$, $e_{\mathrm{sh}}=0$, $\varpi=1+i$, $q=x_1x_2+x_3$. Then $\{q=0\}=\{000,100,010,111\}$ and $\{q=1\}=\{110,001,101,011\}\supset\Lambda_2$. Terms: $A_1=A_2=\mathbb F_2^3$, $\tau_1=1$, $\tau_2=(-1)^q$, $c_1=\varpi^{-3}=-c_2$, and for each $x$ with $q(x)=1$ a singleton with coefficient $\mathbf 1_{\Lambda_2}(x)-2\varpi^{-3}$. Exact: the two big terms give $0$ on $q=0$ and $2\varpi^{-3}$ on $q=1$. Hypotheses: $H=H_{\mathrm{deep}}=\{1,2\}$, $e_1=e_2=3$, $\zeta_*=\zeta_{12}=1$, $\Omega_T=\{q=0\}\subseteq Q_{12}(1)$, $F_*=\mathbb F_2^3$. $B_{12}(u,v)=u_1v_2+u_2v_1\ne0$, $s=1$. $|Q_{12}(-1)|=4$; the sealed value is 2 or 6. Cause: $q(x+e_3)=q(x)+1$ on the radical $\langle e_3\rangle$, so Dickson's constant-on-radical case does not apply and $q_{12}$ is balanced.

**S2843, the rest.** Clause 1 checked bit by bit: $(x\oplus u\oplus v)-(x\oplus u)-(x\oplus v)+x\equiv2uv\pmod4$; even vertices of $F_4$ are $x_4,y_1,y_2,y_3$. Confinement: S2242(2), S2401(2), S2401(3) give $\zeta_*=\zeta_{12},\zeta_{12},-\zeta_{12}$. S2403 applies in all three regimes, since $e_1\ge e_{\mathrm{sh}}+3$ each time. "$\{\zeta_*,-\zeta_*\}\subseteq H_{12}^{\mathrm{even}}$" and "$\ge\frac14|F_*|\subseteq F_*\setminus\Omega_T$" are type errors with an obvious reading.

**S2844, counterexample.** $k=3$, $n=6$, $T_*=3$, $e_{\mathrm{sh}}=0$. $P=\{123,456,124,356\}=x_0+\langle v_1,v_2\rangle$ with $x_0=123$, $v_1=\mathbf 1$, $v_2=e_3+e_4$. $A_1=P+\langle e_1,e_3\rangle$, $A_2=P+\langle e_2,e_5\rangle$, of dimension 4, with $A_1\cap A_2=P$ since $v_1,v_2,e_1,e_3,e_2,e_5$ is a basis. Then $\mathbf 1_{\Lambda_3}=\frac12\mathbf 1_{A_1}+\frac12\mathbf 1_{A_2}-\frac12\sum_C\mathbf 1_C+\sum_{x\in\Lambda_3\setminus P}\mathbf 1_{\{x\}}$, with $C$ over the six cosets of $P$ in $A_1,A_2$ other than $P$. $H=H_{\mathrm{deep}}=\{1,2\}$ ($v_\varpi(\frac12)=-2$); cosets and singletons lie in $L$ and miss $P$. So for $T=\{1,2\}$, $\Omega_T=E_T=P$, $\Omega_T\setminus\Lambda_3=\emptyset$, and $123,456$ is a disjoint pair. Three points of $P$ sum to the fourth, of weight 3, while a 3-sunflower sum has weight $\ge5$. Hence $Y_{\mathrm{sf}}=\emptyset$ against $4/(280\binom{f(3,3)+1}3)>0$.

**S2844, the rest.** S2422(2) concludes $g_T^H\equiv0$ and $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k=\emptyset$: the in-layer part is void, the reverse of the claim. Example: $\frac12\mathbf 1_{\mathbb F_2^n}-\frac12\mathbf 1_{\mathbb F_2^n}$ plus singletons on $\Lambda_k$, $n$ large, has $\Omega_T=\mathbb F_2^n\setminus\Lambda_k$. S2241(2), S2402(3) say only that a cell cannot meet both sides. At $e_{\mathrm{sh}}=0$, S2240 gives $H_{\mathrm{deep}}=\{v_\varpi\le-1\}\ne H$, so the proof's cover of $F_T^{(k)}$ omits high flats with $v_\varpi\ge0$ in the $C_T^H$ branch. Case 1 checked: S2420(1) after deleting coordinate $i$, and $h_{E_T}(k)\le|E_T|$.

**S2845.** Compared with the script source; not run (brief). Clauses 1, 2, 4, 5 match its asserts. Clause 3: `if k == 3 and r >= 1` gates the only enumeration, and that loop counts (core, partition) pairs, i.e. the formula, not sunflowers. The tuples are printed, never asserted. Clause 5 tests one random point set per form; injectivity is not tested but is trivial.

## 5. Flags outside the batch

- S2422(2) makes the in-layer part void, not the outside part. Any card citing it for $\Omega_T\setminus\Lambda_k=\emptyset$ inherits the reversal (not chased).
- S2241(3) and S2402(3) say "cannot meet both sides". Check round-31 users that read this as "no outside points" without assuming the cell meets $\Lambda_k$.
- At $e_{\mathrm{sh}}=0$, S2240 gives $H_{\mathrm{deep}}\ne H$. The route treats $C_T^H$ and $C_T^{\mathrm{deep}}$ as the same at $e_{\mathrm{sh}}=0$; other round-31 cards may do the same.
- Users of S2844 clause 2 and of the S2843 exact density need re-pointing to the corrected forms; the cubic bound needs $|E_T|\ge f(k,3)+1$.
- S3801 and S3802 are `proved`, not `refereed`, so S2843 cannot be effectively `refereed` while it lists them.
- The route file still cites refuted S2484 in Section 4; S2843's `uses` already points at S3801 and S3802.
