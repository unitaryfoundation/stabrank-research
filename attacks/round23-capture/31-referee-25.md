# Referee 31 on route 25 (`25-crossframe.md`)

**Status (2026-09-27): DONE.** No Wrong verdict on any theorem. Prop 2.1, Lemma 4.2, Thm 4.1, Prop 5.1, Thm 5.2 are Correct. Fixes are needed in the Cor 4.3 tail ($d\ge m$ terms), in the "iff" wording of Cor 4.3/4.4, in Prop 3.1 (the Gauss sum must not vanish), in the Cor 4.5 summability claim, and in the §5 threshold of Thm 6.1. **With threshold $\tfrac14$ the §5 family's seed is the whole family, not empty; raising the threshold to $\tfrac12$ repairs this.** The "Conj 5.4 not viable (Proved obstruction)" claim is overstated. See the Hand-back.

Referee: agent 31. I use freely what is refereed: 21 Lemma 1.1, Lemma 2.1 (Gauss modulus on one coset, including the $\Z_4$ diagonal), Prop 3.4 and Thm 3.6 as re-derived by 24, 10 Lemma 1.2, Lemma 1.3, Thm 1.4, Lemma 3.2 and Prop 5.2. Notation is 25's.

## (1) Prop 2.1 (intersection-hull, core-counted cross-frame bound)

### Verdict: Correct (every step re-derived)

1. *Reduction to $Z$.* $\langle v_1,v_2\rangle=\sum_x\overline{Q_1g_1}\,Q_2g_2=\sum_x\bar g_1(\bar Q_1Q_2)g_2$. Since $\lvert g_i\rvert=\lvert v_i\rvert$, the product $\bar g_1g_2$ vanishes off $U_1\cap U_2\subseteq Z$. So we may insert $\mathbf 1_Z$, and $\psi=\bar Q_1Q_2\mathbf 1_Z$ is a stabilizer function on $Z$ (both frames are global). Neither $g_1$ nor $g_2$ needs to be supported in $Z$. This is the only change from 21 Prop 3.4, and it is legitimate: 24 (5) already noted that the Schur step sees only Fourier supports and the kernel.
2. *Kernel.* Characters are real, so $\langle v_1,v_2\rangle=\sum_{\xi,\zeta}\bar a_\xi b_\zeta K(\xi+\zeta)$ with $K(\eta)=\sum_{x\in Z}\psi(x)\chi_\eta(x)$. By 21 Lemma 2.1 (24 (1) steps 1–3), $K$ lives on one coset $\eta_0+R_Z^\perp$ of $\F_2^n$ with modulus $2^{(z+r_Z)/2}$ there.
3. *Counting.* For fixed $\xi$ the admissible $\zeta$ lie in $S_2\cap(\xi+\eta_0+R_Z^\perp)$, which has at most $N_2$ points. A coset of $R^{(2)\perp}$ meets a coset of $R_Z^\perp$ in $\emptyset$ or in a coset of $R^{(2)\perp}\cap R_Z^\perp=(R^{(2)}+R_Z)^\perp$. So $N_2\le s_22^{n-\dim(R^{(2)}+R_Z)}$. Columns are symmetric.
4. *Schur.* $\lvert\langle v_1,v_2\rangle\rvert\le2^{(z+r_Z)/2}\sqrt{N_1N_2}\,\lVert a\rVert\lVert b\rVert$, and $\lVert g_i\rVert^2=2^n\lVert a^{(i)}\rVert^2$. So $\epsilon^2\le2^{z+r_Z-2n}N_1N_2$, as stated.
5. *The $\kappa$-form.* $R_Z\subseteq\vec Z$, and $\dim(R^{(i)}+R_Z)=r_Z+\kappa_i$. The exponent is $z+r_Z-2r_Z-\kappa_1-\kappa_2=\mathrm{rk}_Z-\kappa_1-\kappa_2$.

### Cor 2.2. Verdict: Correct
- (a) With per-block counts $N_2\le\sum_t2^{n-\dim(R^{(2)}_t+R_Z)}$, the general form gives exactly $\alpha_{12}\alpha_{21}$ of 10 Prop 5.2 with one cell $W=Z$. So it contains 21 Prop 3.4. It contains 10 Prop 5.2 only in its one-cell case; the multi-cell partition version is not claimed and not needed.
- (b) $\widehat{\mathbf 1_{a+\vec A}}$ is supported on exactly $\vec A^\perp$, a subspace (the translate $a$ only contributes the sign $\chi_\xi(a)$). So strict gluing gives $S_i\subseteq\mathrm{core}_i^\perp$, $s_i=1$. **Caveat:** this needs *strict* gluing. With affine gluing ($\bar Q\tau=c\chi\mathbf 1_A$) the supports are shifted cosets $\xi_\tau+\vec A_\tau^\perp$, so $s_i>1$ in general. 25's definitions use strict gluing, so this is consistent.
- (c) Correct. If $H_1\cap H_2=\emptyset$ then $U_1\cap U_2=\emptyset$ and $\epsilon=0$.

