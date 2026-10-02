# Route 58: referee of the conditional chain to $\chi(D^n_2)\ge\tfrac23n-O(\log n)$

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** (with fix) / **Wrong**. Route 39's reset (Thm 6.1 with R5 added) and route 23's Lemmas 1.2, 9.1, 9.2, 16.1, 16.2 were refereed earlier (routes 39, 46, and my `54`). I take them as given and re-derive everything else listed.

**Standing facts used everywhere (checked).**
- After no R1/R5 move ($\lvert K\rvert\ge2$ covers R2, R2'), every non-orthogonal pair is pure-$Z$ with overlap $2^{-\dim(L_k+L_l)/2}$.
- Hence (PZ): $\lvert G_{kl}\rvert\le2^{-\max(d_k,d_l)/2}$.
- Overlapping orthogonal pairs have a corank-1 twisted relative Hessian (Lemma 16.2; this follows from R5 alone, see `54` §5).
- Cor 3.2: $\lvert\langle\mathbf 1_{E'}|\hat s\rangle\rvert^2\le225/32$ for every stabilizer state and every edge set. I rechecked the table $e(d)2^{-d/2}$; the maximum is at $d=5$.

## 1. Route 52 Thm 1.1 / Cor 1.2 (scale-free criterion): **Correct**

- **Step 1.** For $k\ne l$ with $d_k,d_l>h$, $\lvert G_{kl}\rvert\le2^{-(h+1)/2}\le\tfrac1{2r}$ once $h+1\ge2\log_2(2r)$. So $G_{F'}\succeq\tfrac12I$. ✓
- **Step 2.** $P^\perp_{\le h}T=P^\perp_{\le h}f_{F'}$ and $\lVert P_{\le h}f_{F'}\rVert\le\lVert c\rVert\sqrt{\Lambda(h)}$ (Cauchy–Schwarz). So $\lVert c_{F'}\rVert^2\le4(N_m+\lvert\gamma\rvert^2)$. ✓
- **Step 3.** On $E'=\Lambda_2\setminus U_{\le h}$ we have $f_{F'}=T=1$ ($\delta_0$ is not an edge), and $\lvert E'\rvert\ge N_m-re(h)$. ✓
- **Step 4.** Arithmetic: $(2/225)N^2/(N+\lvert\gamma\rvert^2)$ or $N/(2e(h))$. ✓
- **Cor 1.2.** With $\lvert\gamma\rvert^2\le N_m$ the first branch is $\ge N_m/225$ (the file states the weaker $N_m/450$, fine), and the second is $\ge\tfrac23m$ at $h\le H_m$. For $m\ge m_0$ this contradicts $r<\tfrac23m$. So an R1/R5 move always exists, and route 39's reset finishes. ✓
- $h\ge2\log_2(2r)$ and $h\le H_m\approx0.866\sqrt m$ are compatible for large $m$, since $r<m$.

**This is the cleanest statement of what is needed: $\Lambda(h)\le\tfrac14$ for one $h\in[2\log_2(2r),H_m]$ in every residual.**

## 2. Route 52 Thm 2.3 (reduction to (W$_8$)) and Prop 3.4: **Correct**

- **Lemma 2.1.** $\lVert G_{\rm Mid}\rVert\le\tfrac32$ by (PZ). $\Sigma'=G_{\rm Mid}-\mathrm{Gram}(P_{\rm Fl}\hat s_t)\preceq G_{\rm Mid}$. ✓
- **Prop 2.2.**
  - The floor part is $\le\lvert U_{\rm Fl}\rvert2^{-d_k}\le r2^{f-d_k}$. ✓
  - $b_t=G_{tk}-\langle P\hat s_t,P\hat s_k\rangle$, and $\lVert P_{S'}\hat s_k\rVert^2=b^*\Sigma'^{-1}b$. ✓
  - $\lVert b\rVert^2\le2r2^{-d_k}+3r2^{f-d_k}\le4r2^{f-d_k}$ (uses $\mathrm{Gram}(P\hat s_t)\preceq G_{\rm Mid}$ and $f\ge1$). ✓
- **Thm 2.3.** Summing over $\le r$ terms with $d_k>h$ gives $r^22^{f-h-1}+2r^22^{f-h}/\lambda\le\tfrac1{16}+\tfrac2{11}$ under $h-f\ge2\log_2r+3$ and (W$_8$). ✓
- **Prop 3.4.** $\lambda_{\min}(\Sigma')=\min_{\lVert x\rVert=1}\mathrm{dist}(\sum x_t\hat s_t,\mathrm{span\,Fl})^2$ is exact. The **multi-term** Conj 52.1 with $c<1$ beats $11r^22^{f-h}$ for large $m$. ✓
- **The single-term Conj 52.1 does not suffice.** A lower bound on the distance of each single middle state says nothing about $\lambda_{\min}$ of combinations. Route 52 says this itself; I confirm.

**Band-width correction (§1.3): Correct.** Terms with $d_k\ge h+g$ contribute in aggregate $\le r\cdot r2^{h-d_k}\le r^22^{-g}$, so $g=2\log_2r+3$ is needed. Route 47's $\log_2m$ was per term. See §5 for the effect on route 23.

## 3. Route 23 Parts VI–VIII: **Correct**

- **Thm 22.1.**
  - Step 2: far $k$ non-orthogonal to low $j$ gives $2^{-(d_k+d_j)/2}\le2^{-\dim(L_k+L_j)/2}<\theta$, so $\lVert P_{lo}\hat s_k\rVert^2\le\lvert U_{lo}\rvert2^{-d_k}<\lvert\mathcal C_{lo}\rvert4^\ell\theta^2$. The sum is $\le\eta^2/4$. ✓
  - Step 3: $\lVert u\rVert\le\Lambda^{-1/2}$. $\lVert G_{F,hi}u\rVert\le\tfrac r2\theta\lVert u\rVert$ (Frobenius). $\lVert G_{hi}\rVert\le\tfrac32$ because high overlaps are $\le\tfrac1{2r}$. ✓
  - Steps 4–5: $\lVert PS_F\rVert\le\tfrac5{16}$, then as in Thm 13.1. Cluster dimensions are $\le2\log_2(1/\theta)$ by pure-$Z$ closeness. ✓
- **Thm 23.1** ((PC) implies slope $\tfrac23$).
  - (PC) is applied with $\mathcal C$ = cluster and $F$ = far terms; all hypotheses are supplied by Lemma 16.2 and the definition of far.
  - $\theta=\min(\tfrac1{2r},(2\sqrt Cr^{\kappa/2})^{-1})$ gives $\mu'\le\tfrac14$, and $e(\kappa\log_2r+O(1))=O(\log^2m)$. ✓
- **Props 24.1, 24.2, Cor 24.3.**
  - Checked: $\Sigma=G_{hi}-\mathrm{Gram}(P_{lo}\hat s_j)$, so $\Lambda\ge\tfrac12-\lVert P_{lo}S_{hi}\rVert^2$.
  - The $\lambda_{lo}$ bound via $\lVert c\rVert_1\le\sqrt{\lvert\mathcal C_{lo}\rvert/\lambda_{lo}}$. ✓
  - So **Conj 24.4 (no capture: $\lVert P_{lo}S_{hi}\rVert^2\le\tfrac14$) implies $\Lambda\ge\tfrac14$, hence (PC) with $\kappa=6$.** ✓
- **Lemma 26.1.**
  - Cauchy–Binet over $\mathbb Z[i]$-minors (absorb global phases so that entries are units), with $\kappa\ge1$ by independence.
  - Hadamard gives the upper bound, and $\det G=\kappa2^{-\sum d}$. ✓
- **Thm 26.2.**
  - Block diagonality over non-orthogonality components. ✓
  - $\det\Sigma_i=\det G_{C_i}/\det G_{C_i\cap lo}$ (Schur). ✓
  - $\mathrm{tr}\,\Sigma_i\le h_i$ since $\Sigma_i\preceq G_{hh}$, so AM–GM gives $\prod_{j\ge2}\lambda_j\le(h/(h-1))^{h-1}<e$. ✓
- **Cor 26.3.** $16r^2\cdot4^\ell\cdot2^{-D_\theta}\le256r^62^{-D_\theta}$ and $\log_2(256e)<10$. ✓ Note: low terms of positive dimension also count in $\sum_{C_i}d$; only point terms are free, as the text says.
- **Lemma 28.1.** $\Pi_QP_{lo}=0$ for $Q\cap U_{lo}=\emptyset$. ✓
- **Lemma 28.2.**
  - The private sets are disjoint from each other, from $U_{lo}$ and from $Q$.
  - On $\mathrm{Pr}_j$ only $\hat s_j$ lives; on $Q$ only $H_2$ lives.
  - $\lVert\Pi_{Q^c}S_{H_2}\rVert^2\le c_2$ (Frobenius), and $G_{H_2}\succeq\tfrac12$. ✓
- **Thm 28.3.** The threshold $\tau$ and the one-point case $d_j\le D_\theta-6\log_2r-8$ are right. ✓ Cor 28.4 is the contrapositive. ✓
- **Lemma 29.1.** Pigeonhole: some intersection has $\ge2^d/r$ points and is a flat. ✓ **Lemma 29.2** ✓.

## 4. Route 23 Part IX: two lemmas Correct, **the final implication has three gaps**

**Lemma 30.1: Correct.** $\Sigma\succeq G_{hi}-R$ with $R=\mathrm{Gram}(\Pi_{U_{lo}}\hat s_j)$. Note that it is stated with the **cover** $\Pi_{U_{lo}}$, not with the projection $P_{lo}$. The version that can consume a capture bound is Prop 24.2: $\Lambda\ge\tfrac12-\lVert P_{lo}S_{hi}\rVert^2\ge\tfrac12-\sum_j\lVert P_{lo}\hat s_j\rVert^2$.

**Prop 31.1: Correct, and the degenerate-radical caveat is vacuous.**
- $\langle v|\hat s_F\rangle=\langle\Pi_Fv|\hat s_F\rangle$ with $\Pi_Fv\in\mathrm{span}\{\tau_i\}$. ✓ Then $g^*G^{-1}g$. ✓
- The caveat worries that the relative Hessian restricted to $B_i$'s direction space might be degenerate although it is nondegenerate on $M_i=L_F\cap L_i$. **But $B_i=A_i\cap F$ is the intersection of two affine flats, so its direction space is exactly $L_i\cap L_F=M_i$.** The relative phase on $B_i$ *is* the pair's relative phase on its full intersection. Lemma 16.2 / Remark 10.3 then say it is either nondegenerate ($\lvert g_i\rvert=2^{-d/2}$) or corank-1 twisted (Gauss sum 0, so $g_i=0$).
- So $\lvert g_i\rvert^2\in\{0,2^{-d}\}$ always, and the clean bound $\lvert\mathcal T_F\rvert2^{-d}/\lambda_F$ holds with **no genericity assumption**. The caveat paragraph can be deleted.

**Prop 32.1: Correct.** A nondegenerate relative phase on $B_i$ times any affine character still has a nondegenerate Hessian, so the Gauss sum has modulus $2^{m_i/2}$ and the spectrum is flat. Twisted pieces vanish at the trivial character. ✓

**Does Conj 32.2 imply (PC)? Not as stated. Three gaps.**
1. **Per-flat threshold versus sum (main gap).**
   - 32.2 bounds the capture of a *single* band flat by $\tfrac12$.
   - What $\Lambda$ needs is the **sum** over all high flats: $\Lambda\ge\tfrac12-\lVert P_{lo}S_{hi}\rVert^2$. Equivalently, it needs no capture of *combinations* of high flats.
   - With up to $r$ band flats each captured to $\tfrac12$, nothing prevents $\lVert P_{lo}S_{hi}\rVert^2\approx r/2$, or a combination being captured completely.
   - Lemma 30.1's Gershgorin cannot bridge this, because it is in terms of cover, which for fully covered band flats is $\approx1$.
   - **Fix:** either
     - (a) a multi-flat form (exactly Conj 24.4, $\lVert P_{lo}S_{hi}\rVert^2\le\tfrac14$); or
     - (b) a *summable* single-flat form: $\lVert P_{lo}\hat s_F\rVert^2\le K\,r\,2^{-d}$. This is the Bessel scale that well-conditioned families attain by Prop 31.1. Summing over $\le r$ flats with $d>\ell$ gives $\le Kr^22^{-\ell}\le\tfrac18$ for $\ell\ge2\log_2r+\log_2(8K)$.

     Plane chains inside $F$ satisfy (b) with $K\approx4$ (local span), so (b) is consistent with every known example.
2. **Twisted pieces must be allowed.** 32.2 assumes "all with flat spectrum". But the low family restricted to $F$ also contains corank-1-twisted pieces. They are orthogonal to the target ($g_i=0$) but enter $G_{\mathcal T_F}$ and can help others approximate the delta. Omitting them from the hypothesis makes the conjecture weaker than what Prop 31.1 needs. **Fix:** allow pieces whose relative phase is nondegenerate *or* corank-1 twisted.
3. **Dimension range (route 52's correction applies here).** 32.2's range $d\le3\log_2r+4=\ell+\log_2r+O(1)$ is the per-flat band. In aggregate, flats with $d\in(\ell+\log_2r+2,\ell+2\log_2r+3]$ are individually lightly covered ($\le r2^{\ell-d}$ each), but up to $r$ of them can sum to $\Theta(1)$. **Fix:** extend the range to $d\le\ell+2\log_2r+3\approx4\log_2r+O(1)$. Flats above that contribute $\le\tfrac18$ in total.

With fixes 1(b), 2 and 3, the chain closes: Conj 32.2* gives $\Lambda\ge\tfrac14$ (Prop 24.2), hence (PC) with $\kappa=6$ (Prop 24.1), hence $\tfrac23n-O(\log n)$ (Thm 23.1).

## 5. Does route 52's band correction affect route 23?

- **Not** Thms 22.1, 23.1, 26.2, 28.3 or Cor 26.3. None of them uses a band width.
- **Yes** in two places:
  - §25's band description $(\ell,\ell+\log_2r+O(1)]$, which should read $2\log_2r$ in aggregate;
  - Part IX: Conj 32.2's dimension range (gap 3 above), and the sentence "the relevant high flats are in the band $d\le\ell+\log_2r+2$" after Lemma 30.1. That sentence is correct per flat but not for the sum.

## Verdict

**Every proved step in the listed items is Correct:**
- route 52: Thm 1.1, Cor 1.2, Lemma 2.1, Prop 2.2, Thm 2.3, Prop 3.4, and the band correction;
- route 23: Thm 22.1, Thm 23.1, Props 24.1 and 24.2, Lemma 26.1, Thm 26.2, Cor 26.3, Lemmas 28.1 and 28.2, Thm 28.3, Lemmas 29.1 and 29.2, Lemma 30.1, Props 31.1 and 32.1.

The Prop 31.1 caveat is **vacuous** (the direction space of $A_i\cap F$ is exactly $L_i\cap L_F$), so 31.1 holds unconditionally.

**Gap-fixable: "Conj 32.2 implies (PC)" is not valid as stated.**
- It needs a summable per-flat bound, $K r2^{-d}$ rather than $\tfrac12$, or the multi-flat form.
- It needs to allow corank-1-twisted pieces.
- It needs the range extended to $d\le\ell+2\log_2r+3$.

**"Conj 52.1 implies the result" holds only in its multi-term form** (route 52 Prop 3.4), as route 52 itself notes.

**Exact final hypothesis.** Either of the following suffices, together with route 39's reset.

- **(H$_{52}$) (multi-term no fine leakage).** There are $c<1$ and $C$ with the following property. In every residual configuration take $f=\lceil2\log_2(2r)\rceil$ and $h=H_m$. Then every unit combination $x$ of the terms of dimension in $(f,h]$ satisfies
$$\mathrm{dist}\Big(\sum x_t\hat s_t,\ \mathrm{span}\{\hat s_l:d_l\le f\}\Big)^2\ \ge\ 2^{-ch}m^{-C}.$$
  Chain: Prop 3.4, then (W$_8$), then Thm 2.3, giving $\Lambda(h)\le\tfrac14$, then Cor 1.2.
- **(H$_{23}$) (Conj 24.4 = no capture).** In every $\theta$-cluster with $\ell=\lceil2\log_2r\rceil+O(1)$, $\lVert P_{lo}S_{hi}\rVert^2\le\tfrac14$. Chain: Prop 24.2, then (PC), then Thm 23.1.
  - (H$_{23}$) is implied by the corrected single-flat **Conj 32.2\***: for every band flat $F$ ($\ell<d\le\ell+2\log_2r+3$), the projection of $\hat{\mathbf 1}_F$ onto the span of the $\le r$ restricted low pieces (nondegenerate or corank-1 twisted relative to $\omega_F$, pairwise post-R5) is $\le Kr2^{-d}$, with $\ell\ge2\log_2r+\log_2(8K)$.

**Completeness.** Under (H$_{52}$) or (H$_{23}$), the implication to $\chi(D^n_2)\ge\tfrac23n-O(\log n)$ is **complete**. Every step is re-derived here, except route 39's reset and the R5 lemmas, which were refereed earlier. Under Conj 32.2 **as written** it is **not** complete, because of the three gaps in §4.
