# Referee 34: route 29 (distinct-phase hubs)

**Status (2026-09-27): DONE; see Hand-back.** No Wrong verdict on a lemma or theorem. Lemma 2.1, Prop 3.1, Prop 3.2, Lemmas 2.2–2.5, Prop 4.1, Thm 4.2, Cor 4.3, Prop 4.4, Cor 4.8, Lemmas 5.2–5.3 and Thm 5.4 are Correct (Thm 5.4 needs one omitted tail term, which is negligible). **Gap:** the headline reduction "(C2) reduces to (C1$^+$) plus (W)" (§0 item 3, Cor 4.7's bullets, §5.2's containment). The star–star entry carries $2^{z-m}$, and nothing bounds the hull excess $z-m$. Star pairs with hull excess $\gg\log M$ are a residual that (C1$^+$) does not contain. §5.2(iii) is Correct after a fix to the perturbation size. Remark 4.5 has one false "same span".

Referee: agent 34. I use freely what is refereed: 21 Lemma 1.1, Lemma 2.1 and Cor 3.2; 10 Lemmas 1.2–1.3 and Thm 1.4; 04 Lemmas 2.1, 3.1, 4.1, 5.1 (06); 06 §1 Remark 2; 25 Prop 2.1, Lemma 4.2, Thm 4.1, Prop 5.1, Thm 5.2 and Thm 6.1 (31, with 31's fixes). Notation is 29's.

## (1) Lemma 2.1, Prop 3.2, Prop 3.1

### Lemma 2.1 (rank transport). Verdict: Correct
- *The form.* For a Clifford phase $\omega$ on a flat, $\beta_\omega(h,h')=D_hD_{h'}\omega$ is constant, $\pm1$-valued and multiplicatively bilinear. So it is a symmetric $\F_2$-matrix. Its diagonal $\beta(h,h)$ is linear in $h$ and records the $i$-parts: for $i^{x_1}$, $\beta(e_1,e_1)=-1$.
- *Radical.* $D_h\omega$ is constant iff $\beta(h,\cdot)\equiv1$, diagonal included. If $D_h\omega\equiv c$, then $D_h\omega(x+h)=\bar c$ forces $c=\pm1$ and $\beta(h,h)=c^{-2}=1$. So the radical is exactly $\ker\beta$, as in 15 (L1).
- *Additivity.* $D_hD_{h'}$ is multiplicative under pointwise products. On $W$ we have $\bar Q\omega'=(\bar Q\omega)(\bar\omega\omega')$ pointwise, and second differences with $h,h'\in\vec W$ at $x\in W$ stay in $W$. So $\beta_{\bar Q\omega'}\vert_{\vec W}=\beta_{\bar Q\omega}\vert_{\vec W}+\beta_{\bar\omega\omega'}\vert_{\vec W}$ over $\F_2$.
- *Rank steps.* Rank is subadditive over $\F_2$. The restriction of a form to $\vec W\subseteq\vec A$ has rank $\le\mathrm{rk}_Q(\tau)$, since a submatrix never has larger rank. Extending from $\vec W$ to $\vec A'$ borders the matrix by $e'$ rows and $e'$ columns, which adds at most $2e'$ to the rank; no alternating hypothesis is needed. All three steps hold.
- *Path version.* Induction with $e=\mathrm{codim}_{A_s}W_{s-1,s}$. Correct.
- *Sharpness check.* 25 Prop 1.1: $\tau$ is tame of order $m/2$ for both frames. Transport from $\tau$ to itself gives $\rho=0$, $e'=0$ and equality. Fine.

### Prop 3.2 (a high-dimensional hub is a tame star). Verdict: Correct
- $\bar Q_0\omega_0\equiv1$ on $A_0$, so $\mathrm{rk}_{Q_0}(\tau_0)=0$. Lemma 2.1 gives $\mathrm{rk}_{Q_0}(\tau_l)\le\rho_{0l}+2e_{0l}$. The inequality is in fact strict for compatible $l$, since $\rho<g_M$.
- 10 Lemma 1.2: $\bar Q_0\tau_l$ has no zeros on $A_l$, so its Fourier support is one coset of $R_{Q_0}(\tau_l)^\perp$. Then 10 Thm 1.4 with $\Phi=Q_0$ gives the displayed bound for every sub-target. There is no conditioning hypothesis, as claimed.
- *Last line.* We need $D(r)2^{-r}\le F/M=\rho_k/(NM)$. With $D(r)\le(r+1)^k$ and $N\le n^k/k!$, it suffices that $r\ge k\log_2n+\log_2M+k\log_2(r+1)+C_k$. The hypothesis is stated with $m_l$ in place of $r_l$. That is fine, because $r\mapsto r-k\log_2(r+1)$ is increasing for $r\ge2k$ and $r_l\le m_l$. So $r_l\ge m_l-g_M-2e$ satisfies it. $\lvert K_0\rvert\le M$ gives $\le F$.
- *Scope (not an error).* The proposition holds for **any** piece $\tau_0$. It uses neither crowdedness nor distinct phases. Its content is "one frame, all members tame", which is exactly 10 Thm 1.4. The sentence "a hub is not an obstruction to the capture of its own star" is right. As 29 says, everything rests on star–star interaction (see (3)).

### Prop 3.1 (Kerdock-type hubs are low-dimensional). Verdict: Correct
- Crowdedness gives $\sum_{\rm compatible}2^{-c_{jl}}>\tfrac14$ over $\le M$ terms. So some compatible $l$ has $2^{-c_{jl}}>1/(4M)$, i.e. $c_{jl}<\log_2(4M)$.
- For that $l$: $\dim W_{jl}\le\rho_{jl}+\delta<g_M+\delta$ and $m_j=\dim W_{jl}+c_{jl}$. The bound follows.
- The hypothesis is needed only for that one neighbour.
- "Post-R5 at codimension $0$": radical $0$ means no shared $X$-type stabilizer, so the cluster is post-R5 (06 §2). Fine.
- *Wording.* "High-dimensional hubs are low-rank hubs: $\rho<g_M\ll m$". Compatibility **defines** $\rho<g_M$. The content of Prop 3.1 is that $\dim W-\rho$ must be large, i.e. a high-dimensional hub has neighbours with large relative radicals. Say it that way.

## (2) Lemmas 2.2–2.5

### Lemma 2.2 (excision). Verdict: Correct
- $v=\sum_i\mathbf 1_{E_i}v$, and the $\mathbf 1_{E_i}V$ are mutually orthogonal, having disjoint supports. So $V\subseteq\bigoplus_i\mathbf 1_{E_i}V$. Capture is monotone, and it is additive on orthogonal sums. Any partition works, flats or not.
- *Cell count.* $A_l\cap(x+U)$ is empty or a coset of $\vec A_l\cap U$. So $A_l$ meets $2^{m_l-\dim(\vec A_l\cap U)}\le2^t$ cells, and $\dim(\vec A_l\cap U)\ge m_l-t$. Correct.
- The remark "excision never costs conditioning" is right. It is 04 Lemma 5.1 without the compatibility hypothesis, and the proof is the same.

### Lemma 2.3 (class-private mass). Verdict: Correct
- Every $v_g$ with $g\ne f$ vanishes on $P_f$, so $\mathbf 1_{P_f}v=\mathbf 1_{P_f}v_f$. The $P_f$ are disjoint, so $\lVert v\rVert^2\ge\sum_f\lVert\mathbf 1_{P_f}v_f\rVert^2\ge\eta\sum_f\lVert v_f\rVert^2$. Any decomposition $v=\sum v_f$ works.
- Cauchy–Schwarz then gives $\mathrm{cap}\le\eta^{-1}\sum_f\mathrm{cap}(V_f)$. Correct.
- *Span-condition example.* It needs $P_f$ to be a product set $\F_2^Y\times P'_f$. That holds in the application ($P_f=\{z=f\}$). State it.

### Lemma 2.4 (Warning hull). Verdict: Correct
- $\tau_l=\mathrm{const}\cdot\mathbf 1_{A_l}\tilde\omega_l$ on $H$, where:
  - $\mathbf 1_{A_l}$ is a function of $c_l$ affine forms (degree $1$ each);
  - $\tilde\omega_l=\lambda_li^{e_l}$ has a degree-1 low bit and a degree-2 high bit (06, intrinsic coordinates).

  So each piece costs degree $c_l+3$, and $V\subseteq W:=\{$functions of $\Theta\}$.
- Point capture is monotone, $c_V\le c_W$, and $c_W(x)=1/\lvert\Theta^{-1}\Theta(x)\rvert$ (04 Lemma 3.1 step 1, with $W$ the full fibre-function space).
- The fibre of $x$ is nonempty and cut out by polynomials of degree sum $\Delta$. Warning's second theorem gives $\ge2^{h-\Delta}$ points (trivially true for $\Delta\ge h$).
- 04 Lemma 4.1 on $H$ gives $\binom nk\mathrm{cap}\le\min(D(h),2^{\Delta-h}D(h)^2)$.
- At $c_l=0$ this is 06 §1 Remark 2 ($2^{3N-d}$). Correct.
- *Cosmetic.* "Then $\binom nk\mathrm{cap}<1$" when $\Delta\le h/2$ and $h\ge d_k$: the definition of $d_k$ gives $\le1$, not $<1$.
- *Prop 3.3(b) bookkeeping.* $\Delta_0$ is summed over **all** pieces meeting $A_0$: incompatible ones, and $\tau_0$ itself ($+3$). The reading "roughly $2^c(c+3)\le m/2$" counts only the compatible neighbours. It is a heuristic reading, not the hypothesis. (b) itself is stated correctly.

### Lemma 2.5 (tensor thickening is free). Verdict: Correct
- $V\subseteq V_{\mathcal A}\otimes\mathbb C^{\F_2^T}$, whose projection is $P_{\mathcal A}\otimes I$. Also $\psi=\sum_u\psi_u\otimes\delta_u$ with $\psi_u=N^{-1/2}\mathbf 1_{\Lambda_{k-\lvert u\rvert}(Y)}$. So the capture is $\sum_u\binom{n-t}{k-\lvert u\rvert}N^{-1}\mathrm{cap}(V_{\mathcal A};D^Y_{k-\lvert u\rvert})$.
- There are $\binom tj$ words $u$ of weight $j$, and $\sum_jw_j=1$ by Vandermonde. Correct.
- The $j=k$ term has target $D^Y_0=\delta_0$, a stabilizer state, but its weight is $\binom tk/N$. The Consequence is correct: $w_jCM^a\rho_{k-j}/\binom{n-t}{k-j}=CM^a\binom tj\rho_{k-j}/N$, with $\rho_0=1$.
- Here $M$ may be taken to be the number of **distinct** $a_l$.
- *Improvement for Remark 2 after Thm 5.4 (coupled twists).* Slicing along $z=u$ gives exactly the same weights: $\mathrm{cap}\le\sum_u\binom{n-t}{k-\lvert u\rvert}N^{-1}\mathrm{cap}(\mathcal A_u;D^Y_{k-\lvert u\rvert})$, where $\mathcal A_u$ is the cell family at $z=u$. So the factor $2^t$ in that Sketch is unnecessary. A $\max_u$ of the cell bounds suffices.

## (3) §4: Prop 4.1, Thm 4.2, Cor 4.3, Prop 4.4 / Remark 4.5, Thm 4.6, Cor 4.7, Cor 4.8

### Prop 4.1 (collision numbers). Verdict: Correct
- $(\eta+R^\perp)\cap(\xi+R_Z^\perp)\ne\emptyset$ iff $\eta+\xi\in R^\perp+R_Z^\perp=(R\cap R_Z)^\perp$. When nonempty, it is a coset of $(R+R_Z)^\perp$. Both are standard.
- In 25 Prop 2.1's general form, $N_i=\max_\xi\lvert S_i\cap(\xi+R_Z^\perp)\rvert$ (the kernel shift $\eta_0$ is absorbed in the max).
- All the $\eta_t$ whose cosets meet a given $\xi+R_Z^\perp$ agree with $\xi$, hence with each other, on $R\cap R_Z$. So there are at most $\nu_i$ of them, and $N_i\le\nu_i2^{n-\dim(R^{(i)}+R_Z)}$. The rest is 25's step 5 verbatim.
- $\nu_i$ depends on the pair (through $R_Z$). That is fine: the entry is per pair.

### Thm 4.2. Verdict: Correct
- It is 21 Lemma 1.1 with $\kappa_i\le\lVert\hat P_{S_i}\bar Q_iu'\rVert^2$ (10 Thm 1.4), $\hat P_{S_i}\preceq\sum_t\hat P_{\eta_t+R^{(i)\perp}}$ and Lemma 1.3 per coset. Entries from Prop 4.1 are valid upper bounds on the sup-cosines. $B$ is nonnegative and symmetric, as Lemma 1.1 needs.
- *Presentation.* Stars with per-piece blocks have blocks of varying dimension. The second displayed inequality, with one $R^{(i)}$ per class, does not literally cover them. The cost is then $\sum_{l\in C_i}D(r_l)2^{-r_l}$. Cor 4.3 handles the entries. Say so in one line.

### Cor 4.3 (Kraft form; stars). Verdict: Correct
- $N_a\le\sum_{l\in C_a}2^{n-\dim(R_l+R_Z)}$, since each piece contributes one coset (10 Lemma 1.2). Also $\dim(R_l+R_Z)=r_Z+\mathrm{codim}_{R_l}(R_l\cap R_Z)$. Then $2^{z+r_Z-2n}N_1N_2=2^{z-r_Z}\prod_a\sum_l2^{-\mathrm{codim}}$, and $z-r_Z=\mathrm{rk}_Z$. Correct.
- *Star form.* $\mathrm{codim}_{R_l}(R_l\cap R_Z)\ge r_{\min}-r_Z$. So $b^2\le pp'\,2^{\mathrm{rk}_Z+2r_Z-2r_{\min}}=pp'\,2^{2(z-r_{\min})-\mathrm{rk}_Z}$, which is the display. With $r_{\min}\ge m-g_M-2e$ (Prop 3.2) it becomes the last form. Correct.
- **But note what the bound contains.** $z=\dim Z$ with $Z\supseteq U_K\cap U_{K'}$. For stars, $U_K\cap U_{K'}$ is a union of many pairwise intersections $A_l\cap A_{l'}$. Its affine hull can have dimension far above $m$, up to about $m$ plus the extension spans. The factor $2^{z-m}$ is then large. This matters in Cor 4.7 below.

### Prop 4.4 (sharpness model). Verdict: Correct
- Per coordinate pair, $\sum_{a,b}(-1)^{ab+\xi_1a+\xi_2b}=\sum_a(-1)^{\xi_1a}\cdot2[a=\xi_2]=2(-1)^{\xi_1\xi_2}$. So $X_{\lambda\lambda'}=2^{-2r}\cdot2^r(-1)^{q(\lambda+\lambda')}=2^{-r}(-1)^{q(\lambda+\lambda')}$.
- $q(\lambda+\lambda')=q(\lambda)+q(\lambda')+B(\lambda,\lambda')$. The diagonal signs drop out.
- Isotropic case: $DJD$, norm $s$. Nondegenerate case: $\lambda\mapsto B(\lambda,\cdot)\vert_{\Lambda_0}$ is a bijection onto $\widehat{\Lambda_0}$, so the matrix is a character table (symmetric Hadamard) with norm $\sqrt s$.
- Prop 4.1's value: $R_Z=0$ ($q$ is nondegenerate), $\mathrm{rk}_Z=2r$, $\kappa_i=2r$, $\nu_i=s$ (all functionals agree on $0$). So $\epsilon\le s2^{-r}$, attained in the isotropic case. Correct. (Isotropy forces $s\le2^r$, so $\epsilon\le1$ is consistent.)

### Remark 4.5. Verdict: the identity is Correct; one "same span" claim is false; "never more" is right in the precise sense below
- $s^{-1/2}\sum_{\lambda\in\Lambda_0}2^{-r}\chi_\lambda\mathbf 1_Z=s^{1/2}2^{-r}\mathbf 1_{\Lambda_0^\perp}$. It has unit norm, and $s^{1/2}2^{-r}=2^{-(2r-t)/2}$. Correct.
- The regrouped class is $\mathrm{span}\{\mathbf 1_{c+\Lambda_0^\perp}\}$: strictly glued, one Fourier coset $\Lambda_0$, core $\Lambda_0^\perp$. Prop 2.1 with $s=1$ gives $\epsilon^2\le2^{2r-2(2r-t)}$, i.e. $\epsilon\le s2^{-r}$, the same number. Correct.
- *"Never more", made precise (Proved here).* Let the $s$ distinct cosets $\eta_t+R^\perp$ be regrouped into the smallest single coset. That coset is $\eta_1+R'^\perp$ with $R'=\{h\in R:(\eta_t+\eta_1)(h)=0\ \forall t\}$ and $t'=\mathrm{codim}_RR'$. It contains $2^{t'}$ cosets of $R^\perp$, so $t'\ge\log_2s$, and $t'$ can be as large as $s-1$.
  - Always $\kappa-t'\le\kappa'\le\kappa$.
  - In the **concentrated** case ($\nu=s$: all $\eta_t$ agree on $R\cap R_Z$) we have $R\cap R_Z\subseteq R'$, hence $\kappa'=\kappa-t'$. The regrouped $s=1$ bound is then $2^{t'_1+t'_2}\cdot2^{\mathrm{rk}_Z-\kappa_1-\kappa_2}\ge s_1s_2\cdot2^{\mathrm{rk}_Z-\kappa_1-\kappa_2}$, with equality iff the $\eta_t$ form a coset of a subspace, as in Prop 4.4.
  - In the **spread** case regrouping can cost nothing ($\kappa'=\kappa$), but then $\nu$ is small anyway.

  So "never more" is right in this sense. It should not be read as "every concentrated hub cluster hides a glued sub-cluster of core $m-\log_2s$": the shrink is $t'\ge\log_2s$, with equality only for affine $\{\eta_t\}$.
- **False as stated:** "$(-1)^{\ell_S\ell^\ast}\mathbf 1_V$ span the same space as $\mathbf 1_{V\cap\ker\ell^\ast}$ together with $\{\chi_{\ell_S}\mathbf 1_{V\setminus\ker\ell^\ast}\}$." We have $\phi_S\mathbf 1_V=\mathbf 1_{V\cap\ker\ell^\ast}+\chi_{\ell_S}\mathbf 1_{V\setminus\ker\ell^\ast}$. So the left span is **contained** in the right one, with codimension $\le1$. Generically the codimension is exactly $1$: when the $\chi_{\ell_S}$ are independent on $V\setminus\ker\ell^\ast$, $\mathbf 1_{V\cap\ker\ell^\ast}$ is not in the left span. Replace "span the same space as" by "lie in the span of". Nothing downstream uses equality.
- The "Consequence for (W)" is interpretive, not Proved. Label it Sketch.

### Thm 4.6 (closure anatomy with star classes). Verdict: Correct, with 31's bookkeeping condition
- 25 Thm 6.1 (Correct per 31) allows any assignment into tame classes and any valid cosine bounds. Stars are $Q_j$-tame classes (Prop 3.2). Prop 4.1 bounds are valid. The block-threshold translation (ii) follows from $r_l>m_l-g_M-2e$. Correct.
- *31's condition applies.* The Kraft-closure step needs the **total number of blocks, with coset multiplicity**, to be $\le M$, or else the threshold $1/(8\sum_is_i)$.
  - Per-piece blocks in stars satisfy it.
  - A class charged through a core with $s_i$ cosets (Thm 4.2's second form) contributes $s_i$ blocks. In the §5 family $s_i=2+2\lvert\mathcal S\rvert$ against $\lvert\mathcal S\rvert$ pieces, so $\sum s_i\approx2M$.

  State the condition, or use $1/(8\sum_is_i)$.
- *Threshold.* 31 showed that the seed threshold can be raised from $\tfrac14$ to $\tfrac12$ at no cost. Use $\tfrac12$ here too; (i) should read "row sum $>\tfrac12$".
- "Crowding inside a star never seeds": correct, since entries exist only between different classes.
- (iii), unbalanced hubs: the greedy only picks $e$-balanced centres. Unbalanced ones stay singletons and may seed. Correctly listed.

### Cor 4.7 (merge or separate). Verdict: the displayed inequalities are Correct; the reduction drawn from them is a Gap
- *Inequality.* $\sqrt{pp'}\,2^{(z-m)+g-\mathrm{rk}_Z/2}>1/(8q)$ iff $\mathrm{rk}_Z<2(z-m)+2g+\log_2(pp')+2\log_2(8q)$. Correct. Since $\mathrm{rk}_Z\ge0$, it also forces $z>m-g-\tfrac12\log_2(pp')-\log_2(8q)=m-O(\log M)$. Correct.
- *Merge inequality.* On $\vec A_{l'}\cap\vec Z$ the $Q_K$-form of $\tau_{l'}$ is its $Q_{K'}$-form plus the frame difference, whose rank there is $\le\mathrm{rk}_Z$ (restriction). Extending to $\vec A_{l'}$ adds $\le2e'_{l'}$. This needs $A_{l'}\cap Z\ne\emptyset$. Correct.
- **Gap: "a seeding pair of stars has nearly equal hulls and frames that differ by rank $O(\log M)$ on the hull intersection".** The derived condition is $\mathrm{rk}_Z<2(z-m)+O(\log M)$. That is $O(\log M)$ only if $z-m=O(\log M)$, and nothing bounds $z$ from above.
  - $Z\supseteq U_K\cap U_{K'}$, and for two stars $U_K\cap U_{K'}$ is a union of up to $pp'$ pairwise intersections $A_l\cap A_{l'}$ lying in the members' own extension directions. Its affine hull can have dimension $m+\Omega(\min(\epsilon_K,\epsilon_{K'}))$, where $\epsilon$ is the extension span (Def 1.1), up to about $m+pe$.
  - Example: take $Z$ with $r_Z=0$ (frames differing by full rank on $Z$) and $z=2m-2g$. The Cor 4.3 bound is $\sqrt{pp'}\,2^{z-m+g-z/2}=\sqrt{pp'}$, which is $\ge1$ although the frames are as different as possible.
  - So Cor 4.3 cannot separate two stars with large hull excess, whatever their frames. This is exactly the extension-span obstruction 29 itself isolates in Prop 3.3(c) and §5.2 item 4: a genuine adversary **must** have large extension spans. But large extension spans are precisely what makes the Cor 4.3 entry useless.
  - Consequently §0 item 3 ("(C2) reduces to (C1$^+$) ... plus (W) shifted up by $O(\log M)$"), the sentence after Cor 4.7, and §5.2's "the (C2) residual is contained in (C1$^+$)" are **not proved**. The residual must include:
    - **(C2$'$) Star pairs with large hull excess.** Stars $K,K'$ with $z(K,K')-m\gg\log M$ whose Cor 4.3 rows exceed the threshold, with no constraint on the frame difference.
  - A possible repair (Sketch, not checked): use the unsimplified first display of Cor 4.3. There $\mathrm{codim}_{R_l}(R_l\cap R_Z)\ge\dim R_l-\dim(\vec A_l\cap R_Z)$, which is large for members whose own overlap with $Z$ is small. Then split $Z$ into the member-wise intersections by Lemma 2.2 before applying Prop 2.1, so that each cell has $z\le m$. Excision of the **target** side is free, but Prop 2.1 needs a flat $Z$ containing $U_1\cap U_2$ for the **whole** span. Per-cell cosines of whole classes are not given by Prop 2.1 as it stands.
- *Drift bullet.* It is labelled Sketch. Fine.

### Cor 4.8 and its example. Verdict: Correct
- Lemma 2.3, then 21 Cor 3.2 inside each class: $\mathrm{cap}(V_f)\le(1-\gamma)^{-1}\sum_{j\in f}F_j\le2\sum_{j\in f}F_j$. Also $F_j\le F$. Correct.
- *Example.* $P_f=\F_2^Y\times\{f\}$ is disjoint from the supports $z\in\{0,g\}$, $g\ne f$. All pieces of class $f$ share $\beta_f=2^{-1/2}(\delta_0+\delta_f)$, so $\eta=\tfrac12$ holds for all of $V_f$ at once.
- The twist $\phi_f$ is one global phase per class, so it cancels in every relative phase inside the class. The class is then 25 §5 with $L=\{f\}$. Lemma 4.2 with a single direction is not literally covered ($\lvert L\rvert\ge2$ was assumed), but I re-derived it: $\mathrm{core}=\vec A=V_W\oplus\langle f\rangle$, $R=R_y\oplus\langle f\rangle$, and $E=-\lvert W\triangle W'\rvert-\mathrm{rk}$ as before. So the row is $\le0.35$, including the $d\ge m$ tail $n2^{-m}$.
- The capture $2^{-\Omega(\sqrt n)}$ uses 25 Thm 4.1's costs $D(m+1)2^{-(m+1)}$, not Cor 4.8's $MF$. The text says so ("Thm 5.2's proof applies"). Fine.
- Row $\ge(\lvert L\rvert-1)/4$: codimension $1$, relative rank $2$, term $2^{-1-1}$. Correct.

## (4) §5.1: Prop 5.1, Lemmas 5.2–5.3, Thm 5.4

### Prop 5.1. Verdict: Correct
- **(a)** $t\le\epsilon\log_2n+3$ gives $2^t\le8n^\epsilon$ and $\lvert\mathcal S\rvert=(2^t-1)(2^t-2)/6\le\tfrac{64}6n^{2\epsilon}\le10.7\,n^{2\epsilon}$. The number of $(p,i)$ is $\le P(n'-m+1)\le2n\cdot n$ (as in 31). So $M\le21.4\,n^{2+2\epsilon}\le22\,n^{2+2\epsilon}$. Correct.
- **(b)** Every $S\ni0$, so the $z=0$ layer points are exactly 25's. Correct.
- **(c)** Two distinct 2-planes meet in a line or in $0$, giving codimension $1$ or $2$. The relative phase $(-1)^{\ell\ell^\ast}$ with $\ell=\ell_S+\ell_{S'}$:
  - its bilinear form $\ell(h)\ell^\ast(h')+\ell(h')\ell^\ast(h)$ is alternating, of rank $2$ iff $\ell,\ell^\ast$ are independent on $V_W$;
  - it vanishes on the radical $\ker\ell\cap\ker\ell^\ast$, so its Gauss sum is nonzero.

  Row: $\sum_{S'\ne S}2^{-c-1}\ge(\lvert\mathcal S\rvert-1)/8$, and $\lvert\mathcal S\rvert-1\ge\tfrac{(4n^\epsilon-1)(4n^\epsilon-2)}6-1\ge n^{2\epsilon}$ for $n\ge n_0(\epsilon)$. Correct.
- **(d)** A nonzero $z\in\F_2^t$ lies in $(2^t-2)/2=2^{t-1}-1$ planes, which is $\ge3$ for $t\ge3$. Correct.
- **Bad-event probability.** $(\ell_S+\ell_{S'})\vert_{V_W}$ is uniform on $V_W^\ast$, and there are two bad values, so the probability is $2^{1-m}$. There are $\le2n^2\lvert\mathcal S\rvert^2$ events. Correct.
- 29's Hand-back says 25 Prop 5.1(c),(e) are "not yet refereed". **They now are:** Correct, per referee 31.

### Lemma 5.2 (tensor reduction). Verdict: Correct
$\tau_{p,i,S}=(2^{-m/2}\omega_{p,i}\phi_S\mathbf 1_{V_W})\otimes(2^{-1}\mathbf 1_S)$, with $\lvert S\rvert=4$. Lemma 2.5 applies, and the weights sum to $1$, so the $\max_{k'\le3}$ form follows.

### Lemma 5.3 (collision numbers). Verdict: Correct
- **(i)** $(-1)^{ab}=\tfrac12(1+(-1)^a+(-1)^b-(-1)^{a+b})$, and $\widehat{\mathbf 1_{V_W}}$ is supported on $V_W^\perp$ ($V_W$ is linear). So the cosets are $\{0,\ell^\ast,\ell_S,\ell_S+\ell^\ast\}+V_W^\perp$, and $s\le2+2\lvert\mathcal S\rvert$.
- **(ii)** $Z=V_W\cap V_{W'}=V_{W\cap W'}$, of dimension $m-d$. For $i\le s<j$ in a sliding order, $W_i\cap W_j\subseteq W_s\cap W_{s+1}$, so each (A2) step restricts to rank $\le2$ on $V_{W_i\cap W_j}$. The markers $\mu_i+\mu_j$ have rank $\le12$. So $r_Z\ge m-d-2d-12\ge m/4-12$ for $d\le m/4$. Correct.
- **(iii)** $R^{(i)}\cap R_Z=R_Z$, since $R_Z\subseteq V_{W\cap W'}\subseteq V_W$.
  - $R_Z$ depends only on the frames $\omega$, which are fixed before the $\ell_S$ are drawn. So each non-structural coincidence has probability exactly $2^{-\dim R_Z}$: a uniform $\ell_S$ or $\ell_S+\ell_{S'}$ restricted to $R_Z$ hits a fixed functional.
  - The structural coincidences $\{0,\ell^\ast\}$ and $\{\ell_S,\ell_S+\ell^\ast\}$ (when $\ell^\ast\vert_{R_Z}=0$) give classes of size exactly $2$. So $\nu\le2$.
- *Count.* Pairs of clusters at distance $\le m/4$ in one ordering: $\le2n^2\cdot m/2$. Pairs of functionals: $\le(2+2\lvert\mathcal S\rvert)^2=O(n^{4\epsilon})$. So there are $O(n^{2.5+4\epsilon})$ events, which is $\le O(n^{3+4\epsilon})$ as stated, each of probability $\le2^{12-m/4}$. The sum is $o(1)$. Correct.
- The $\ell_S$ are shared by all windows, so the events are dependent. A union bound does not care.

### Thm 5.4. Verdict: Correct after adding one negligible tail term
- *Entry.* $Z=V_{W\cap W'}$ (the minimal admissible flat), $z=m-d$, $\kappa_i=m-r_Z$. The exponent is $\mathrm{rk}_Z-2m+2r_Z=z+r_Z-2m=2z-\mathrm{rk}-2m=-2d-\mathrm{rk}$. So $b\le\sqrt{\nu\nu'}\,2^{-d-\mathrm{rk}/2}$. Correct. Here $\mathrm{rk}$ is the rank of the **frame** difference $\bar\omega_{p,i}\omega_{p,j}$. That is what 25 Prop 5.1(c)'s marker ranks bound, with the twists never entering the frames. Correct.
- *Row sum, recomputed.* Two neighbours at each distance, each $\le2\cdot2^{-d-\mathrm{rk}(d)/2}$, so the coefficient is $4$:
  - $d=1..5$: $2^{-4},2^{-4},2^{-7},2^{-8},2^{-10}$, from ranks $6,4,8,8,10$;
  - $6\le d\le m/4$: $\le\sum_{d\ge6}2^{-d}=2^{-5}$.

  So $4\times0.168945=0.67578$.
  - Same ordering, $m/4<d<m$: $2s\sum_{d>m/4}2^{-d}\le2s2^{-m/4}$ (29 writes $4s2^{-m/4}$, which is also valid).
  - Different orderings: $\le2n^2\,s\,2^{-3m/4}$.
  - With $s\le22n^{2\epsilon}$ and $m=\lceil\sqrt n\rceil$ both are $o(1)$. So $\theta\le0.676+o(1)<0.7$. Correct.
- **Omitted term.** Same ordering, $d\ge m$ (disjoint windows). After the tensor reduction the flats are the **linear** subspaces $V_W,V_{W'}$, which meet in $\{0\}$, not in $\emptyset$. Then $Z=\{0\}$, $z=r_Z=0$, and $R\cap R_Z=0$, so every functional agrees there and $\nu=s$. The entry is $b\le s2^{-m}$, and there are up to $n'$ such clusters in the row. This is the same slip 31 found in 25 Cor 4.3.
  - Add $n\,s\,2^{-m}\le22n^{1+2\epsilon}2^{-\sqrt n}=o(1)$.
  - Alternatively, read the last term as "all other clusters" ($\le2n^2$ of them, each $\le s2^{-3m/4}$).

  Nothing changes.
- *Costs.* Cluster $C_{p,i}$ has one frame $\omega_{p,i}$ and $s$ cosets of $V_W^\perp$. By 10 Thm 1.4 and Lemma 1.3 on the layer $k'$ of $\F_2^Y$, its cost is $\le s\,\Sigma(V_W)/\binom{n'}{k'}\le s\,D_{k'}(m)\,2^{-m}\le s(m+1)^32^{-m}$. This includes $k'=0$, where $\Sigma(V_W)=2^{-m}$. Correct.
- *Total.* $\tfrac1{0.3}\cdot2n^2\cdot22n^{2\epsilon}(m+1)^32^{-m}=146.7\,n^{2+2\epsilon}(m+1)^32^{-m}\le150(\dots)$. Here $s\le2+21.4n^{2\epsilon}\le22n^{2\epsilon}$ once $n^{2\epsilon}\ge4$. Correct. $2^{-\sqrt n(1-o(1))}\ll F=\Theta(n^{-3})$. Correct.
- *Probability bookkeeping.* The orderings (25 Prop 5.1, success probability $>0.16$) and the $\ell_S$ (failure $o(1)$) are independent draws. Both succeed with positive probability. Correct.
- *Independent sanity check.* After the tensor reduction each cluster span lies in $\omega_{p,i}\cdot\mathrm{span}\{\chi_\xi\mathbf 1_{V_W}\}$ over the $2+2\lvert\mathcal S\rvert$ functionals. This is a character-type family on one $m$-flat, so the whole span of a cluster captures $\le s\,D(m)2^{-m}$ by itself. Only the cross-cluster conditioning needs the argument, and the argument supplies it. The conclusion is believable.
- *Remark 1.* "Without the collision refinement Gershgorin fails by $n^{2\epsilon}$": right for this class assignment, since with $s^2$ the $d=1$ entry is $\approx22n^{2\epsilon}2^{-4}$. Singleton classes fail too (same-flat pairs have entry $2^{-1}$, with $\lvert\mathcal S\rvert$ of them). Fine.
- *Remark 2 (coupled twists, Sketch).* See the Lemma 2.5 note in (2): slicing along $z$ carries weights summing to $1$, so the $2^t$ factor can be dropped. The union bound over the $\lambda_{S,r}$ is still unwritten, so it stays a Sketch.
- *Remark 3.* "Hubs make (C1) twice as hard for Gershgorin": stalled glued row $1$ times $\sqrt{\nu\nu'}\le2$. Correct as a statement about the Gershgorin bound.
- *Framing.* Thm 5.4 inherits 31's framing caveat on 25 §5. With constant base drift $\beta$, every piece $a_{p,i,S}$ has $(-1)^\beta$-rank $\le\mathrm{rk}(\mu)+\mathrm{rk}(\ell_S\ell^\ast)\le6+2=8$. So the whole family is tame of order $\ge m-8$ in one global frame, and 10 Thm 1.4 alone gives capture $\le M\,D(m)\,2^{-(m-8)}$ with no Gershgorin at all. Thm 5.4 is genuinely needed only for drifting $\beta$. It is a (C2) instance in route 25's **literal** sense (rows, ranks, no private points). It is not evidence about drifting-frame hubs beyond what 25 Thm 5.2 already gave.

## (5) §5.2: the containment and item (iii)

### The list 1–6 and "the (C2) residual is contained in (C1$^+$)". Verdict: Gap
Items 1–5 are correct pointers to proved tools, with one caveat: item 5's "concentrated hubs regroup into glued clusters of core $m-\log_2s$" holds only for affine $\{\eta_t\}$ (see Remark 4.5 above). Item 6 and the containment rest on Cor 4.7's bullets, which assume hull excess $z-m=O(\log M)$. But item 4 says a genuine adversary must have large extension spans, and large extension spans are exactly what allows $z-m\gg\log M$. So an adversary satisfying 1–5 need not satisfy 6. It can have star pairs with large hull excess, where the Cor 4.3 entry is $\ge1$ whatever the frames. The residual is (C1$^+$) $\cup$ (C2$'$) $\cup$ (W) $\cup$ unbalanced hubs. Conj 5.5 should be stated for this larger residual, or (C2$'$) must be closed separately.

### (iii) Positive-sign stalled lattices. Verdict: Correct after a fix to the perturbation size (and it is a statement about a matrix model)
- $(K^{\otimes D})_{(i),(i')}=2^{-\sum_a\lvert d_a\rvert}$ with diagonal $1$. So $\tfrac12I+\tfrac12K^{\otimes D}$ has diagonal $1$ and off-diagonal entries $2^{-\sum\lvert d_a\rvert-1}$. Correct.
- $K$ is a finite section of the Toeplitz matrix with symbol $\frac{1-\rho^2}{1-2\rho\cos\theta+\rho^2}$, $\rho=\tfrac12$, whose range is $[\tfrac{1-\rho}{1+\rho},\tfrac{1+\rho}{1-\rho}]=[\tfrac13,3]$. Finite sections have spectrum inside it, and the spectrum of a Kronecker product is the set of products. So $\lambda_{\min}\ge\tfrac12+\tfrac123^{-D}$: $\tfrac59$ at $D=2$, $\tfrac23$ at $D=1$. Correct.
- Gershgorin row: $\tfrac12(3^D-1)$, which is $1$ at $D=1$ and $4$ at $D=2$ (the infinite-lattice value). Correct.
- **Fix: the perturbation.** The true modulus is $2^{-\sum_a\min(\lvert d_a\rvert,m)-1}$. For $\lvert d_a\rvert\ge m$ the windows are disjoint in part $a$, but (as in Thm 5.4 above) the linear flats still meet, so the entry is **not** $0$.
  - The difference from the model is $\le2^{-m}\cdot2^{-\sum_{b\ne a}\min(\lvert d_b\rvert,m)}$ per entry. There are up to $L$ entries per row in direction $a$, where $L$ is the side length of the lattice.
  - So the perturbation norm is $O(D\,L\,3^{D-1}2^{-m})$, not $O(m2^{-m})$.
  - With $L\le n$ and $m=\sqrt n$ this is still $o(1)$, so the conclusion stands. Correct the stated size and the parenthesis "entry $0$".
- *Model status.* "Stalled drift of rank $2$" for **all** pairs of a $D$-dimensional product-window lattice is assumed, not constructed. So are nonvanishing Gauss sums, which the modulus formula needs (31's caveat on 25 Lemma 4.2). The proposition is a correct statement about the matrix model $\tfrac12I+\tfrac12K^{\otimes D}$. Realisability of the rank-2 pattern (for example $\omega_{i,j}$ built from a fixed rank-2 form per coordinate direction) is a separate question and is unchecked. Label it "Proved for the model; realisability Sketch".
- The conclusion "the residual is a sign question" is fine **for stalled lattices**. By the Gap above, it is not the whole (C2) residual.

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Lemma 2.1 (rank transport) | **Correct.** Forms are $\F_2$-symmetric with linear diagonal; radical $=\ker\beta$ including the diagonal; additivity, restriction and the $+2e'$ bordering are all checked. |
| Prop 3.2 (tame star) | **Correct.** It is 10 Thm 1.4 in the frame $Q_0$ after Lemma 2.1. It holds for any piece, crowded or not. The dimension threshold with $m_l$ in place of $r_l$ is fine by monotonicity of $r-k\log_2(r+1)$. |
| Prop 3.1 | **Correct.** Reword "low-rank hubs": compatibility already means $\rho<g_M$; the content is a large relative radical. |
| Lemma 2.2 (excision) | **Correct.** |
| Lemma 2.3 | **Correct.** The example needs $P_f$ to be a product set (true in use). |
| Lemma 2.4 (Warning hull) | **Correct.** Cosmetic: "$\le1$", not "$<1$". Prop 3.3(b)'s $2^c(c+3)$ reading ignores incompatible pieces and $\tau_0$; it is only a reading. |
| Lemma 2.5 (tensor thickening) | **Correct.** Bonus: slicing along $z$ has the same weights, so the $2^t$ in Remark 2 after Thm 5.4 is unnecessary. |
| Prop 4.1 (collision numbers) | **Correct.** |
| Thm 4.2, Cor 4.3 | **Correct.** Cor 4.3's star form carries $2^{z-m}$ with no upper control on $z$. |
| Prop 4.4 | **Correct** (norms $s2^{-r}$ and $\sqrt s2^{-r}$ re-derived). |
| Remark 4.5 | **Identity Correct.** "Same span" for $\phi_S\mathbf 1_V$ is **false** (containment, codimension $1$ generically). "Never more" is right as made precise here: the shrink is $t'\ge\log_2s$ in the concentrated case, with equality only for affine $\{\eta_t\}$. "Consequence for (W)" is Sketch. |
| Thm 4.6 | **Correct**, with 31's block-multiplicity condition ($\sum s_i\le M$, or threshold $1/(8\sum s_i)$). Use seed threshold $\tfrac12$ (31). |
| Cor 4.7 | **Inequalities Correct. Gap** in the bullets "nearly equal hulls, frames differ by rank $O(\log M)$": the window is $2(z-m)+O(\log M)$, and $z-m$ is unbounded (up to the extension spans). |
| §0 item 3 / §5.2 containment "(C2) $\subseteq$ (C1$^+$) + (W)" | **Gap.** Missing residual (C2$'$): star pairs with hull excess $\gg\log M$, where Cor 4.3 gives entries $\ge1$ even for maximally different frames. This is the extension-span obstruction of Prop 3.3(c), which the anatomy does not remove. |
| Cor 4.8 + example | **Correct.** The $\lvert L\rvert=1$ case of 25 Lemma 4.2 is re-derived. |
| Prop 5.1 | **Correct** ($M\le21.4n^{2+2\epsilon}$, row $\ge n^{2\epsilon}/8$, $2^{t-1}-1$ planes, bad-event probability $2^{1-m}$). 25 Prop 5.1 is now refereed (31). |
| Lemma 5.2 | **Correct.** |
| Lemma 5.3 | **Correct.** $R_Z$ is independent of the $\ell_S$; event count $O(n^{2.5+4\epsilon})$; probability $2^{12-m/4}$ each. |
| Thm 5.4 | **Correct after adding** the same-ordering $d\ge m$ tail ($\nu=s$ on $Z=\{0\}$, entries $s2^{-m}$, total $\le22n^{1+2\epsilon}2^{-\sqrt n}$). Row $0.6758+o(1)<0.7$ and constant $146.7\le150$ re-derived. Framing: with constant $\beta$ the family is tame of order $m-8$ in $(-1)^\beta$, and 10 Thm 1.4 alone closes it. |
| §5.2(iii) | **Correct after fix:** perturbation $O(DL3^{D-1}2^{-m})$, not $O(m2^{-m})$; entries at distance $\ge m$ are $\sim2^{-m}$, not $0$. It is proved for the matrix model; realisability of all-pairs rank-2 stalling is unchecked. |

**No counterexample to any proved lemma or theorem.** The one substantive problem is the headline reduction. (C2) is **not** shown to reduce to (C1$^+$) plus (W). Star pairs with large hull excess (C2$'$) remain, and they are exactly the "extensions in their own directions" configurations that 29's own Prop 3.3(c) identifies.

**Best exponent.** Unchanged: $a=1+o(1)$ on the classes of Thm 5.4, Cor 4.8 and Thm 4.6 with empty seed. Unconditionally nothing new, and nothing transfers to $T$.

**For the coordinator / REPORT.**
- Record Lemma 2.1, Prop 3.2, Prop 4.1, Lemma 2.4, Lemma 2.5 and Thm 5.4 as Verified (Thm 5.4 with the tail term).
- Replace "(C2) reduces to (C1$^+$) plus (W)" by "(C2) reduces to (C1$^+$), (W), unbalanced hubs, **and (C2$'$): star pairs whose hull intersection exceeds the member dimension by $\gg\log M$**".
- Add to 29's next steps: bound star–star cosines when $z-m$ is large. Candidates:
  - use Cor 4.3's unsimplified Kraft form, where members meeting $Z$ in low dimension pay $2^{-\mathrm{codim}}$ individually;
  - or a version of Prop 2.1 whose kernel flat $Z$ is replaced by a **union** of flats $Z_\alpha\supseteq A_l\cap A_{l'}$, summing the per-cell kernels. The Schur test should tolerate a sum of $\le pp'$ kernels at a cost of $pp'$ or better.

  This, not (C1$^+$) alone, is the next hub question.