### Exactness claims. Verdict: Correct; further exact cases checked
I checked Prop 2.1 on single pieces in general.
- **General singletons.** Take $R^{(i)}=\vec A_i$ (each piece in its own frame) and $Z=A_1\cap A_2$ with $w=\dim Z$. Then $R_Z\subseteq\vec Z\subseteq\vec A_i$, so $\kappa_i=m_i-r_Z$. The exponent is $w+r_Z-m_1-m_2=-c_1-c_2-\mathrm{rk}$, which is **exactly** the squared Gauss modulus. So Prop 2.1 is exact on every pair whose Gauss sum does not vanish. Every test below is an instance of this.
- **Prop 1.1.** Exponent $0$; truth $\epsilon=1$. Exact (trivially, since $\epsilon\le1$).
- **Prop 1.1, non-degenerate variant (new check).** $Z=A'$, $z=m-1$, $R_Z=\langle e_{m-1}\rangle$, $\mathrm{rk}_Z=m-2$. $R^{(1)}=\mathrm{span}(e_{2a+1..4a})\ni e_{m-1}$ gives $\kappa_1=m/2-1$. $R^{(2)}=\mathrm{span}(e_{1..2a},e_{m-1})$ gives $\kappa_2=m/2$. Exponent $-1$, so $\epsilon^2\le\tfrac12$. The truth is $\langle\tau,\tau'\rangle^2=\tfrac12$. **Exact.**
- **Sliding cycle, all pairs.** For $\tau_i,\tau_{i'}$ with $d=i'-i$: $z=m-d$, the relative form $H_{i'}-H_i$ has rank $2d$ on $Z$ (24 (3)), $r_Z=m-3d$, and $\dim(V_i+R_Z)=\dim(V_{i'}+R_Z)=m$. Exponent $-4d$, i.e. $\epsilon^2\le4^{-2d}=\langle\tau_i,\tau_{i'}\rangle^2$. **Exact.** 25 states only $d=j$; it holds for every $d$.
- **16/15.** $Z=P$ ($z=9$), $R_Z=\langle\mathbf 1_{10}\rangle$, $\mathrm{rk}_Z=8$, $\kappa_i=8$. Exponent $-8$, $\epsilon\le\tfrac1{16}$. **Exact.**
- **32/31 ($M=2$).** $Z=\{0\}$, $\kappa_i=5$, $\epsilon\le2^{-5}$. **Exact.**
- **Nested pair $A_1\subset A_2$, phase $1$.** $Z=A_1$, $R_Z=\vec A_1$, $\kappa_1=0$, $\kappa_2=d_2-d_1$. So $\epsilon^2\le2^{-(d_2-d_1)}$. **Exact.**
- **Kerdock pair on a $\sigma$-flat, rank $\sigma-c$.** $\epsilon^2\le2^{-(\sigma-c)}$. Exact.

So 25's claim that the square-root loss of Prop 3.4 is removed is right, and it holds more generally than the one test stated.

### Cor 2.4. Verdict: Correct
- $R^{(i)}\cap R_Z=U_i\cap R_Z\subseteq\mathrm{rad}(\beta_\psi\vert_{U_i})$, so $\kappa_i\ge\delta_i+\rho_i$.
- Restricting a symmetric form (diagonal allowed) to a codimension-$e$ subspace lowers its rank by at most $2e$. So $\mathrm{rk}_Z\le\rho_i+2e_i$.
- Averaging over $i=1,2$ gives the display. The single-piece check is right.
- **Remark.** Averaging throws information away. Whenever $e_1=0$ (one side is a single piece, or a cluster whose core contains $\vec Z$), the exact $\kappa$-form gives the stronger $\epsilon^2\le s_1s_2\,2^{-\delta_1-\kappa_2}$: substitute $\kappa_1=\dim R^{(1)}-r_Z$. This matters for Cor 4.5; see (2).

## (2) Thm 4.1, Lemma 4.2, Cors 4.3–4.5

### Thm 4.1 (cluster-level Gershgorin). Verdict: Correct
- *Costs.* Strict gluing gives $\bar Q_C\,\mathrm{span}(C)\subseteq\hat F_{\mathrm{core}^\perp}$ (Cor 2.2(b)). So 10 Thm 1.4 with $\Phi=Q_C$ and the single block $\mathrm{core}_C$ (coset through $0$) gives $\mathrm{cap}(\mathrm{span}\,C;u')\le\Sigma(\mathrm{core}_C)/N\le D(\dim\mathrm{core})2^{-\dim\mathrm{core}}$ for every sub-target. Correct.
- *Entries.* Prop 2.1 with $Z=H_C\cap H_{C'}\supseteq U_C\cap U_{C'}$, $s=1$ and $R^{(i)}=\mathrm{core}_i$ gives exactly $\epsilon^2\le2^{E}$. $E$ is symmetric. $b$ may exceed $1$; it is still a valid upper bound. The product $\bar Q_CQ_{C'}$ of two global stabilizer phases is a stabilizer phase, so Lemma 2.1 applies.
- *Assembly.* 21 Lemma 1.1 needs an entrywise nonnegative symmetric $B$ dominating the sup-cosines, and $\lVert B\rVert<1$. Both hold. Nothing relates the frames, and $p$ is unrestricted.
- *(b).* 24's proof of the Thm 3.6 sentence (24 (5), steps 1–4) runs with cluster nodes and no bad singletons. Step 2 is 10 Lemma 3.2 in frame $Q_{C_i}$ with the one block $\mathrm{core}_i$, which gives exactly the stated $\theta_i^2$. The target term is $\lvert\langle v_i,\Pi_{U^c}u\rangle\rvert\le\lVert v_i\rVert\sqrt{\Sigma(\mathrm{core}_i)/N}$ (Thm 1.4 on the sub-target). Correct.
- *Caution (not an error).* The price of $s=1$ is the core, which can be much smaller than every member. 25 §7 says so itself. A long same-phase web whose members wander has a small core, so its cost $D(\dim\mathrm{core})2^{-\dim\mathrm{core}}$ may be large and it may fall into the window. Thm 4.1 is useful exactly for clusters with a large common core, such as Lemma 4.2's.

### Lemma 4.2 (thickened coordinate windows). Verdict: Correct (re-derived)
- $A_f=V_W\oplus\langle f\rangle$ is a linear $(m+1)$-space, and $\bar Q_C\tau_f=2^{-(m+1)/2}\mathbf 1_{A_f}$, so the cluster is strictly glued.
- $\mathrm{core}=V_W$: two distinct nonzero $f,f'$ give $\langle f\rangle\cap\langle f'\rangle=0$. The hull is $V_W\oplus\mathrm{span}L$.
- The $Y$ and $T$ coordinates split, so $(V_W\oplus S)\cap(V_{W'}\oplus S')=V_{W\cap W'}\oplus(S\cap S')$.
- The relative phase depends on $y$ only, so its radical on $V_{W\cap W'}\oplus T_0$ is $R_y\oplus T_0$.
- $\mathrm{core}+R=V_W\oplus T_0$.
- The arithmetic gives $E=2\lvert W\cap W'\rvert-2m-\mathrm{rk}=-\lvert W\triangle W'\rvert-\mathrm{rk}$; this uses $\lvert W\rvert=\lvert W'\rvert=m$.
- Disjoint windows give $E=-2m$. This is a real entry: pieces on a common $f$ meet in the two points $\{0\}\oplus\{0,f\}$, with inner product $2^{-m}$.

*"Exact".* The same-$f$ pair has $\lvert\langle\tau_f,\tau'_f\rangle\rvert^2=2^{-\lvert W\triangle W'\rvert-\mathrm{rk}}$ when its Gauss sum is nonzero, and $0$ otherwise. So $b$ equals the true cluster cosine when the relative phase is trivial on its radical, and is an upper bound in general. **Wording fix:** "exact" should say "exact whenever the relative phase is constant on its radical in $V_{W\cap W'}$". In the §5 family it is: the marker graphs are disjoint edges and paths, and on the radical of a path or of an edge sum the quadratic vanishes. With a general base drift, the rank-$\le2$ part could add a nonzero linear term on the radical.

*Tensor factorisation (§6).* $\tau_{i,f}=\sigma_i(y)\otimes\phi_f(z)$ with $\phi_f=2^{-1/2}\mathbf 1_{\{0,f\}}$. So $G=G_{\rm chain}\otimes G_L$ exactly, and the span is $V_{\rm chain}\otimes V_L$. Also $G_L=\tfrac12(I+J)$, so $\lambda_{\min}(G_L)=\tfrac12$ and $\lambda_{\max}(G_L)=(\lvert L\rvert+1)/2$. Correct. It needs one common $L$ for all clusters, as in §5.

### Cor 4.3 (drifting chains). Verdict: Correct after one fix (the tail)
- $\lvert W_i\triangle W_j\rvert=2\min(d,m)$ and $b=2^{-\min(d,m)-\mathrm{rk}_{ij}/2}$ are correct.
- **Error in the tail.** For $d\ge m$ the entry is $2^{-m}$, **not** $2^{-d}$. Those windows are disjoint but the hulls meet in $T_0\ni0$ (see Lemma 4.2). So "$d\ge5$ contributes $\le2\sum_{d\ge5}2^{-d}=\tfrac1{16}$ whatever the ranks" and "the row sum is at most $\sum_{d\ge1}2\cdot2^{-d-\mathrm{rk}(d)/2}$" are false for chains of length $\ell\gg2^m$.
- **Fix:** add $2\ell\,2^{-m}$ (with $\ell\le n$ the chain length). This is negligible once $m\ge\log_2n+5$. Thm 5.2 does add it (the term $n2^{-m}$), so nothing downstream breaks.
- Arithmetic of (i)–(iv), re-computed:
  - (i) $2[0.3536\cdot0.9375+0.0625]=0.788$;
  - (ii) $2[0.3320+0.0625]=0.789$;
  - (iii) exactly $1$;
  - (iv) $\mathrm{rk}\le1$ throughout gives $2\cdot2^{-1/2}=1.41$;
  - rate-1 growth gives $2\cdot2^{-3/2}/(1-2^{-3/2})=1.094$ (the §6 number).

  All correct.
- **Wording.** The Hand-back says a chain "closes **iff** the Gauss ranks at distances $\le4$ are $\ge3$, or grow at rate $\ge2$". Only "if" is proved. Failing a Schur row-sum test is not failure to close. Intermediate profiles close too, e.g. $\mathrm{rk}=(2,3,3,3,\dots)$ gives row $0.93<1$. The stalled chain is probably well conditioned: with positive signs its unthickened Gram is $\tfrac12I+\tfrac12\mathrm{KMS}(\tfrac12)$, with $\lambda_{\min}\ge\tfrac12+\tfrac16=\tfrac23$. So 25's "KMS with ratio $\tfrac12$ has $\lambda_{\min}=\tfrac13$" understates it: the entries are $2^{-d-1}$, not $2^{-d}$.

### Cor 4.4. Verdict: Correct after wording fixes
- The arithmetic is correct: $2[\tfrac14+\tfrac1{16}+\tfrac1{32}+\tfrac1{64}+\tfrac1{16}]=0.84$. The same $d\ge m$ tail fix applies.
- "Closed at cluster level **iff** the drift does not stall at rank $2$" (§0 item 7): only "if" is proved (see above).
- "With any thickening": only product thickenings of Lemma 4.2 type are covered. A general near-duplicate thickening changes the core and the hull, so $E$ changes.

### Cor 4.5 ((K$'$) contact). Verdict: the inequalities are Correct; the summability claim needs $e_C=O(1)$; a sharper form is available
- Both displayed inequalities follow from Cor 2.4 as stated ($e_1=0$, $\delta_1=c$, $\rho_1=\mathrm{rk}_Z$; compression and $\delta_C\ge0$).
- **Overclaim.** "$b\le2^{e_C}/(4\sqrt2M)$, which is summable over $\le M$ neighbours" gives a total of $M\cdot2^{e_C}/(4\sqrt2M)=2^{e_C}/5.66$. That is $<1$ only for $e_C\le2$. For Lemma 4.2 clusters $e_C$ can be as large as $\dim\mathrm{span}L=t\approx\epsilon\log_2n$, which gives a factor $n^{\epsilon}$. So "summable" needs $e_C=O(1)$, or else the sharper form below.
- **Sharper form (Proved here).** $A_j$ is a single piece, so $\vec Z\subseteq\vec A_j=R^{(1)}$ and $e_1=0$. By my Remark in (1),
$$b(\{j\},C)^2\ \le\ 2^{-c-\kappa_C},\qquad\kappa_C=\mathrm{codim}_{\mathrm{core}_C}(\mathrm{core}_C\cap R_Z)\ \ge\ \delta_C+\mathrm{rk}\big(\beta_\psi\vert_{\mathrm{core}_C\cap\vec Z}\big).$$
This is never worse than Cor 4.5's first display, since $\mathrm{rk}_Z-\rho_C\le2e_C$ always holds. The loss is $\mathrm{rk}_Z-\rho_C$, not $2e_C$. It vanishes whenever the frame difference has its rank on $\mathrm{core}_C\cap\vec Z$: for example, when $\vec Z=(\mathrm{core}_C\cap\vec Z)\oplus X$ with $X$ inside the radical of $\beta_\psi$. That is the situation of Lemma 4.2 clusters against a piece whose relative phase depends only on the $y$-coordinates and whose support splits along $Y\sqcup T$. In the worst case (all the rank on the excess directions) it coincides with Cor 4.5's second display. This supersedes Cor 4.5's display, and it makes 25's orphaned closing sentence (file lines 349–350, after the Hand-back) precise.
- The conclusion "(K$'$) is not an independent obstruction for glued crowded clusters" is then fine for clusters with a large core. It is not fine for small-core clusters (see the Thm 4.1 caution).

## (3) Prop 1.1, Lemma 1.2, Conj 1.3

### Prop 1.1. Verdict: Correct; 21 Conj 5.3 is refuted as stated
- $\beta_1$ has rank $2a=m/2$ with radical $\mathrm{span}(e_{2a+1},\dots,e_{4a})$, so $C_1$ is $Q_1$-tame of order $m/2$; symmetrically for $C_2$.
- $\beta_1+\beta_2$ pairs all $m$ coordinates, so $r_{12}=0$. The conjecture predicts $2^{-m/2}$, while $\epsilon=1$.
- The non-degenerate variant is also Correct. $\tau'$ has $Q_2$-radical of dimension $(m-1)-(m/2-2)=m/2+1$. The overlap $A'$ has radical $\langle e_{m-1}\rangle$ for $\beta_1+\beta_2$. So $r_{12}\le2$ (whichever codimension convention), while $\langle\tau,\tau'\rangle=2^{(m-1)-m/2-(m-1)/2}=2^{-1/2}$.
- *Remark.* The one-piece example is degenerate: identical spans. The non-degenerate variant is the convincing one, and it has distinct supports.

### Lemma 1.2. Verdict: Correct
The form of $\bar Q_1\omega_l$ on $\vec A_l$ is $X+Y$, with $X$ the $Q_2$-form of the piece (rank $m_l-r_l$) and $Y$ the frame difference (rank $m_l-\dim R(\bar Q_1Q_2\vert_{A_l})$). Then $\mathrm{rank}(X+Y)\ge\mathrm{rank}\,Y-\mathrm{rank}\,X$, since $Y=(X+Y)+X$ over $\F_2$. Rearranging gives the bound. It is tight on Prop 1.1 ($\varsigma=m/2$).

### Conj 1.3. Verdict: well posed; the singleton case is Correct
- The singleton case is 21 Cor 2.2 in the global frame $Q_1$ (automatic hypothesis), with $\dim(R_t\cap R_{Q_1}(\tau_l))\le\varsigma$.
- The "what a proof needs" paragraph is heuristic. The identity $\mathbf 1_{H_1}+\mathbf 1_{H_2}+\mathbf 1_{H_3}=\mathbf 1_A+2\cdot\mathbf 1_{H_1\cap H_2}$ is right. But "$c\le\log_2M$ for flats generated this way" is not proved, and "the $\mathrm{poly}(B)$ allowance" covers it only heuristically. It should be labelled Sketch.

## (4) Prop 3.1 (adjacent segments). Verdict: Correct after a nonvanishing hypothesis

- $\epsilon(C,C')\ge\max\lvert\langle\tau,\tau'\rangle\rvert$ is trivially true for unit pieces.
- **Gap in the value.** The Gauss formula gives $\lvert\langle\tau,\tau'\rangle\rvert\in\{0,\ 2^{-1-\rho/2}\}$. The value is $0$ when the relative phase is a nonzero character on its radical in the overlap.
  - *Example.* The relative quadratic $x_1x_2+x_1x_3+x_2x_3$ on $\F_2^3$ has radical $\langle111\rangle$, and it takes the value $1$ there. So its Gauss sum is $0$.
  - So the lower bound needs the hypothesis "the boundary pair's relative phase is constant on its radical". Sums of disjoint products and path forms, as in 21 §4.1 and 25 §5, satisfy it.
- **Consequences.** Consequence 1 is a universal negative ("no bound with $g\to\infty$ can hold"), so one instance suffices, and such instances exist. Consequence 1 stands.
- **Overclaim in §7.** "Conj 5.4 as stated: not viable ... (Proved obstruction)" does not follow.
  - Prop 3.1 shows that segment entries cannot be exponentially small. But $\lVert B\rVert\le\tfrac12$ does not need small entries.
  - For a linear chain of segments, $B$ is essentially tridiagonal, with $\lVert B\rVert<2\max b$.
  - At $\rho\ge3$ the lower bound is $2^{-5/2}=0.177$, which is compatible with $\lVert B\rVert\le0.35$.
  - At $\rho=2$ the bound $\tfrac14$ is borderline ($2\cdot\tfrac14=\tfrac12$), but it is only a lower bound on the true entry.
  - What Prop 3.1 does prove: no *separation-type* bound (one decaying in a gap parameter) can certify segment entries. Conj 5.4 would need a *conditioning* estimate for the true cosine of two long segments. 25's own consequence 2 says exactly this.
  - Relabel the §7 claim as a Remark: "Conj 5.4 cannot be proved via separation bounds".
- Consequence 3 is labelled Sketch, which is appropriate.

## (5) Prop 5.1 and Thm 5.2 (the explicit family on $\Lambda_3$)

### Construction. Verdict: well defined
- The marker positions $a..a+5$ fit in the window once $\lfloor m/2\rfloor+6\le m$.
- (A1) and (A2) are satisfiable: constant $\beta$ (a fixed global form on $Y$, restricted to each window) works trivially.
- For the random-walk drift, the step $i\to i+1$ must have $\ell$ vanishing on the union of the blocks $K_{i'j'}$ with $i'\le i<j'\le i'+5$. That is a band of about $15$ positions around $a_i$. It must also drop the terms that involve $\pi(i+1)$. Both are possible.

### Prop 5.1. Verdict: Correct, with one cosmetic threshold fix
- **(a)** Recomputed: $\lvert L\rvert\le2^t\le4n^\epsilon$, $P\le n'^2/m^2+1\le2n$ (using $m\ge\sqrt n$) and $n'-m+1\le n$. So $M\le8n^{2+\epsilon}$. Correct.
- **(b)** Correct. Consecutive relative rank: $\mu_i+\mu_{i+1}$ is the 7-vertex path, of rank $6$, plus $\le2$ from (A2), so $\le8$.
- **(c)** Recomputed edge by edge (positions relative to $a=a_i$; $\mu_j$ has edges $(d,d+1)$, $(d+2,d+3)$, $(d+4,d+5)$; take the XOR):
  - $d=1$: the path $0..6$, rank $6$.
  - $d=2$: $(2,3)$ and $(4,5)$ cancel, leaving $(0,1)$ and $(6,7)$, rank $4$.
  - $d=3$: $(0,1)$, the path $2..6$ and $(7,8)$, rank $2+4+2=8$.
  - $d=4$: $(4,5)$ cancels, leaving four disjoint edges, rank $8$.
  - $d=5$: $(0,1)$, $(2,3)$, the path $4,5,6$, $(7,8)$ and $(9,10)$, rank $10$.

  $K_{ij}\subseteq W_i\cap W_j$ needs $\lfloor m/2\rfloor\ge d$ and $\lfloor m/2\rfloor+d+6\le m$. At $d=5$ that is $m\ge22$, so 25's $m\ge24$ suffices. The principal-submatrix argument is right: rank of the whole form $\ge$ rank of the principal $K$-block, and the base drift vanishes on that block by (A1). Correct.
- **(d)** Correct, apart from one threshold.
  - The count $(n'-m+1)\binom{m-1}2$ of position triples of span $<m$ is right.
  - The probability bound $1.5(m-1)(m-2)/n'^2$ is right for $m\le n'/2$.
  - **Cosmetic:** $1.5(m-1)(m-2)\ge m^2$ holds iff $m^2-9m+6\ge0$, i.e. $m\ge9$, not $m\ge7$. Irrelevant, since $m=\lceil\sqrt n\rceil$.
  - The orderings are independent, so the expected uncovered fraction is $\le e^{-1}$, and Markov gives probability $\le2/e$ that it exceeds $\tfrac12$.
  - Finally $\tfrac12\binom{n'}3\ge\tfrac13\binom n3$ for large $n$, since $t=O(\log n)$.
- **(e)** Correct. $\binom{m}{s}\binom{n'-s}{m-s}/\binom{n'}m\le\binom ms(m/n')^s$. At $s=\lceil m/4\rceil$, $em^2/(sn')\le4em/n'\le\tfrac12$ once $m\le n'/(8e)$. There are $\le(Pn')^2\le4n^4$ pairs, and $4n^42^{-\sqrt n/4}<0.1$ for $n\ge n_0$. With $0.74+0.1<1$, both events hold simultaneously.

### Thm 5.2. Verdict: Correct (arithmetic re-done)
- Same ordering, $d<m$: $b=2^{-d-\mathrm{rk}/2}$, giving $2^{-4},2^{-4},2^{-7},2^{-8},2^{-10}$ for $d=1..5$, and $\le2^{-d}$ for $d\ge6$. So $2[0.0625+0.0625+0.0078+0.0039+0.0010+0.03125]=0.338$.
- Same ordering, $d\ge m$: at most $n'$ entries of $2^{-m}$. This is exactly the tail term that Cor 4.3 forgot.
- Different orderings: $b\le2^{-(m-\lvert W\cap W'\rvert)}\le2^{-3m/4}$ over $\le2n^2$ clusters.
- So $\theta\le0.35<\tfrac12$. The costs are $D(m)2^{-m}$ with $D(m)=\binom m{\le3}\le m^3$ ($m\ge3$). Hence $\mathrm{cap}\le2\cdot2n^2m^32^{-m}\le10n^2m^32^{-m}$. Correct.
- The conclusion is also sensible independently. By the tensor factorisation, each chain Gram is $G_{\rm chain}\otimes G_L$, well conditioned, with pieces of dimension $\sqrt n$. Each piece has fidelity $\le D(m)^22^{-m}/N$. No mechanism could make it capture.

### Framing claims. Verdict: partly overstated
- "It has every feature of 21's model 4.9." 21's 4.9 is defined by a Hessian that drifts by **near-full rank** over the chain, so that no global frame makes it tame.
  - The markers are local. Clusters at distance $\ge6$ differ, in markers, only by the rank-$12$ form of two disjoint marker sets. So the accumulated drift comes entirely from the base drift $\beta$.
  - With constant $\beta$ the family is globally tame (25 Remark 2 says so).
  - For the random-walk $\beta$, "no global frame works" is only a Sketch.
  - So Thm 5.2 is **proved for every admissible drift**, but the claim that the family *realises* 4.9's defining feature (defeating every global frame) is unproved.
  - The REPORT phrase "explicit crowded, drifting, covering families" is accurate for *per-step* drift. The phrase "in no earlier proved class unless a global frame happens to exist" is the honest version, and it should be kept.
- "Covers $\ge N/3$ layer points with $M\le8n^{2+\epsilon}$": Correct.
- "Every piece crowded": Correct in 21 §3.1's sense. In 24's §5.1 sense it holds only for frames $Q$ in which the cluster is wild, as 25 says. In particular it fails for $Q=(-1)^\beta$ with constant $\beta$.

## (6) Thm 6.1 (cluster-closure anatomy) and §6–§7

### Thm 6.1. Verdict: the theorem is Correct (one bookkeeping condition to state); the claim "empty seed for the §5 family" is WRONG at threshold $\tfrac14$
*Proof check.*
- The seed removes every class whose initial Prop 2.1 row exceeds $\tfrac14$. Later removals only lower rows, so the final $\lVert B\rVert\le\tfrac14$. Correct.
- The Kraft closure is monotone and terminates. At the end every remaining block has directional Kraft sum $\le1/(8M)$ against $\mathcal H\cup\mathcal Z$.
- **Condition to state.** "$\sum_i\theta_i^2\le M\cdot\tfrac1{8M}$ (at most $M$ blocks)" needs the *total number of blocks, counted with coset multiplicity $s_i$*, to be $\le M$. That holds with per-piece blocks or single cores ($s_i=1$). A class represented by a core with $s_i$ shifted cosets contributes $s_i$ blocks to Lemma 3.2. Require $\sum_is_i\le M$, or replace $1/(8M)$ by $1/(8\sum_is_i)$.
- Then 24's $\kappa^2\le(\tfrac18)/(\tfrac34)=\tfrac16$ (it says "$<$"; "$\le$" is what holds). The costs are $\le F/(8M)$ by the block threshold. The private factor $(1+\sqrt{2M})^2$ times $F/(8M)$ is $O(F)$. So 24's displayed bound gives the conclusion. Correct.
- Singletons of dimension $>T'$ are always admissible classes, since $T'\gg r_\ast+2\log_2M+4$. So the theorem genuinely generalises 24's closure.

**Counter-check of "for the §5 family, the cluster assignment gives an empty seed".**
- Take constant $\beta$. Consecutive windows then have relative phase exactly $\mu_i+\mu_j$. The ranks are $6,4,8,8,10$ for $d\le5$, and $12$ for $d\ge6$ (two disjoint marker triples of pairs).
- All these Gauss sums are nonzero (edges and paths vanish on their radicals), so Lemma 4.2's $b$ are the **true** cluster cosines.
- The row is $2[2^{-4}+2^{-4}+2^{-7}+2^{-8}+2^{-10}+\sum_{d\ge6}2^{-d-6}]=2\cdot0.1382=0.276>\tfrac14$, before the tiny far and cross-ordering terms.
- So **every cluster is in the seed** with threshold $\tfrac14$, and the closure is the whole family. The claim is false as stated, and so are the corresponding REPORT and Hand-back sentences ("empty for the §5 family").
- **Fix (Proved).** Use seed threshold $\tfrac12$. Then $\lVert B\rVert\le\tfrac12$, $\kappa^2\le(\tfrac18)/(\tfrac12)=\tfrac14$, and the proof is unchanged up to constants. With the base-drift-free bound $0.35<\tfrac12$ from Thm 5.2, the §5 seed is then empty for every admissible drift. (For constant $\beta$ one could instead use the single class with frame $(-1)^\beta$.)
- "Empty for all of 21 §4" is also too broad.
  - The sliding cycle is empty only as a *single* $Q$-tame class ($Q=(-1)^G$). As singletons its rows reach $2\sum_d4^{-d}\to\tfrac23$.
  - The nested chain lands in the window (W), not in an empty seed.
  - 21's own 4.9 at $\rho=2$ stalled is exactly the (C1) residual.
  - The right sentence: "for each of 21 §4.1–4.8 there is an assignment with empty seed, modulo (W) for nested chains. 4.9 is empty unless its drift stalls."

### §6 residual (C1)/(C2)/(W) and Conj 6.2. Verdict: a reasonable description
- (C1) numbers are correct: rate-1 growth gives $1.094$, stalled rank $2$ gives $1$.
- Under the repaired threshold $\tfrac12$, the seed condition becomes a row $>\tfrac12$. Stalled rank-2 chains (row $1$) and rank-$\le1$ chains are still seeded, so (C1) is unchanged.
- The KMS remark should read $\lambda_{\min}\ge\tfrac23$ for positive-sign stalled chains (see (2)). So (C1) is a question about **signs/phases only**. Positive signs are provably fine.
- **Suggested concrete test (not a proof).** For the unthickened chain with entries $\epsilon_{ij}2^{-\lvert i-j\rvert-1}$, $\lvert\epsilon_{ij}\rvert=1$, one has $G=I+\tfrac12E$ with $E$ a unimodular-weighted KMS-type matrix of $\ell^1$ row norm $\le2$. So $\lambda_{\min}\ge0$ always, and $\lambda_{\min}\to0$ would need an almost-eigenvector of $E$ with eigenvalue $-2$. That forces the phases to be nearly $\epsilon_{ij}\approx-\bar u_iu_j$ with $u$ unimodular at *all* distances, i.e. a coherent pattern $\epsilon_{ij}\approx-\bar u_iu_j$. Gauss phases of chains are constrained by the cocycle $\bar\omega_i\omega_k=(\bar\omega_i\omega_j)(\bar\omega_j\omega_k)$ on triple overlaps. So the (C1) computation should check whether $-\bar u_iu_j$ patterns are realisable. This agrees with 25's "Next step 1".
- §7 "(Proved obstruction)" for Conj 5.4: see (4). It should be a Remark (separation cannot certify segment entries), not a proof that no few-frame covering with $\lVert B\rVert\le\tfrac12$ exists.
- Conj 7.1: labelled Plausible; no objection.

### Editorial
- File lines 349–350 (after the Hand-back) are orphaned fragments ("By contrast, 21 Prop 3.4 applied to the same pair loses ..."). Move them into Lemma 4.2's Remark or delete them.

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Prop 2.1 | **Correct.** Re-derived: $\bar v_1v_2$ vanishes off $U_1\cap U_2\subseteq Z$, the kernel sits on one coset of $R_Z^\perp$ with modulus $2^{(z+r_Z)/2}$, the coset count gives $(R^{(i)}+R_Z)^\perp$, then Schur. The $\kappa$-form is exact arithmetic. |
| Exactness claims | **Correct, and more general.** Prop 2.1 reproduces the exact Gauss modulus for every pair of single pieces with nonvanishing Gauss sum. Checked: Prop 1.1 (both variants; the non-degenerate one gives exactly $\tfrac12$), the sliding cycle at every distance $d$ ($4^{-2d}$), 16/15 ($\tfrac1{16}$), 32/31 ($2^{-5}$), nested pairs, Kerdock pairs. |
| Cor 2.2, 2.4 | **Correct.** (b) needs *strict* gluing (affine gluing shifts cosets, so $s>1$). Cor 2.4 has a sharper one-sided form $2^{-\delta_1-\kappa_2}$ when $e_1=0$. |
| Thm 4.1 (a),(b) | **Correct.** Caution: the core can be small for wandering same-phase webs (25 §7 says so). |
| Lemma 4.2 | **Correct.** $b$ is the true cluster cosine when the relative phase is constant on its radical, and an upper bound otherwise. The tensor factorisation $G=G_{\rm chain}\otimes G_L$ with $\lambda_{\min}(G_L)=\tfrac12$ is correct. |
| Cor 4.3 | **Correct after fix.** For $d\ge m$ the entries are $2^{-m}$, not $2^{-d}$ (the hulls meet in $T_0$). Add $2\ell2^{-m}$ to the row sum. The (i)–(iv) arithmetic is right. "Closes iff" should be "closes if". |
| Cor 4.4 | **Correct after wording fixes:** "if", not "iff"; "product thickenings", not "any thickening"; same tail fix. |
| Cor 4.5 | **Inequalities Correct; the summability claim needs $e_C\le2$.** Sharper replacement (Proved here): $b^2\le2^{-c-\kappa_C}$, with loss $\mathrm{rk}_Z-\rho_C\le2e_C$ instead of $2e_C$. |
| Prop 1.1 | **Correct.** 21 Conj 5.3 is refuted as stated. The non-degenerate variant is the convincing instance. |
| Lemma 1.2 | **Correct**, and tight on Prop 1.1. |
| Conj 1.3 | Well posed. The singleton case is Correct. The "$c\le\log_2M$" heuristic should be labelled Sketch. |
| Prop 3.1 | **Correct after adding "Gauss sum nonzero"** (e.g. $x_1x_2+x_1x_3+x_2x_3$ has a vanishing Gauss sum). Consequence 1 stands, since one instance suffices. |
| §7 "Conj 5.4 not viable (Proved obstruction)" | **Overstated.** Constant entries are compatible with $\lVert B\rVert\le\tfrac12$ (e.g. $0.177$ at $\rho=3$ in a tridiagonal pattern). Prop 3.1 only rules out *separation-type* certificates. Relabel as a Remark. |
| Prop 5.1 | **Correct.** Rechecked: $M\le8n^{2+\epsilon}$; ranks $6,4,8,8,10$ edge by edge; $K_{ij}\subseteq W_i\cap W_j$ needs $m\ge22$; coverage $\ge N/3$; $\lvert W\cap W'\rvert\le m/4$. Cosmetic: $1.5(m-1)(m-2)\ge m^2$ needs $m\ge9$, not $7$. |
| Thm 5.2 | **Correct.** Row $\le0.338+o(1)$, $\mathrm{cap}\le4n^2m^32^{-m}\le10n^2m^32^{-m}$. **Framing overstated:** the markers never accumulate drift, so 4.9's defining feature (no global frame) holds only if the base drift provides it, which is a Sketch. With constant $\beta$ the family is globally tame. |
| Thm 6.1 | **Correct as a theorem**, once "total number of blocks with coset multiplicity $\le M$" is stated. **The claim "empty seed for the §5 family" is WRONG at threshold $\tfrac14$:** with constant $\beta$ the true cluster rows are $0.276>\tfrac14$, so the seed is the whole family. **Fix:** seed threshold $\tfrac12$ ($\lVert B\rVert\le\tfrac12$, $\kappa^2\le\tfrac14$, same proof); then the §5 seed is empty for every admissible drift. "Empty for all of 21 §4" needs rewording: the nested chain lands in (W), 4.9 is empty unless stalled, and the sliding cycle is empty only as one $Q$-class. |
| §6 residual, Conj 6.2 | A reasonable description. Correction: stalled positive-sign chains have $\lambda_{\min}\ge\tfrac23$ (the Gram is $\tfrac12I+\tfrac12\mathrm{KMS}(\tfrac12)$, not KMS), so (C1) is purely a phase question. |
| Editorial | Orphan lines 349–350 after the Hand-back. |

**No Wrong verdict on a theorem.** One false side claim (the §5 empty seed at threshold $\tfrac14$), repaired by changing a constant. The core machinery (Prop 2.1, Thm 4.1, Lemma 4.2, Thm 5.2) is sound.

**Best exponent.** Unchanged: $a=1+o(1)$ on the Thm 6.1 class (with threshold $\tfrac12$). Unconditionally nothing new. Nothing transfers to $T$.

**For the coordinator / REPORT.**
- In the Route 25 section, replace "Thm 6.1 ... (empty for the §5 family and all of 21 §4)" by "(empty for the §5 family after raising the seed threshold to $\tfrac12$; 21 §4.1–4.8 have empty-seed assignments modulo (W))".
- "Cor 4.3: drifting chains close unless the drift stalls" should say "close **if** the Gauss ranks at distances $\le4$ are $\ge3$ or grow at rate $2$".
- Prop 2.1's exactness is general for single pairs; record it as "Prop 2.1 is exact on every pair of pieces".

**Next step (consistent with 25).** The (C1) Gram computation. Positive signs are provably fine ($\lambda_{\min}\ge\tfrac23$ unthickened, $\ge\tfrac13$ thickened), so the computation should target sign/phase patterns close to $\epsilon_{ij}=-\bar u_iu_j$, the only way to push $\lambda_{\min}$ to $0$, and check whether chain Gauss phases can realise them.

