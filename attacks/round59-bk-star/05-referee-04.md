# Round 59, referee 05: line 04 (calibration and adversary)

Status: DONE. Referee of `04-calibration-adversary.md` and cards S38720-S38726.
- **Correct:** S38721, S38722, S38724, S38726; the generic-$\Psi$ claim of §1.5(c) (PROVED; an instance of [[S0335]]).
- **Correct with fixes** (Description only): S38723, S38725.
- **Gap:** S38720. The kill count is unproved for $N>\frac{mg}2$, where the case $k_N=0$ is not covered by Theorem CC. It is superseded by **S38760** (hypothesis $N\le\frac{mg}2$, case $k_N=0$ proved directly). All uses are unaffected.
- **Headline:** S38721's logic is right. BK$^*$ = TG$'$ $\wedge$ BK$^*_{\rm high}$; the stall part is TG$'$ by a tautology; $j=1$ is a high step; TG$'$ holds there by S37385. This is a genuine *overshoot* finding, not a refutation.
- **Main correction:** SML is not the smallest finishing statement. A pure rank law on partial blocks, PBIL, and its move form on some optimal decomposition, SML$_\exists$, are weaker and imply TG$'$ by restart telescoping (PROVED here, §1.6).
- Ids used: S38760. Free: S38761-S38789. No Bash.

## 0 Inputs read

- Round 59: `00-brief.md` and `04-calibration-adversary.md` in full; all seven cards S38720-S38726 in `cards-04/` in full.
- Round 58: `cards-08/S38501`, `cards-08/S38502` in full; `08-referee-03.md` §0-§1.2 (exact product kill probability $p=\frac13(1-2^{-m})$, $\Pr[\langle\sigma|W_m\rangle=0]<\frac{33}m\le\frac{40}m$, generalized RB and its moreover clause); `04-tower-adversary.md` §0-§2 (code trees, nodes and leaves as in S38222, the $\mathbb Z_q$-gon identities and the sum-free gon S38373).
- Round 57: `02-increment-law.md` §1.1, §1.4, §2 (Lemma D0, Theorem D = S37700 and its asymptotics, move lemma, SM = S37703, reduction S37704, ceiling); `cards-16/S38190` (TG$'$).
- Ledger: `INDEX.md` rows S0001-S0044, S0331-S0384, S37023-S37570; cards S37382 (Theorem AC: setting), S37383, S37384 (Theorem CC), S0335 (spanning number = generic rank), S0336, S0337.
- Not read: round 58 line 01 file and S38251/S38414 (used only as quoted by the line, in remarks I do not grade); S0319, S0321, S0325 (the $(3,3)$ identities were re-derived by hand below; the $(4,4)$ claim is taken from S0336's Description, which is computational).
- Everything below was re-derived by hand. No code, no numerics, no 2-adic arguments. Notation as in the line: $C$ the new block, $R$ the rest, $\Phi=W_m\otimes\Psi$ with $W_m=\sum_i|e_i\rangle$ unnormalized, $g=\chi(\Psi)$, $K=\chi(\Phi)$, $f(c)=\chi(\Psi\otimes W_c)$, $\sigma_u$ the number of unit vectors in $\pi_C(A_u)$, $\pi_u=\dim\pi_C(V_u)$.

## 1 Checks

### 1.0 Brief remark 1 and notation

The line's check of remark 1 (§0) is **correct**. A set of $K=\chi(\Phi)$ stabilizer states spanning $\Phi$ is linearly independent (otherwise a proper subset spans $\Phi$). $F\Phi\in\mathrm{span}\{Ft\}$ and a basis of that span can be chosen among the nonzero $Ft$, which are stabilizer states, so $\chi(F\Phi)\le\dim\mathrm{span}\{Ft\}\le\#\text{rays}$. If $\chi(F\Phi)=K$ then $\dim FV\ge K=\dim V$, so $F$ is injective on $V$. All as stated.

### 1.1 S38721 (BK* splits; the headline)

**Re-derivation.**
- (i) $\chi(F\Phi)\ge g$ forces $F\Phi\ne0$ and $\dim\mathrm{span}\{Ft\}\ge g$. Since $1+\delta=\frac1{1-\delta'}$, $|T|<(1+\delta)g$ is $(1-\delta')|T|<g$. **Correct.**
- (ii) For fixed $(\delta',\epsilon,m_0)$, TG$'(\delta,\epsilon,m_0)$ says exactly that no window step has $K<(1+\delta)g$, i.e. there is no stall step. At a stall step an optimal $T$ has $|T|=K<(1+\delta)g$, so by (i) the conclusion of S38501 (either form) is false there. Hence BK$^*_{\rm stall}$ holds iff there are no stall steps iff TG$'$. **Correct, and a tautology, as the card says.**
- (iii) BK$^*\Rightarrow$TG$'$ is S38502 (same constants). For the dimension form the same proof runs with brief remark 1. Restriction gives BK$^*_{\rm high}$. Conversely, under TG$'$ every window step is high, so BK$^*_{\rm high}$ is all of BK$^*$. **Correct.** The equivalences hold for fixed constants. TG$'$ is not monotone in $\delta$ (the $j$-range grows as $\delta$ shrinks), so "$\exists$ constants" must be matched on both sides, which the card does by fixing them first.
- (iv) $\chi(W_m)=\lceil m/2\rceil$ ([[S0030]]) and $\gamma(m,m)\ge m^{6/5}2^{-O(\sqrt{\log m})}$ ([[S37385]], ledger row checked: refereed twice, statement is exactly this). So $\gamma(m,m)\ge(1+\delta)\lceil m/2\rceil$ for $m\ge m_1(\delta)$. Also $\gamma(m,m)\le\lceil m/2\rceil^2<m^{2+\epsilon}$ (products), and $1\le\frac{3\log_2m}{\log_2(1+\delta)}$ once $m^3\ge1+\delta$. So $(m,1)$ is a high window step. **Correct.** In particular the claim "TG$'$ already holds at $j=1$" is right for $m\ge m_1(\delta)$; it is a consequence of S37385, not of anything new.
- (v) At a high step S38502's conclusion $K\ge(1+\delta)g$ holds without $F$. **Correct.**

**Genuine finding or triviality?** The logic is right. Its content splits as follows.
- (i) and (ii) are a one-line dimension count plus definitions. Their only lesson is methodological: at a stall a "collapse" is not something one finds, it *is* the contradiction. So any collapse proof of BK$^*$ either works uniformly at all steps, including high ones, or is a proof of TG$'$ by contradiction in which the collapse is the last step.
- The informative part is (iii)+(iv)+(v): BK$^*$ overshoots TG$'$ by exactly BK$^*_{\rm high}$. That part is unused by S38502, and it already contains an open statement at $j=1$ (S38723), where TG$'$ is a theorem. Round 58 had flagged "BK$^*$ not known to follow from TG$'$" (S38501 Description) and "BK can fail for kill-free optimal decompositions even if TG$'$ holds" (brief, risks). S38721 makes that risk exact and locates its smallest instance.
- It is **not** evidence that BK$^*$ is false. Every known decomposition at $j=1$ passes BK (S38724), and so do the exact cells. "BK$^*$ is not the right target as stated" is therefore a fair judgment of *overshoot*, not a refutation. I agree with it on these grounds: BK$^*$ asks for structure at high steps, where none of the stall consequences (near-full service, near-optimal slices, high entanglement, incoherent twists) are available, and where every known collapse mechanism weakens (§1.2 below).

**What should replace BK$^*$.** The line's answer, "TG$'$ in stall form", is TG$'$ itself (by (ii)); it is not a new target. The actionable replacement is a *per-stage* law at partial blocks, applied to a fresh decomposition at each stage as in S37704. In §1.6 I show that the line's SML is stronger than necessary: the rank law PBIL (no decomposition in it at all) and its move form on *some optimal* decomposition both imply TG$'$ by the same telescoping. So my recommendation is:
1. Round target: TG$'$ (S38190), proved by contradiction from a stall. Keep S38501/S38502 as a valid sufficient condition, but do not brief it as the target.
2. Intermediate: PBIL (§1.6), or its move form SML$_\exists$. Use SML (S38725) only where a one-decomposition witness is wanted.

**Verdict S38721: Correct.** Fixes are in the Description and front matter only (§3).

### 1.2 S38720 (composite descent)

**Admissibility and image.**
- Each $M_i=\langle00|_{a_ib_i}\frac12(I-Q_i)$ is a Pauli projection followed by a computational-basis contraction. Both send stabilizer states to stabilizer states or $0$, up to scalars. So does $\langle e_1|$ on the remaining block qubits.
- Image. Write $Q_i\phi(x)=\omega(x)\phi(x+v)$ with $|\omega|=1$ and $v_{a_i}=v_{b_i}=1$. If $x_{a_i}=x_{b_i}=0$, then $(x+v)$ has two ones in the block, and $\phi_{c}=\Psi\otimes W_c$ vanishes there. Hence $M_i\phi_c=\frac12\langle00|_{a_ib_i}\phi_c=\frac12\phi_{c-2}$, whatever $Q_i$ does on $R$ (Lemma D0(iv)).
- Iterating, $M\Phi=2^{-s}\Psi\otimes W_{m-2s}$, and $\langle e_1|W_{m-2s}=1$, so $F\Phi=2^{-s}\Psi$. **Exactly $\Psi$ up to scalar: correct.**

**Induction.**
- $B_{i+1}$ is a minimal subfamily of the nonzero $M_ib$ whose span contains $\phi_{c_i-2}$. It is linearly independent, and every coefficient is nonzero: a zero coefficient, or a dependency, would let one element be dropped.
- So $B_{i+1}$ is zero-sum free with pairwise non-proportional stabilizer terms, $\phi_{c_{i+1}}$ vanishes where the remaining block has weight $\ge2$, and the setting of Theorem AC/CC ([[S37382]], [[S37384]]) holds with $K=|B_{i+1}|$.
- Threshold. CC's $H_k$ uses $\Lambda(|B_i|)\le\Lambda(N)$ ($\Lambda$ increasing, as S37700 states), so the condition with $N$ implies CC's condition.
- Block reach. Lemma D0(iii) is proved for any spanning family: $\langle e_j|_C$ maps the family onto a spanning family of $\Psi$. With $c_i=m-2i\ge m-2s+2>\frac m2$, some $u\in B_i$ has $\sigma_u\ge c_ig/|B_i|>\frac{mg}{2N}$. Hence $\pi_u\ge\sigma_u-1>\pi_N$.
- Labels. A label killed at stage $i$ satisfies $M_{i-1}\cdots M_0t\ne0=M_i\cdots M_0t$. These conditions are disjoint across stages, so the total number of kills is $\sum_i(\text{kills at stage }i)$. **Correct.**

**Gap (edge of the range).** For $k_N\ge1$, Theorem CC applies and gives $k_N+1$ kills per stage. Note that $k_N\ge1$ forces $\pi_N\ge4H_1+2\ge6$, hence $N\le\frac{mg}{14}$.

For $k_N=0$ the proof still says "Theorem CC gives $Q_i$ ... fixing $u$", but CC is stated for $k\ge1$ only. A Pauli fixing $u$ whose $X$-part has two ones in the block exists iff $\pi_C(V_u)$ contains a vector of weight $\ge2$. That holds when $\sigma_u\ge2$: then $e_a,e_b\in\pi_C(A_u)$, so $e_a+e_b\in\pi_C(V_u)$, and the $X$-parts of $\mathrm{Stab}(u)$ are exactly $V_u$. It also holds when $\pi_u\ge2$.

Block reach gives $\sigma_u>\frac{mg}{2N}$, which is $\ge1$, hence $\sigma_u\ge2$, only when $N\le\frac{mg}2$. For $N>\frac{mg}2$ the Statement claims $\ge s$ kills, and nothing in the proof supports this.

Example of the danger: $T=\{|e_j\rangle\otimes s_l\}$ with $N=mg$. Every $\pi_u=0$, so no Pauli with two block $X$-ones fixes any term. The R5 moves happen to kill $2g$ terms here *by contraction*, but that is a different mechanism. I found neither a proof nor a counterexample for general $B_i$ with all $\sigma_u\le1$.

Every use in the line (Corollary 2, the asymptotics, the calibrations, (P3)) has $N\le\frac{mg}4$, so nothing downstream is affected. **Fix:** add the hypothesis $N\le\frac{mg}2$, and in the proof replace "Theorem CC" by the $\sigma_u\ge2$ argument when $k_N=0$. Because the Statement is immutable, this needs a superseding card: **S38760** (`cards-05/`).

**Asymptotics (re-derived).**
- Case $k_N=0$: $\pi_N<4H_1+2\le D_N$, so $k_N+1\ge\pi_N/D_N$.
- Case $k_N\ge1$: maximality gives $(k_N+1)[2H_{k_N+1}(2+\ln(k_N+1))]+(k_N+1)+1>\pi_N$, and $(k+1)+1\le2(k+1)$, so $(k_N+1)[2H(2+\ln)+2]>\pi_N$.
- Bracket. The definition of $k_N$ gives $k_N+1\le\pi_N$, and $N\ge\chi(\Phi)\ge g$ gives $\pi_N\le\frac m2-1$. So $k_N+1\le2m$, and the bracket is $\le D_N$.
- With $s\ge\frac m8$ ($m\ge8$) and $\pi_N\ge\frac{mg}{4N}$ iff $N\le\frac{mg}4$: kills $\ge\frac m8\cdot\frac{mg}{4ND_N}=\frac{m^2g}{32ND_N}$. **Correct.**
- $D_N=N^{1/2}2^{O(\sqrt{\log(mN)})}$, since the $\log m$ factors are $2^{O(\log\log m)}$. **Correct.**

**Cap $m^2/8$.** Per stage the certificate is $k_N+1\le\pi_N\le\frac m2$, and there are $s\le\frac m4$ stages. So the *certified* count is $\le\frac{m^2}8$. **Correct.** The actual kills of $M$ may be more, and the line says "by its certificate".

**Corollary 2.**
- If $K^2D_K\le\frac{m^2g}{32\delta'}$ and $K\le\frac{mg}4$, then kills $\ge\delta'K$, $F\Phi\propto\Psi$, and the rays among nonzero images number $\le(1-\delta')K$. **Correct**, for every optimal $T$.
- The parenthetical sufficient condition $K\le(m^2g/\delta')^{2/5}2^{-C\sqrt{\log}}$ is correct for $C>\frac25C_1$, where $D_K\le K^{1/2}2^{C_1\sqrt{\log}}$. But it may be **empty**: S37700's own lower bound reads $K^2D_K\ge\frac{m^2g}{32}$ (for $K\le\frac{mg}4$), so "descent-tight" means precisely $K^2D_K\in[\frac{m^2g}{32},\frac{m^2g}{32\delta'}]$. Phrases like "within $2^{O(\sqrt{\log})}$ of the lower bound" (line §1.2, card Description, S38723(c)) should be replaced by this inequality.
- In the open part of the window ($g\ge m^{4/3+o(1)}$), Corollary 2 is essentially void. Since $K\ge g$ and $D_K\ge4\Lambda(K)\ge4\Lambda(g)$, descent-tightness needs $g\,\Lambda(g)\le\frac{m^2}{128\delta'}$. If the UC threshold satisfies $\Lambda(g)\ge g^{1/2-o(1)}$ (its stated form is $g^{1/2}2^{O(\sqrt{\log g})}$, an upper bound; I did not check the lower side), this fails for $g\ge m^{4/3+o(1)}$. The line restricts Corollary 2 to "below $m^{4/3}$", which is consistent with this. I record it because it means S38720 gives no BK$^*$ witness at any window step with $g\ge m^{4/3+o(1)}$.

**§1.2(a) stall form.** With $N<(1+\delta)g\le\frac{mg}4$: kills $\ge\frac{m^2}{32(1+\delta)D_N}$. This is $\ge\delta'N$ once $m^2\ge32\delta'(1+\delta)^2gD_N$. With $D_N\le((1+\delta)g)^{1/2}2^{O(\sqrt{\log})}$ this gives the line's condition up to a factor $(1+\delta)^{1/2}$, which is absorbed in $C$. **Correct**: this is S37700's TG$'$ below $m^{4/3}$, re-proved on one decomposition.

**Verdict S38720: Gap** in the edge range $N>\frac{mg}2$ only. The Statement is superseded by S38760. Every use is correct.

### 1.3 S38724 (products across C|R)

**(a) Constants.**
- Generalized RB (`08-referee-03.md` §1.2) holds for any spanning family: $|T|\ge\Pr[\langle\sigma|W_m\rangle\ne0]\,g+\sum_tp_t$. For products, $p_t=p:=\frac13(1-2^{-m})$ exactly. So $|T|(1-p)\ge(1-\frac{40}m)g$, and $\frac1{1-p}=\frac{3\cdot2^m}{2^{m+1}+1}=\frac32\cdot\frac1{1+2^{-m-1}}\ge\frac32(1-2^{-m-1})$.
- For $m>40$ both factors are positive, and $(1-x)(1-y)\ge1-x-y$ gives $\ge\frac32-\frac34 2^{-m}-\frac{60}m\ge\frac32-\frac{61}m$, since $\frac34m2^{-m}\le1$.
- For $m\le40$ the right side $\frac32-\frac{61}m$ is negative, so the claim is trivial. The line's chain multiplies by $1-\frac{40}m$, which is negative there, but the conclusion is still true.
- **Correct.**

**(b) Constants.**
- Moreover clause: $\max_{\sigma:\langle\sigma|W\rangle\ne0}(|T|-N(\sigma))\ge\mathbb E[\mathbf 1_{\ne0}(|T|-N)]\ge\sum_tp_t-|T|\Pr[=0]$. This is pure averaging: no rank and no spanning hypothesis is needed.
- With $p$ and $\frac{40}m$: $\ge|T|(\frac13-\frac{2^{-m}}3-\frac{40}m)\ge(\frac13-\frac{41}m)|T|$, since $\frac{m2^{-m}}3\le1$.
- $\sigma=|e_1\rangle$ has $\langle\sigma|W\rangle\ne0$, so the maximum is over a nonempty set. The image is $\langle\sigma|W_m\rangle\Psi$.
- **Correct.**

**Which constructions are products across $C|R$** (checked against `04-tower-adversary.md`):
- *Tensor products* of per-block decompositions: yes.
- *Code trees* (S38222/S38370) have registers fixed along the tree. Every piece is a tensor product of one factor per register ($X_b^{(0)},X_b^{(1)},\psi_b,\eta_b$), and the leaves are products of decompositions of the register factors. When $C$ is a register, every term is a product across $C|R$. The card restricts to block registers, correctly. Trees whose registers are unions of several blocks containing $C$ are *not* covered, and the card does not claim them.
- *$\mathbb Z_q$-gons* (S38373): the $G$-gon identity writes $W_m^{\otimes3}=-\sum_{\chi\ne1}(\eta^{(\chi)})^{\otimes3}$ and $W_m^{\otimes2}=-\sum_{\chi\ne1}\eta^{(\chi^2)}\otimes\eta^{(\chi)}$. Each $\eta^{(\chi)}$ lives on one block. Decomposing each factor separately, with *any* leaves, gives terms that are tensor products over blocks. Yes, products across $C|R$.
- *Per-cell triangles.* I re-derived $W_3\otimes W_3=\frac12(U\otimes U+V\otimes V)-\eta\otimes\eta=\frac12(U\otimes V+V\otimes U)+\eta\otimes\eta$ with $U=\mathbf 1_{O_3}$, $V=(-1)^{x_1x_2}\mathbf 1_{O_3}$, $\eta=\frac12(U-V)=|111\rangle$, by expanding $\frac14(U+V)^{\otimes2}$. Summed over cells: $W_{3k}\otimes W_{3l}=\sum_{c,d}\frac12(U_c\otimes U_d+V_c\otimes V_d)-E(W_k)\otimes E(W_l)$, with $E(W_k)=\sum_c|111\rangle_c$. This gives $\gamma(3k,3l)\le2kl+\gamma(k,l)$, every explicit term a product, and the junk is a product of one-block Clifford images (decompose it recursively by products). Yes.

**Gons are no adversary (re-derived).**
- A stabilizer-junk sum-free gon gives $r_3\le q-1$ via $q-1$ product terms. (a) with $\Psi=W_m^{\otimes2}$ gives $q-1\ge(\frac32-\frac{61}m)r_2$.
- A TG$'$ violation at $j=2$ needs $r_3<(1+\delta)r_2$ with the *true* $r_2$. The gon decomposition of $W_m^{\otimes3}$ has $\ge(\frac32-\frac{61}m)r_2$ terms, so it witnesses no stall for $\delta<\frac12-\frac{61}m$. Only a non-product decomposition at height 3 could.
- **Correct.** This closes the round-58 "surviving family" as an adversary for TG$'$ (not as an upper-bound question). The point is simple once seen, but it is a real correction of the round-58 record: S38373 was listed as "the only mechanism whose upper bounds do not grow from height 2 to 3", and (a) shows that its height-2 bound is then $\ge\frac32r_2$.

**Verdict S38724: Correct.** Hygiene: none needed. (`uses` has S38331, S38332 and S38500, which are exactly what is used.)

### 1.4 S38722 (untwisting)

**Code projector.**
- $G$ is an abelian group of Hermitian Paulis with $-I\notin G$. Products of commuting Hermitian Paulis are Hermitian Paulis, and $-I\notin G$ makes the joint $+1$ eigenspace nonzero.
- $\Pi_G=|G|^{-1}\sum_hh=\prod_i\frac12(I+h_i)$ over independent generators. It is a product of commuting Pauli projections, hence admissible, and $\Pi_Gh=\Pi_G$ by reindexing the group sum.
- For $G$-twisted $t$, $(I\otimes\Pi_G)t=\sum_x|x\rangle\otimes\Pi_G\langle x|_Ct=\sum_x\lambda_t(x)|x\rangle\otimes\Pi_Gh_xs_t=(\sum_x\lambda_t(x)|x\rangle)\otimes\Pi_Gs_t$. This is a product, or $0$. Being a stabilizer state, each of its factors is one.
- $(I\otimes\Pi_G)\Phi=W_m\otimes\Pi_G\Psi$. **Correct.**

**Count.**
- Let $T'$ be the nonzero images and $z=|T|-|T'|$. Members of $T'$ that come from twisted terms are products, so at least $|T'|-\eta|T|$ products.
- The moreover clause on $T'$ (pure averaging, see §1.3(b)) gives $\sigma$ with $\ge(|T'|-\eta|T|)p-\frac{40}m|T'|$ kills in $T'$.
- The $z$ terms already killed by $\Pi_G$ stay killed by $F=\langle\sigma|_C\otimes\Pi_G$ for every $\sigma$. Total $\ge zp+(|T'|-\eta|T|)p-\frac{40}m|T|=(1-\eta)p|T|-\frac{40}m|T|\ge(\frac13-\frac\eta3-\frac{41}m)|T|$.
- $F\Phi=\langle\sigma|W_m\rangle\Pi_G\Psi$, of rank $\ge\chi(\Psi)$ by hypothesis.
- For $\eta=0$: $\Pi_G\Psi\ne0$ (its rank is $\ge1$), and S38724(a) on $T'$ gives $|T|\ge|T'|\ge(\frac32-\frac{61}m)\chi(\Pi_G\Psi)\ge(\frac32-\frac{61}m)\chi(\Psi)$.
- **Correct.**

**$T\otimes T$ test.** $T=|0\rangle+e^{i\pi/4}|1\rangle$ and $T^{\otimes2}=(|00\rangle+i|11\rangle)+e^{i\pi/4}(|01\rangle+|10\rangle)$. With $C$ the first qubit:
- the first term has slices $|0\rangle$ and $i|1\rangle=iX|0\rangle$;
- the second has slices $|1\rangle$ and $|0\rangle=X|1\rangle$.
So both are $\langle X\rangle$-twisted. Then $\Pi_XT=\frac12(1+e^{i\pi/4})(|0\rangle+|1\rangle)$, of rank $1<2=\chi(T)$, so the hypothesis fails.

Running the map anyway: $(I\otimes\Pi_X)$ sends the two terms to $\frac12(|0\rangle+i|1\rangle)\otimes(|0\rangle+|1\rangle)$ and $\frac12(|0\rangle+|1\rangle)\otimes(|0\rangle+|1\rangle)$. A bra on $C$ kills one of them, and the image has rank $1$: a collapse onto a rank-deficient image, as it must be.

For one qubit no $G\ne\{I\}$ works at all, since $\Pi_GT$ is then an eigenvector of a single Pauli, which is a stabilizer state. **Test passes.**

**Readings.**
- (1) Pauli symmetries of $W_m^{\otimes j}$ for $m\ge3$. An $X$-part must preserve the product of weight-one sets, so it is $0$. A $Z$-part must make $(-1)^{b\cdot x}$ constant on that set, so $b$ is constant on each block, and the sign then follows. The group is generated by the $-Z^{\otimes B}$, as stated. Controlled twists $\sum_x|x\rangle\langle x|\otimes h_{L(x)}$ with $L$ linear are Clifford, and they fix $\Phi$ when $G$ fixes $\Psi$. **Correct.**
- (2) Slices of a stabilizer state over $C$ share one Lagrangian up to signs (S38330, checked in round 58), so twists are Pauli. **Correct.**
- (4)/(P2): the arithmetic $1-\eta<3\delta'+\frac{123}m$ follows from kills $<\delta'|T|$. **Correct.**

**Verdict S38722: Correct.** Hygiene: (a) uses S38724 for the $\eta=0$ clause, so S38724 belongs in `uses`, not only `related`. (b) The result is elementary once RB is available; its value is that it closes the "Pauli-symmetric twisting" escape for tower decompositions.

### 1.5 Section 1.5 of the line (adversary; generic Psi)

**(a)** This is Lemma 3(i). **Correct.**

**(b) Profile (P1)-(P4).**
- (P1): from the moreover clause, kills $\ge\#\{r_t\le r\}\cdot\frac{2^{-r}}{12}-\frac{40}m|T|$. No collapse means kills $<\delta'|T|$. Products: $\#\text{prod}<\frac{3(\delta'+40/m)}{1-2^{-m}}|T|\le3(\delta'+\frac{41}m)|T|$, using $(m+41)2^{-m}\le1$ for $m\ge6$; for smaller $m$ the bound is trivial. "For every block" is valid for towers, where each block is a $W_m$. **Correct.**
- (P2) is the arithmetic of §1.4. (P3) is the contrapositive of Corollary 2. (P4) is the certificate cap. **Correct.**

**(c) Generic $\Psi$ (asked: PROVED?). Yes, PROVED.**
- $K=\mathbb Q(\zeta_8)$ contains $2^{-1/2}=(\zeta_8+\zeta_8^{-1})^{-1}$, so normalized stabilizer states have $K$-rational amplitudes. With $W_m$ unnormalized, $W_m\otimes|y\rangle$ is $K$-rational too.
- $\mathrm{span}_{\mathbb C}T=(\mathrm{span}_KT)\otimes_K\mathbb C$, so its annihilator is spanned by $K$-rational forms $a$. For such $a$, $0=\sum_y\Psi(y)\,a(W_m\otimes|y\rangle)$ with every $a(W_m\otimes|y\rangle)\in K$. $K$-linear independence of the $\Psi(y)$ forces all of them to vanish, so $W_m\otimes\mathbb C^{2^n}\subseteq\mathrm{span}\,T$.
- Generic $\Psi$ exist (Lindemann–Weierstrass, or any algebraically independent transcendentals).
- $m=0$ gives $\chi(\Psi)=2^n$.
- This is the $K$-forms argument of [[S0335]] ($S(U)=\max_{\psi\in U}\chi(\psi)$, attained generically) for $U=W_m\otimes\mathbb C^{2^n}$, with an explicit genericity condition. The line should cite S0335.

What a generic stall would mean is stated correctly: it tests uniformity in $\Psi$ (S38190 check (5)) and refutes neither TG$'$ nor BK$^*$. OPEN, correctly labelled.

**(d)** The rank-one-matrix reformulation is right: a maximally entangled stabilizer state across $m|m$ is $(I\otimes U)|\Phi^+\rangle$ with $U$ Clifford, up to a scalar. It is OPEN with no claim.

**Compression remark (§1.2(b), S38723(d)).**
- Admissibility. The map $|x,y\rangle\mapsto|Lx+Ly\rangle$ is a CNOT circuit realizing an invertible $G$ with $G(x,y)=((x,y)\mapsto Lx+Ly,\ \ast)$, followed by $\sum_z\langle z|$ on the other $2m-k$ qubits. So it is admissible, and its image is $\sum_{i,j}|a_i+a_j\rangle$. **Correct.**
- Two corrections.
  - The required rank is $\lceil m/2\rceil$ on $k$ qubits with $2^k\le(1-\delta')\gamma(m,m)$, i.e. of order $2^{k/2}$ if $\gamma\approx m^2$ and $2^{5k/6}$ if $\gamma\approx m^{6/5}$. The line's "$2^{0.4k}$" is an arithmetic slip.
  - BK$^*_{\dim}$ only asks for *existence* of $F$, so $A$ need not be explicit. A random $A$ is allowed. I checked what counting gives for the simpler map $\langle\sigma|_C\otimes(|y\rangle\mapsto|Ly\rangle)$ with image $v_A=\sum_i|a_i\rangle$:
    - the $v_A$ number $\ge(2^k/m)^m$;
    - an $r$-dimensional span of stabilizer states contains $\le(m+1)^r$ integer vectors with entries in $[0,m]$;
    - there are $\le2^{r(k^2/2+O(k))}$ such spans.
    So some $A$ has $\chi(v_A)\ge r$ once $r(k^2/2+O(k)+\log_2(m+1))<m(k-\log_2m)$. That gives $r\approx\frac m{2\log_2m}$ at $\gamma\approx m^2$, short of $\frac m2$ by a logarithm. (SKETCH: I did not optimize the constants. Nothing is claimed beyond "counting alone falls short".)
  - So "no method proves anything of this strength for an explicit function" should read: "counting over random $L$ falls short by a factor $\log m$, and explicit bounds are far weaker".

### 1.6 S38725 (SML) and S38726 (SML => TG')

**S38725 well posed.** The quantifiers are explicit: $c_0,\epsilon,m_0$; $m\ge m_0$; $j\ge1$ below the cap; integers $c\in[\frac m2+1,m]$; linearly independent $B$ of stabilizer states on $jm+c$ qubits with $\Psi\otimes W_c\in\mathrm{span}\,B$ and $|B|\le2g$; then $r\in[1,c-\frac m2+1]$ and a move $M$ with $M(\Psi\otimes W_c)=\kappa\Psi\otimes W_{c-r}$, $\kappa\ne0$. The phrase "on the $c-r$ uncontracted block qubits" implicitly says $M$ contracts exactly $r$ block qubits. Fine, but it could be explicit.

A useful remark the card omits: the drop is monotone. $|B|-\dim\mathrm{span}\{Mb\}=\dim(\ker M\cap\mathrm{span}\,B)$ only grows when $B$ grows. Every $B$ contains a minimal spanning subset, so SML is equivalent to SML on *minimal* spanning sets of size $\le2g$.

**S38726 re-derived.**
- Stall step: $K<(1+\delta)g\le2g$, since $\delta\le1$.
- $B_i\subseteq\mathfrak F_i$ minimal gives linear independence and $|B_i|\le\dim V_i\le K$.
- Extending $B_i$ by $E\subseteq\mathfrak F_i$ to a basis of $V_i$: $\dim M_iV_i\le\dim\mathrm{span}M_iB_i+|E|=\dim V_i-\text{drop}$. Also $V_{i+1}=M_iV_i$.
- $r_i\le c_i-\frac m2+1$ gives $c_{i+1}\ge\frac m2-1\ge1$ for $m\ge4$.
- At the first $c_s<\frac m2+1$: $\sum r_i=m-c_s>\frac m2-1$, so $\dim V_s<K-c_0g(\frac12-\frac1m)\le K-\frac{c_0g}4$.
- $F=\langle e_1|\circ M_{s-1}\cdots M_0$ is admissible and $F\Phi=\kappa\Psi$ with $\kappa\ne0$. So $g\le\dim\langle e_1|V_s\le\dim V_s$, contradiction.
- Range of $j$: SML covers all $j\ge1$ below the cap, which contains TG$'$'s range; steps above the cap satisfy TG$'$ trivially. Constants $\delta=\min\{1,\frac{c_0}4\}$, same $\epsilon$, $m_0'=\max(m_0,4)$.
- **Correct.**

**Calibration below $m^{4/3}$** (re-derived).
- Block reach gives $u$ with $\sigma_u\ge\frac{cg}{|B|}\ge\frac m4$, so $\pi_u\ge\frac m4-1$.
- CC plus the R5 move ($r=2$) kill $k+1\ge(\frac m4-1)/D_{2g}$ elements, hence drop $\ge k+1$.
- Need $\ge\frac{2c_0g}m$, which holds once $gD_{2g}\le\frac{m(m/4-1)}{2c_0}$. The line's $\frac{m^2}{16c_0}$ uses $\frac m4-1\ge\frac m8$.
- **Correct.** SML is a theorem at steps with $g\le m^{4/3}2^{-C\sqrt{\log m}}$.

**Restatement checks.**
- (1) Applied to an optimal $B$, SML gives $f(c)-f(c-r)\ge\frac{c_0rg}m$ whenever $f(c)\le2g$. **Correct.** TG$'$ does not imply this. Not TG$'$ in disguise: **confirmed**.
- (2) is imprecise. A lower bound at $c=m$ indeed says nothing, but SML is *vacuously implied* by the lower bound $f(\lceil m/2\rceil+1)>2g$ at every window step ($f$ is monotone, Lemma D0(i)). So SML lies between TG$'$ and the "half-block doubling" $\chi(W_m^{\otimes j}\otimes W_{\lceil m/2\rceil+1})>2\chi(W_m^{\otimes j})$. That is harmless, but it should be said.
- (3) "for $g\ge m^{2-o(1)}$ ... beyond any single Pauli cluster ($\le\frac m2$ per two coordinates)": the demand is $\frac{2c_0g}m$ per two coordinates. It exceeds $\frac m2$ only for $g>\frac{m^2}{4c_0}$, not for $g=m^{2-o(1)}$. Replace by "$g\ge m^2/(4c_0)$". (With the actual CC certificate, $\approx\pi/\Lambda$, single clusters fail already at $g\approx m^{4/3}$, as the calibration shows.)
- (4)-(6): **correct.**

**The "smallest finishing statement" claim is wrong: PBIL is weaker and suffices.** The line argues (§1.6 opening, Decision in §1.3, and the S38725 Description) that "a collapse law that finishes and is not TG$'$ in disguise must speak about *all* decompositions in a size range, including the non-optimal images that a composite map produces". That holds only for *one-decomposition* witnesses. TG$'$ needs no such witness. S37700 and S37704 restart with a fresh optimal decomposition at every stage, and the same telescoping works here.

**PBIL (partial-block increment law; OPEN).** There are $c_0>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, with $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$ and $f(c)=\chi(\Psi\otimes W_c)$: for every integer $c\in[\frac m2+1,m]$ with $f(c)\le2g$ there is an integer $r\in[1,c-\frac m2+1]$ with $f(c)-f(c-r)\ge c_0rg/m$.

**Lemma (PROVED, elementary).** SML $\Rightarrow$ SML$_\exists$ $\Rightarrow$ PBIL $\Rightarrow$ TG$'$ with $\delta=\min\{1,\frac{c_0}4\}$, same $\epsilon$, $m_0'=\max(m_0,4)$. Here SML$_\exists$ is SML with "every linearly independent $B$ with $|B|\le2g$" replaced by "some optimal decomposition $B$ of $\Psi\otimes W_c$, whenever $f(c)\le2g$".
*Proof.*
- SML $\Rightarrow$ SML$_\exists$: an optimal $B$ is linearly independent with $|B|=f(c)\le2g$.
- SML$_\exists\Rightarrow$ PBIL: $M$ is admissible and $M(\Psi\otimes W_c)=\kappa\Psi\otimes W_{c-r}$, so $f(c-r)\le\dim\mathrm{span}\{Mb\}\le f(c)-\frac{c_0rg}m$.
- PBIL $\Rightarrow$ TG$'$: take a window step with $K=f(m)<(1+\delta)g\le2g$. Put $b_0=m$ (block size). While $b_i\ge\frac m2+1$, note $f(b_i)\le f(m)\le2g$ (monotonicity, Lemma D0(i)). PBIL gives $r_i$ with $f(b_i-r_i)\le f(b_i)-\frac{c_0r_ig}m$; set $b_{i+1}=b_i-r_i\ge\frac m2-1\ge1$.
- At the first $b_s<\frac m2+1$: $g\le f(b_s)\le K-\frac{c_0g}m(m-b_s)<K-c_0g(\frac12-\frac1m)\le K-\frac{c_0g}4$. Here $f(c_s)\ge g$ by contracting the block with $\langle e_1|$. So $K\ge(1+\frac{c_0}4)g$, a contradiction. $\square$

So the chain is SML $\Rightarrow$ SML$_\exists$ $\Rightarrow$ PBIL $\Rightarrow$ TG$'$ $\Rightarrow$ [[S0023]].
- PBIL is a pure rank statement about partial blocks: no decomposition, no map.
- SML$_\exists$ is the TG$'$-scale analogue of [[S37703]]: gain rate $c_0g/m$ per coordinate instead of $m^{1+\epsilon}$, dimension drop instead of kills, all $j$ instead of $j=2$.
- Neither is TG$'$ in disguise, for the reason of check (1).
- A restart argument may use optimality at each stage: exchange, minimality, the stall consequences for $f(c)\le2g$. SML forbids all of these because it must hold for non-optimal sets.
- The constraint $r\le c-\frac m2+1$ can be relaxed to $r\le c-1$ in PBIL. The telescoping only needs $b_s\ge1$, where $f(b_s)\ge g$. Note $W_0=0$, so $r=c$ is not allowed.

I recommend carding PBIL, the lemma, and SML$_\exists$. I have not carded them, because my brief allows new cards only for corrected statements. SML stays as stated: it is a correct, stronger form, and the one a one-decomposition BK$^*$-type witness would need.

**Verdicts.**
- S38725: **Correct with fixes.** Well posed. Fix restatement checks (2) and (3). Drop the claim that it is the smallest finishing statement, or the claim that finishing laws must range over all decompositions.
- S38726: **Correct.**

### 1.7 S38723 (BK*_dim at j=1)

**Well posed.** The Statement is BK$^*_{\dim}$ of S38501 at $j=1$: $\Psi=W_m$, $\chi(\Psi)=\lceil m/2\rceil$, $|T|=\chi(W_m^{\otimes2})$, same map class. By S38721(iii),(iv), BK$^*_{\dim}$ with constants $(\delta',\epsilon,m_0)$ gives a positive answer with $\max(m_0,m_1(\delta))$. A negative answer means: for every $\delta'$ and $m_0$, some $m\ge m_0$ admits no $(T,F)$. That refutes BK$^*_{\dim}$, and hence BK$^*$ (rays $\ge$ dimension), for every choice of constants, while TG$'$ holds at $j=1$. **Correct.**

Not vacuous: $F=\langle e_1|_C$ is admissible with image rank $\lceil m/2\rceil$, so only the collapse size is in question.

**Is it trivially true?** I tried the cheap maps.
- Bras on $C$, contractions on $R$ ($\langle0|_i$ keeps rank $\frac m2$ for even $m$), and Pauli projections fixing $W_m$ (only $\langle-Z^{\otimes m}\rangle$, no compression) give no dimension bound.
- Compression needs a $k$-qubit image of rank $\ge\lceil m/2\rceil$ with $2^k\le(1-\delta')\gamma$, and counting falls short by $\log m$ (§1.5).
- So the question is not trivially positive. It is also not trivially negative: every known decomposition passes (S38724), and so does every decomposition at descent-tight $m$ (S38720).
- OPEN, correctly labelled.

**Evidence.**
- $(3,3)$ re-derived by hand (§1.3): $\langle e_1|_C$ kills $\eta\otimes\eta$ ($\langle100|111\rangle=0$) and maps $U\otimes U,V\otimes V$ to $U(e_1)U=U$ and $V(e_1)V=V$, with image $\frac12(U+V)=W_3$ of rank $2=\lceil3/2\rceil$. Fraction $\frac13$, for both decompositions. **Correct.**
- $(4,4)$: [[S0336]]'s Description gives largest separability constant exactly $\frac12$ at every decomposition of $\psi_{4,4}$ in the complete list (computational, data in the private folder). A drop of $cb=2$ for the Pauli projector alone persists after the face restriction ($\dim$ can only fall). The image $(\Pi\psi_{4,4})|_F=\frac12\psi_{2,4}$ ([[S0337]] History) has $\gamma(2,4)=\chi(W_4)=2$, since $W_2$ is a stabilizer state. **Correct as a computational claim.**
- Both cells are tiny. [[S0336]]'s own History notes that small-cell separability data are forced by caps and are not evidence for large $m$. The card should say they are sanity checks only.

**Description fixes.**
- (c): replace "$\chi(W_m^{\otimes2})\le m^{6/5}2^{O(\sqrt{\log m})}$, i.e. S37385 is tight" by the exact condition $\gamma^2D_\gamma\le\frac{m^2\lceil m/2\rceil}{32\delta'}$, $\gamma=\gamma(m,m)$ (§1.2).
- (d): "a rank bound of order $2^{k/2}$ for an explicit integer-valued function". $A$ need not be explicit. The required order is $2^{k/2}$ only when $\gamma\approx m^2$, and $2^{5k/6}$ when $\gamma\approx m^{6/5}$. Random $A$ by counting gives $m/O(\log m)$ (SKETCH, §1.5).
- "Against" (also the line, §1.2(b) first bullet): under [[S0338]], $N=\gamma(m,m)\ge cm^2$.
  - The asymptotic form $\frac{m^2g}{32ND_N}$ gives only $2^{\pm O(\sqrt{\log m})}$ kills, and it needs $N\le\frac{mg}4\approx\frac{m^2}8$.
  - The trivial per-stage kill gives $s(k_N+1)\ge s=\lfloor m/4\rfloor$ whenever $N\le\frac{mg}2$, i.e. $c\le\frac14$. That is more.
  - So the certified fraction is $\approx\frac1{4cm}$, not $m^{-2+o(1)}$. Nothing is certified for $c>\frac14$.
  - The conclusion (fraction $\to0$, no BK$^*$ from the descent) stands; the exponent is wrong. The same remark applies to the line's "$m^2gK^{-5/2+o(1)}$" (§1.3, §2): the certified fraction is $\max(\frac s K,\frac{m^2g}{32K^2D_K})$, still $\to0$ in the window.

**Verdict S38723: Correct with fixes** (Description only).

## 2 Verdicts

| card | kind | verdict | note |
|---|---|---|---|
| S38720 | theorem | **Gap** (edge range only) | Kill bound unproved for $N>\frac{mg}2$ (case $k_N=0$; CC needs $k\ge1$). Superseded by **S38760** with hypothesis $N\le\frac{mg}2$. Everything else, including all uses ($N\le\frac{mg}4$), re-derived and correct: map admissible, image exactly $2^{-s}\Psi$, kills $\ge\frac{m^2g}{32ND_N}$, cap $\frac{m^2}8$. |
| S38721 | theorem | **Correct** | (i), (ii) elementary/tautological; (iii)-(v) correct; (iv) correct via S37385. Overshoot finding is genuine but not a refutation of BK$^*$. Front-matter and Description fixes in §3. |
| S38722 | theorem | **Correct** | Code-projector argument and constants re-derived; $T\otimes T$ test passes. `uses` should include S38724. |
| S38723 | question | **Correct with fixes** | Well posed, open, not trivial either way. Description: condition (c) exact form, (d) exponent and non-explicitness, "Against" fraction is $\Theta(1/m)$, small cells are sanity checks only. |
| S38724 | theorem | **Correct** | Constants $\frac32-\frac{61}m$, $\frac13-\frac{41}m$ re-derived; products-across-$C|R$ claim checked for tensor products, block-register code trees, gons with arbitrary leaves, cell triangles. |
| S38725 | conjecture | **Correct with fixes** | Well posed, not TG$'$ in disguise. Restatement checks (2), (3) imprecise. "Smallest finishing statement" is wrong: PBIL and SML$_\exists$ are weaker and suffice (§1.6). |
| S38726 | theorem | **Correct** | Re-derived with constants $\delta=\min\{1,\frac{c_0}4\}$, $m\ge\max(m_0,4)$, all $j$ below the cap. |
| line §1.5(c) | claim | **Correct (PROVED)** | Generic-$\Psi$ spanning-number identity; an instance of [[S0335]], which should be cited. |

## 3 Fixes

Cards (no Statement edits; the coordinator applies Description and front-matter fixes when adopting):
1. **S38720**: superseded by S38760 (`cards-05/S38760-...`). Add `superseded_by: S38760`. Description: define descent-tight as $K^2D_K\in[\frac{m^2g}{32},\frac{m^2g}{32\delta'}]$, and note that the parenthetical sufficient condition may be empty. Note also that in the open part of the window ($g\ge m^{4/3+o(1)}$) no step is descent-tight if $\Lambda(g)\ge g^{1/2-o(1)}$.
2. **S38721**:
   - `uses`: add S37385 and S38502. Both are used in the proof; they are now only in `related` or absent.
   - Description: replace "The right target is the stall form, i.e. TG$'$" by "BK$^*$ overshoots TG$'$ by BK$^*_{\rm high}$. The round target should be TG$'$ itself, attacked by contradiction. The usable intermediate is a per-stage partial-block law (PBIL, or SML$_\exists$, or SML), proved by restart telescoping."
   - Delete "A collapse law that finishes and is not vacuous under TG$'$ must speak about all decompositions of a size range": optimal decompositions at partial blocks suffice.
3. **S38722**: `uses` add S38724.
4. **S38723** Description: replace (c) by the exact condition $\gamma^2D_\gamma\le\frac{m^2\lceil m/2\rceil}{32\delta'}$; in (d) delete "explicit" and give the exponent by regime; in "Against", the certified fraction is $\Theta(1/m)$ for $c\le\frac14$ and $0$ for $c>\frac14$; mark the $(3,3)$ and $(4,4)$ cells as sanity checks (cf. S0336 History).
5. **S38725** Description:
   - Add the monotonicity remark (SML is equivalent to SML on minimal sets).
   - Check (2): add that $f(\lceil m/2\rceil+1)>2g$ makes SML vacuous.
   - Check (3): "$g\ge m^2/(4c_0)$" in place of "$g\ge m^{2-o(1)}$".
   - Replace "per-stage content ... required on every small linearly independent spanning set ... because a composite map produces non-optimal images" by "needed for a one-decomposition witness; for TG$'$ the weaker PBIL / SML$_\exists$ suffice".
6. **S38724, S38726**: none (S38726 may add S38191 to `uses`).

Line file `04-calibration-adversary.md`:
- §1.2(b) compression: $2^{0.4k}\to2^{5k/6}$; existence of $F$ suffices; counting over random $L$ gives $m/O(\log m)$ (SKETCH, §1.5 here).
- §1.2(b) first bullet, §1.3, §2: the certified descent fraction is $\max(\frac sK,\frac{m^2g}{32K^2D_K})$; at $j=1$ under S0338 it is $\Theta(1/m)$, not $m^{-2+o(1)}$. Conclusions unchanged.
- §1.5(c): cite [[S0335]].
- §1.6 opening and §2 item 2: "smallest finishing statement" should be PBIL (or SML$_\exists$); SML is a stronger one-decomposition form.

**Proposed cards for the coordinator** (not created, per my brief; statements and proof in §1.6):
- (a) Conj PBIL (partial-block increment law).
- (b) Conj SML$_\exists$ (some optimal decomposition of $W_m^{\otimes j}\otimes W_c$ loses $c_0rg/m$ dimensions under an $r$-coordinate move).
- (c) Theorem: SML $\Rightarrow$ SML$_\exists$ $\Rightarrow$ PBIL $\Rightarrow$ TG$'$ with $\delta=\min\{1,\frac{c_0}4\}$, $m_0'=\max(m_0,4)$.

Labels used here:
- PROVED and NORM-BASED: S38760 (through Theorem CC, Lemma Q [[S36820]], [[S2303]](2)).
- PROVED, elementary: the chain lemma of §1.6, and every constant check in §1.1-§1.7.
- SKETCH: the counting remark on random compressions (§1.5).
- OPEN: PBIL, SML$_\exists$, SML, S38723.

## Hand-back

Referee 05 (of line 04), `attacks/round59-bk-star/05-referee-04.md`. No Bash, no numerics. Everything re-derived by hand.

**Verdicts**
- **S38720: Gap** in the edge range only. For $N>\frac{mg}2$ the case $k_N=0$ cites Theorem CC, which needs $k\ge1$. Fixed by the direct argument $\sigma_u\ge2$, which needs $N\le\frac{mg}2$. New card `cards-05/S38760-composite-descent-corrected-for-N-at-most-mg-over-2-one-map-kills-on-one-decomposition.md` supersedes S38720. Everything else checks: the map is admissible; the image is exactly $2^{-s}\Psi$; kills $\ge\frac{m^2g}{32ND_N}$; certified cap $\frac{m^2}8$; Corollary 2. All uses have $N\le\frac{mg}4$.
- **S38721: Correct.**
  - (ii) is a tautology. (iii)-(v) are right. (iv) holds: TG$'$ is true at $j=1$ for $m\ge m_1(\delta)$ by S37385.
  - Genuine finding: BK$^*$ overshoots TG$'$ by BK$^*_{\rm high}$, which is open at $j=1$. This is not evidence that BK$^*$ is false: all known decompositions pass.
  - "Right target = stall form" is just TG$'$ itself.
- **S38722: Correct.** The $T\otimes T$ test passes.
- **S38724: Correct.** Constants re-derived. Gons with arbitrary leaves, block-register code trees and cell triangles are all products across $C|R$, so S38373 is no adversary.
- **S38726: Correct.**
- **S38723: Correct with fixes** (Description). Condition (c) needs its exact form. In (d) the exponent is $2^{5k/6}$, not $2^{0.4k}$, at $\gamma\approx m^{6/5}$, and $A$ need not be explicit. The descent fraction under S0338 is $\Theta(1/m)$.
- **S38725: Correct with fixes.** Restatement checks (2) and (3) are imprecise.
- **§1.5(c), generic $\Psi$: PROVED.** It is an instance of S0335; cite it.

**What should replace BK$^*$**
- Round target: TG$'$, by contradiction from a stall.
- Per-stage intermediate: PBIL, where $f(c)=\chi(W_m^{\otimes j}\otimes W_c)$. For $\frac m2+1\le c\le m$ with $f(c)\le2g$, some $r$ has $f(c)-f(c-r)\ge c_0rg/m$.
- Or SML$_\exists$: the same drop under a move on *some optimal* decomposition, the TG$'$-scale analogue of S37703.
- PROVED (§1.6): SML $\Rightarrow$ SML$_\exists$ $\Rightarrow$ PBIL $\Rightarrow$ TG$'$, with $\delta=\min\{1,c_0/4\}$, via restart telescoping as in S37704.
- So the line's claim that finishing laws must range over all small decompositions is wrong. Proposed cards (not created, per the brief): PBIL, SML$_\exists$, and the chain lemma.

**Side notes**
- Counting over random compressions falls short of BK$^*_{\dim}$ at $j=1$ by a factor $\log m$ (SKETCH).
- S38720 gives no witness in the open part of the window.
