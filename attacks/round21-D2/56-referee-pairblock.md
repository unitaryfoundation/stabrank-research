# Route 56: adversarial referee of route 21 §9–15 (cross kill, block-coherence, Theorem 14.1)

Inputs read: `21-slope.md` §1–15; `23-hybrid.md` §1–10 (Lemmas 1.2, 6.1, 6.2, 9.1, 9.2, Cor 3.2, 9.3, Thms 5.1, 7.1). Pure reasoning, every step re-derived by hand. Labels: **Verified** (re-derived, correct), **Verified with fix**, **Gap**, **Improvement**.

## 1. §9, $\gamma$ bookkeeping via the reset — Verified

- The reset inequality is trivial: $D^m_2=(D^m_2+\gamma\delta_0)-\gamma\delta_0$, so $\chi(D^m_2)\le\chi(\psi_\gamma)+1$.
- Growth of $\lvert\gamma\rvert$ per move:
  - R1 and R2: $0$ (route 23 Lemma 9.1; re-checked: $x+a$ has weight $\ge3$ at $x_T=0$, so both $D$ and $\delta_0$ vanish there);
  - R2$'$: one unit per 2 vertices (re-checked: $\lvert x+e_a+e_b\rvert=\lvert x\rvert+2$ at $x_a=x_b=0$, so only $x=0$ picks up a unit);
  - cross kill (Lemma 1.1 with $t=2$): $\le3$ units per 3 vertices (only $S=\{k\},\{l\},\{k,l\}$ have $\lvert a_S\rvert=2$).

  So $\lvert\gamma\rvert$ grows by at most 1 per deleted vertex.
- **Reset schedule.** Reset (to $\gamma=0$, cost 1) whenever the current size drops below half of the size at the last reset. Between resets $\lvert\gamma\rvert\le m_{\rm last}-m\le m$, so $C_\gamma=1$ works and there are $\le\log_2n$ resets.
- The induction target must carry a $-C\log m$ term to absorb these. §14's Cor 14.2 does this. ✓

## 2. Lemma 10.1 and Theorem 10.2 (cross kill) — Verified

**Lemma 10.1.**
- The elements of $\mathcal L_{s_k}$ with $X$-part $a_k$ form the coset $(a_k,b_k)+(0,B_{s_k})$ with $B_{s_k}=U_{s_k}^\perp$.
- $\omega(q_k,q_l)=a_k\cdot b_l+a_l\cdot(b_k+c)$.
- $a_l\notin U_{s_k}=B_{s_k}^\perp$ makes $c\mapsto a_l\cdot c$ a nonzero functional on $B_{s_k}$, so $c$ can zero $\omega$.
- Each Lagrangian element has exactly one sign that stabilises the term, and commutation is sign-blind. ✓

**Theorem 10.2.**
- If $C_k(u)\ne C_l(u)$, both nontrivial, then after possibly swapping $k,l$ some $w\in C_l(u)\setminus C_k(u)$ exists.
- Any $v\in C_k(u)\setminus\{u\}$ exists (nontrivial class) and $v\ne w$.
- Then $a_k=e_u+e_v$ and $a_l=e_u+e_w$ are independent, and $a_l\notin U_k$ since $w\notin C_k(u)$.
- Lemma 1.1 (refereed in `33`) with $T=\{u,v,w\}$ kills $s_k,s_l$. Its proof does not actually need evenness; P4 holds for every term.
- Rate $2/3$, $\gamma$ moves $\le3$. ✓

**Cor 10.3 (block-coherence).** "No cross kill" means: two nontrivial classes of different terms that share a vertex are equal. Classes of one term are disjoint anyway. So all nontrivial classes form one disjoint family $\mathcal B$. ✓ The small check $f(5)\le2<3=2+f(2)$ (with $f(2)=\chi(\delta_{11})=1$) is right.

## 3. Lemma 12.1 (coverage) — Verified

The parts of term $k$'s partition (Lemma 4.4, equivalently route 23 Lemma 3.1) are its classes, all blocks of $\mathcal B$ of size $\le s$, and singletons.
- **Type (i):** $\sum_C\binom{\lvert C\rvert}2\le\sum_C\lvert C\rvert\tfrac{s-1}2\le\tfrac{(s-1)m}2$.
- **Type (ii):** a matching of parts with $\lvert A\rvert\lvert B\rvert\le s\min(\lvert A\rvert,\lvert B\rvert)\le\tfrac s2(\lvert A\rvert+\lvert B\rvert)$, summing to $\le sm/2$.

Every edge has value $1\ne0$ in $\psi_\gamma$, so it lies in some support. Hence $r\ge N/(sm/2)=(m-1)/s$. ✓

## 4. Proposition 12.2 — (a), (b) Verified with a fix; (c) unproved but unused

**(a).** Let $c_k$ be the number of active pair-blocks and $\sigma=m-2c_k$ the number of singletons.
- Type (i) gives $c_k$ edges.
- In type (ii), charge each class 2 and each singleton $\tfrac12$: a $2\times2$ block has 4 edges at charge 4, a $2\times1$ block 2 edges at charge $2.5$, a $1\times1$ block 1 edge at charge 1.
- So $e_k\le2c_k+\tfrac12\sigma=c_k+\tfrac m2$. ✓

**(b), exact form (re-derived).** Assume $r\le(\tfrac12+\epsilon)m$ and let $h$ be the number of terms with $c_k\ge(\tfrac12-\delta)m$.
- From $\sum c_k\ge N-\tfrac m2r$ and $c_k\le\tfrac m2$:
$$h\ >\ \Big(\tfrac12-\tfrac\epsilon\delta+\epsilon\Big)m-\tfrac1{2\delta},\qquad r-h\ <\ \tfrac\epsilon\delta\,m+\tfrac1{2\delta}.$$
- With $\delta=\sqrt\epsilon$ this is $r-h<\sqrt\epsilon\,m+\tfrac1{2\sqrt\epsilon}$. The additive term is $O(1/\sqrt\epsilon)=O(\log m)$, not $O(1)$ as written. This is harmless, since $\sqrt\epsilon m\gg1/\sqrt\epsilon$ for $\epsilon=\Theta(\log^{-2}m)$.
- The dimension claim holds: disjoint active blocks give independent $e_B\in U_k$, so $d_k\ge c_k$. ✓

**(c)** ("near 1-factorisation") is only asserted as "counting slack". It is **not used** in Thm 14.1, so it can simply be dropped.

## 5. Theorem 14.1 — Verified, with one endpoint fix; the $\log^2$ can be improved to $\log$

**Fact used** (route 23 Lemma 9.2 / Cor 9.3; re-derived).
- Terms may be taken even.
- For a non-orthogonal pair, $X(\mathcal I)\subseteq V_{\rm even}$. A nonzero vector there has weight 2 (R2$'$) or $\ge4$ (R2, via Lemma 6.1 plus Lemma 1.2).
- So with neither move available the pair is pure-$Z$: $\mathcal I=\{Z^w:w\in(L_k+L_l)^\perp\}$, $\dim\mathcal I=m-\dim(L_k+L_l)$, and the overlap is $2^{-\dim(L_k+L_l)/2}\le2^{-d_k/2}$.
- For $d_k>D_0=2\log_2(2r)$ this is $<1/(2r)=\theta$. Orthogonal pairs contribute 0. ✓

**Step by step.**
- **Step 1 (structure).** Proposition 12.2(b), with the error term as corrected in §4. ✓
- **Step 2 (window).**
  - Terms in $\bigcup I_j$ must be "others": they have $d<(\tfrac12-\sqrt\epsilon)m$.
  - **Fix:** the last window's closed right end $D_0+(j+1)g$ may equal $(\tfrac12-\sqrt\epsilon)m$, where a high term can sit. Require $D_0+(j+1)g<(\tfrac12-\sqrt\epsilon)m$. This changes $J$ by at most 1.
  - Pigeonhole: #others $<J$ gives an empty window. Then $L=\{d\le T_0\}$ and $H=\{d>T_0+g\}$ partition the terms, and $L\subseteq$ others. ✓
- **Step 3 (Gershgorin).** $k\in H$ has $d_k>T_0+g>D_0$, so every off-diagonal entry in its row is $<\theta$, and the row sum over $H$ is $<r\theta=\tfrac12$. Hence $\lambda_{\min}(G_{HH})\ge\tfrac12$. ✓ Only $H$–$H$ entries are needed; $L$'s conditioning never enters.
- **Step 4 (mass).** $\lVert\Pi_{U_L}\hat s_k\rVert^2=\lvert A_k\cap U_L\rvert\,2^{-d_k}\le\sum_{l\in L}2^{d_l}2^{-d_k}<\lvert L\rvert\,2^{T_0}2^{-T_0-g}$. Summing over $H$: $\mu_H<\lvert H\rvert\lvert L\rvert2^{-g}\le r^22^{-g}\le2^{-6}$ for $g\ge2\log_2r+6$. ✓
- **Step 5 (coefficients).**
  - $\tfrac12\lVert c_H\rVert^2\le\lVert f_H\rVert^2=\lVert\Pi_{U_L^c}f\rVert^2+\lVert\Pi_{U_L}f_H\rVert^2$, using $f_L=0$ off $U_L$.
  - $\lVert\Pi_{U_L^c}f\rVert^2\le\lVert\psi_\gamma\rVert^2=N+\lvert\gamma\rvert^2$.
  - Cauchy–Schwarz: $\lVert\sum c_k\Pi\hat s_k\rVert^2\le\lVert c_H\rVert^2\sum\lVert\Pi\hat s_k\rVert^2$.
  - So $\lVert c_H\rVert^2\le\tfrac{64}{31}(N+\lvert\gamma\rvert^2)\approx2.065(N+\lvert\gamma\rvert^2)$. ✓
- **Step 6.** Each term covers $\le m$ edges (Lemma 12.1 with $s=2$), and $\lvert L\rvert\le$ #others, so $\lvert E'\rvert\ge N-\lvert L\rvert m\ge N/2$. ✓
- **Step 7 (fidelity).** On $E'$, $f_L=0$ and $f=1$, so $f_H=1$. Then
$$\lvert E'\rvert\le\sum_{k\in H}\lvert c_k\rvert\,\lvert\langle\mathbf 1_{E'}|\hat s_k\rangle\rvert\le\lVert c_H\rVert\sqrt{\tfrac{225}{32}\lvert H\rvert},$$
  using route 23 Cor 3.2 (re-checked table: $\max_de(d)2^{-d/2}=15/\sqrt{32}$ at $d=5$). Hence
$$\lvert H\rvert\ \ge\ \frac{N^2/4}{2.07\cdot\tfrac{225}{32}(N+C_\gamma^2m^2)}.$$
  With $C_\gamma=1$ this is $\ge m^2/350$, which exceeds $r\le m$ once $m>350$. ✓

**Explicit constant (as written).** $\epsilon=1/(36g^2)$ with $g=\lceil2\log_2m\rceil+6$, i.e. $\epsilon\approx\frac1{144\log_2^2m}=\frac{(\ln2)^2}{144\ln^2m}\approx\frac{0.0033}{\ln^2m}$, for $m\ge m_0$ (a few thousand: the conditions are $\sqrt\epsilon m\gg1/\sqrt\epsilon$, $D_0\ll m$, $m>350$).

**Improvement (Verified): replace $\log^2m$ by $\log m$.** The square root comes only from choosing $\delta=\sqrt\epsilon$ in Prop 12.2(b). Take $\delta=\tfrac14$ instead.
- The high terms are those with $c_k\ge m/4$, hence $d\ge m/4$. By §4, #others $<4\epsilon m+2$.
- The windows below $m/4$ number $J\ge(m/4-D_0)/g-1\approx m/(4g)$.
- The empty window needs $4\epsilon m+2<J$, i.e. $\epsilon<1/(16g)-O(1/m)$.
- Step 6 needs $4\epsilon m^2\le N/2$, true for $\epsilon\le1/16$.
- Steps 3–5 and 7 are unchanged.
- So **$r\ge(\tfrac12+\frac{c'}{\log m})m$ with $\epsilon\approx\frac1{32\log_2m}\approx\frac{0.0217}{\ln m}$**, and Cor 14.2 becomes $\chi(D^n_2)\ge\frac n2+\Omega(n/\log n)$, conditional on the same large-block hypothesis. The limit of the window method is $\epsilon=\Theta(1/g)$: one needs #others $<m/\Theta(g)$.

## 6. Corollary 14.2 (induction) — Verified with a fix

- **Moves and their rates.**
  - R1: 1 kill per vertex.
  - R2$'$: 2 per 2.
  - R2, cross kill: 2 per 3.
- **Target.** $h(m)=(\tfrac12+c/\log m)m-C\log m$ (or with $\log^2$). $m/\log m$ is increasing, so $h(m)-h(m-t)\le t(\tfrac12+c/\log m)+o(1)$, which is $\le$ the kills of each move for $m\ge m_0$ ($t=1,2,3$ give 1, 2, 2). ✓
- **Resets.** $\le\log_2n$ of them, absorbed by $C\log m$ (see §1). ✓
- **Fix.** The move list must also contain the **block double kill** of Lemma 15.1: Lemma 1.1 with weight-2 $X$-parts inside a shared block when $a^{\mathsf T}M_{kl}a'=0$. It is not a cross kill, because the classes are equal. It has rate $2/3$ and $\gamma$-drift $\le3$, so the induction is unaffected. Without it, "admits no move" in Lemma 15.1 is not the same move set as in Thm 14.1 and Cor 14.2. For the pair-block case ($s\le2$) it is irrelevant.

## 7. Lemma 15.1 (cocycle rule, $\le2$ terms, sieve characterisation) — Verified

**Well-definedness.**
- For $a\in\mathrm{Even}(B)\subseteq U_k$ the killers are $(a,b_k(a)+c)$ with $c\in U_k^\perp$, and $a\mapsto b_k(a)$ is linear modulo $U_k^\perp$ (the Lagrangian is a subspace).
- $B_k(a,a'):=a'\cdot b_k(a)$ is well defined because $a'\cdot c=0$.
- It is symmetric by isotropy: $\omega((a,b_k(a)),(a',b_k(a')))=0$. ✓

**Commutation.** $\omega\big((a,b_k(a)+c),(a',b_l(a')+c')\big)=a\cdot b_l(a')+a'\cdot b_k(a)+a\cdot c'+a'\cdot c$. The last two vanish since $a,a'\in U_k\cap U_l$, leaving $a^{\mathsf T}(B_k+B_l)a'$. ✓

**Cocycle rule.** $M_{kl}+M_{lj}=B_k+2B_l+B_j=M_{kj}$ over $\mathbb F_2$. ✓

**At most two terms.** With three terms active on $B$ and $a=e_u+e_v$, $a'=e_u+e_w$, the three values $x_{kl}+x_{lj}=x_{kj}$ cannot all be 1. A zero value gives commuting killers with independent $X$-parts in $\{u,v,w\}$, hence a Lemma 1.1 double kill. ✓

**Sieve characterisation.** The condition is $\beta(a,a')=1$ whenever $\lvert a\cap a'\rvert=1$.
- From $e_{23}=e_{12}+e_{13}$: $1=\beta(e_{12},e_{23})=\beta(e_{12},e_{12})+1$, so $\beta(e_{12},e_{12})=0$. This needs only $\lvert B\rvert\ge3$; the separate $\lvert B\rvert=3$ remark is unnecessary.
- So $\beta$ agrees with the dot product on the basis $e_{1j}$, hence everywhere.
- The dot product meets the condition ($a\cdot a'=\lvert a\cap a'\rvert$ mod 2).
- It is the polarisation of $e_2$ ($e_2(x+y)=e_2(x)+e_2(y)+x\cdot y$), i.e. the relative Hessian of the sieve pair. ✓

**Caveat.** "Sieve-type pair" here means only that the *relative* Hessian restricted to $\mathrm{Even}(B)$ is the dot product. The two terms may differ arbitrarily outside $\mathrm{Even}(B)$ (other blocks, weight-$\ge4$ directions). The phrase "every large block is carried by a single term or a sieve pair" should be read in that restricted sense.

## Verdict

- **Thm 10.2 (cross kill), Cor 10.3 (block-coherent residual), Lemma 12.1, Prop 12.2(a)(b), Thm 14.1, Cor 14.2, Lemma 15.1: Verified.** All required inputs (route 23 Lemmas 6.1, 6.2, 9.1, 9.2, Cor 3.2; route 21 Lemma 1.1 as refereed in `33`) were re-derived where used.
- **Fixes needed, all cosmetic:**
  - (1) Prop 12.2(b): the additive error is $O(1/\sqrt\epsilon)$, not $O(1)$.
  - (2) Thm 14.1 step 2: the windows must end strictly below $(\tfrac12-\sqrt\epsilon)m$.
  - (3) Prop 12.2(c) is unproved; drop it (it is unused).
  - (4) Add the block double kill of Lemma 15.1 to the move list of Thm 14.1 and Cor 14.2 (rate $2/3$, harmless).
  - (5) "Sieve-type pair" in §15 constrains only the relative Hessian on $\mathrm{Even}(B)$.
- **Key question: yes, correct.** "All moves exhausted plus pair classes (block-coherent, all blocks of size $\le2$) implies $r\ge(\tfrac12+c/\log^2m)m$" holds with explicit $c=(\ln2)^2/144\approx0.0033$ (natural log), for $m\ge m_0$ with $m_0$ in the low thousands (steps 2 and 7).
- **Improvement (Verified):** choosing $\delta=\tfrac14$ instead of $\sqrt\epsilon$ in Prop 12.2(b) gives $r\ge(\tfrac12+\frac{0.02}{\ln m})m$, and hence Cor 14.2 becomes $\chi(D^n_2)\ge\frac n2+\Omega(\frac n{\log n})$ conditional on the large-block hypothesis.
- **Status of the headline:** this is a **conditional** super-half bound. Unconditionally, route 21 now proves $r\ge(\tfrac12+c/\log m)m$ for every move-free decomposition without blocks of size $\ge3$. The first unconditional $\chi(D^n_2)>n/2+\omega(1)$ still needs the large-block (sieve-pair) residual.

---

# Part 2: route 21 Part V (§16–17)

## 8. Lemma 16.1 (coverage with large blocks) — Verified (constant 2 suffices)

In term $k$'s partition the parts are its active pair-blocks, its active large blocks, and singletons. By block-coherence, a block not active in $k$ splits into singletons, so large parts occur only for **active** large blocks.
- Pieces with no large part are charged as in Prop 12.2(a). There are at most $m-2c_k$ singletons, so these contribute $\le c_k+m/2$.
- A type-(ii) piece $A\times B'$ with $A$ large has $\lvert A\rvert\lvert B'\rvert\le s_0\lvert A\rvert$, charged to $A$. Each part lies in at most one piece.
- Type (i) contributes $\binom{\lvert A\rvert}2\le s_0\lvert A\rvert/2$ per active large block.

Each large block is active in $\le2$ terms (Lemma 15.1, which needs the block double kill in the move set; see Verdict fix 4). So the total extra is $\le2s_0m_L$. The stated $3s_0m_L$ is a safe overcount. ✓

## 9. Theorem 16.2 — Verified; with the $\delta=\tfrac14$ version, blocks up to $cm/\log m$ are harmless

- Replacing $N-\tfrac m2r$ by $N-\tfrac m2r-3s_0m$ in Prop 12.2(b) gives, for any $\delta$,
$$r-h\ <\ \frac{\epsilon+3s_0/m}{\delta}\,m+\frac1{2\delta}.$$
  Every term with $c_k\ge(\tfrac12-\delta)m$ still has $d_k\ge c_k$.
- **Step 6.** $\sum_{k\in L}e_k\le\lvert L\rvert m+3s_0m$, since the large-block extras sum to $\le3s_0m$ over *all* terms. So $\lvert E'\rvert\ge N/2$ as long as $\lvert L\rvert m+3s_0m\le N/2$. ✓
- **Steps 2–5 and 7** use only dimensions, supports, the Fact and Cor 3.2. None of these depends on block sizes. ✓
- **As written** ($\delta=\sqrt{\epsilon'}$, $\epsilon'=\epsilon+6c/\log^2m$): correct, and gives $r\ge(\tfrac12+c'/\log^2m)m$ for blocks $\le cm/\log^2m$.
- **With $\delta=\tfrac14$ (Improvement, Verified).** #others $<4(\epsilon+3s_0/m)m+2$ must be below $J\approx m/(4g)$ with $g\approx2\log_2m$. So both $\epsilon\le1/(40g)$ and $s_0\le m/(160g)$ work. **Blocks up to $c_1m/\log m$ are harmless, with gain $c_2/\log m$** (roughly $c_1\approx c_2\approx\tfrac1{300}$ in $\log_2$ units).

## 10. Corollary 16.3 — Verified

- Huge blocks are disjoint and have size $>s_0$, so there are $<m/s_0$ of them: $O(\log^2m)$ as written, $O(\log m)$ with §9's threshold.
- Each has $\le2$ carriers, so there are $O(\log m)$ huge-block terms.
- Each carrier has $d\ge\lvert B\rvert-1>D_0$, so it is far from everything by the Fact.
- The remark about $D^5_2$ and $D^6_2$ is right: block $[m]$, carried by the sieve pair. ✓

## 11. Lemma 17.1 — Verified

- On $F_B=\{x_{[m]\setminus B}=0\}$ the target is $D^B_2+\gamma\delta_0$. ✓
- **Non-carriers.** If $e_u+e_v\in U_k$ with $u,v\in B$, the class of $u$ in $U_k$ is nontrivial, hence a block, hence $B$ (blocks are disjoint), so $k$ would be a carrier. Restriction replaces $U_k$ by $U_k\cap\mathbb F_2^B$, which cannot create weight-2 vectors. So by Lemma 4.4 each non-carrier meets $K_B$ in a matching. ✓
- **Carriers.** $F_B\cap V_{\rm even}=\mathrm{Even}(B)$, and a carrier's direction space contains $\mathrm{Even}(B)$. So a restricted carrier (if nonzero, taking terms even) is full on $\mathrm{Even}(B)$: the two carriers have **common support** there. Route 26's cluster inequality then applies to them as a one-flat, $\le2$-term cluster. I accept Thm 2.2 as refereed elsewhere and did not re-check it here. ✓

The two finishing routes (coverage; junk) and Conjecture 17.2 are correctly labelled open.

## 12. Part VI — not yet available

`21-slope.md` currently ends at Summary 5. I will referee Part VI when it appears. Meanwhile, here is the gap Part VI must close, stated precisely.

**(G1) The block $B=[m]$ (full sieve).** Restricting to $F_B$ is the identity, so induction on $m$ gains nothing. The statement needed is
$$\chi(g_m)\ \ge\ \Big(\tfrac12+\tfrac{c}{\log m}\Big)m-O(1),\qquad g_m=\sum_{\lvert x\rvert\equiv2\ (4),\ \lvert x\rvert\ge6}\delta_x\ \ (\text{the sieve junk}),$$
or more precisely its version with the two carriers free to be any sieve-type pair. This is route 26's circular junk rank. $g_m$ has short relations (it is not length-$\ge8$ junk), so routes 36 and 38 do not apply. And $g_m$ is not a smaller instance of $D_2$.

A possible handle: restricting $g_m$ to $x_T=1_T$ for a 4-set $T$ gives the analogous junk layer on $m-4$ coordinates (weights shift by 4). But the restriction of the *whole* decomposition, carriers included, then carries the sieve's values too. So one needs an induction on the pair (sieve, junk) jointly, not on $D_2$.

**(G2) A proper huge block $B\subsetneq[m]$.**
- By induction, at least $h(\lvert B\rvert)$ terms meet $F_B$, and at least $h(m-\lvert B\rvert)$ meet $F_{[m]\setminus B}$.
- The loss is the number of terms meeting both, and the cross edges $B\times([m]\setminus B)$ lie in neither face.
- So the needed step is a **superadditivity** $\chi\ge h(\lvert B\rvert)+h(m-\lvert B\rvert)-O(1)$. Its general form is false ($\chi(2K_3)=2$, route 2 Part II), so it must use the specific residual structure: the carriers of $B$ are far and high-dimensional, and non-carriers are classless on $B$.
- With $O(\log m)$ huge blocks, an $O(1)$ loss per block would be affordable against a gain of $cm/\log m$, but an $O(\lvert B\rvert/\log)$ loss would not.

## Verdict 2

- **Lemma 16.1: Verified.** The constant 3 can be 2.
- **Thm 16.2: Verified.** With the $\delta=\tfrac14$ choice of Part 1 it strengthens to: **move-free block-coherent decompositions with all blocks of size $\le c_1m/\log m$ have $r\ge(\tfrac12+c_2/\log m)m$.**
- **Cor 16.3: Verified.** $O(\log m)$ huge blocks with the improved threshold, all carriers far.
- **Lemma 17.1: Verified.** Non-carriers are classless on $B$, and carriers have common support on $\mathrm{Even}(B)$, so route 26's cluster inequality applies.
- **Key question: the induction does not yet close.** Unconditionally, route 21 has $\chi(D^n_2)\ge n/2+\Omega(n/\log n)$ **for every decomposition path that never meets a huge sieve-carried block**. The precise remaining gap is:
  - **(G1)** the full-sieve case: junk rank of $g_m$ (or of a sieve-type pair's junk) at rate $\tfrac12+c/\log m$. This is not reducible to smaller $m$ by restriction alone.
  - **(G2)** proper huge blocks: a structured superadditivity across $B\mid[m]\setminus B$, with $O(1)$ loss per huge block, that accounts for the cross edges.
- Part VI will be refereed against (G1)/(G2) when written.

---

# Part 3: (G2) attacked directly, and a first referee pass on Part VI §17$'$–18

## 13. Part VI §17$'$–18: referee (first pass)

**§17$'$.** It correctly adopts the fixes and the $\delta=\tfrac14$ improvement. The threshold "huge $>cm/\log m$" agrees with my §9. ✓

**§18, arithmetic.** Put $\varphi(x)=\tfrac x2+\tfrac{cx}{\log_2x}$.
- **Case (a), moves.** $(x/\log_2x)'\le1/\log_2x$, so $\varphi(m)-\varphi(m-j)\le j(\tfrac12+c/\log_2(m-j))$. This is $<j$ for $j=1$ and $<2$ for $j=2,3$ once $c/\log_2m<\tfrac16$. The inequality must be strict; it is for large $m$. ✓
- **Case (c), split.** Let $s=\min(b,m-b)\le m/2$. Using $x/\log x\ge x/\log m$ for the larger part:
$$\varphi(b)+\varphi(m-b)-\varphi(m)\ \ge\ cs\Big(\tfrac1{\log_2s}-\tfrac1{\log_2m}\Big)\ \ge\ \frac{cs}{\log_2s\,\log_2m}\ \ge\ \frac{cs}{\log_2^2m},$$
  since $\log_2m-\log_2s\ge1$. Then $g(b)+g(m-b)-\kappa\ge g(m)+cC_\kappa-C_1-\kappa$, so $C_\kappa=(\kappa+C_1)/c$ works. The induction needs $b,m-b\ge m_0$, which holds since $s\ge C_\kappa\log^2m$. ✓
- **Resets.** Not re-derived there. My §1 supplies them: $C_\gamma=1$, at most $\log_2n$ resets, absorbed into the $-O(\log n)$ of Thm 18.1. ✓
- **Case (b).** This is Thm 16.2 in its $1/\log$ form (my §9). ✓

**Comment on (GS$'$).** As stated ("no move-free optimal decomposition has a block of size $\ge m-C\log^2m$") it is **stronger than needed**. It would forbid near-global sieves from being optimal at all, which is route 26's open Question 8.3 and the $n\le6$ behaviour in disguise. The induction only needs the inequality
$$\text{(GS}''\text{)}\qquad r\ \ge\ g(m)\quad\text{for such decompositions}.$$
I recommend replacing (GS$'$) by (GS$''$).

**So Thm 18.1 is correct as an implication.** Everything now hinges on (SL$_\kappa$), which is my (G2), and on (GS$''$), which is (G1) plus a thin band.

## 14. (G2) = (SL$_\kappa$): what the residual structure gives

Setting: a move-free, block-coherent decomposition of $\psi_\gamma$ on $[m]$ with a huge block $B$, $\lvert B\rvert=b$, and $s=\min(b,m-b)\ge C_\kappa\log^2m$. Put $F_B=\{x_{[m]\setminus B}=0\}$ and $F'=\{x_B=0\}$, with targets $D^b+\gamma\delta_0$ and $D^{m-b}+\gamma\delta_0$.

**14.1 Face count (Proved).** Let $r_B$ and $r'$ be the numbers of terms meeting $F_B$ and $F'$, and let $O$ be the terms meeting both. By induction $r_B\ge f(b)$ and $r'\ge f(m-b)$, hence
$$r\ \ge\ f(b)+f(m-b)-\lvert O\rvert .$$
**(SL$_\kappa$) follows whenever $\lvert O\rvert\le\kappa$.** Note $F_B\cap F'=\{0\}$.

**14.2 Which terms lie in $O$ (Proved facts).**
- **(i) Terms through $0$** (linear supports, type (i) of Lemma 4.4) lie in $O$. They cover only within-class edges, so they never cover cross edges.
  - A non-carrier through $0$ covers on $K_B$ only within-class edges of $B$. Its classes on $B$ are singletons, so **it covers no edge of $K_B$**.
  - Such a term is useless on the $B$-side as a coverer. It still counts in $r_B$ if it helps cancel junk.
- **(ii) Carriers of $B$.** Their support contains a translate of $\mathrm{Even}(B)$. Such a support meets $F'=\{x_B=0\}$ iff its $B$-projection contains $0$. So a carrier lies in $O$ iff it also reaches $x_B=0$. There are $\le2$ carriers, contributing $\le2$ to $\lvert O\rvert$. ✓
- **(iii) Non-carriers not through $0$.** A support $p+U$ with $p\in F_B$, $q\in F'$ has $p+q\in U$, a direction with nonzero parts on both sides. **These are the dangerous overlaps.** The simplest are "zipper lines" $\{e_a+e_b,\ e_c+e_d\}$ with $a,b\in B$ and $c,d\notin B$: direction of weight 4, classless, one edge on each side.

**14.3 Zipper lines are genuinely compatible with the residual (Sketch: no forced move found; not a full proof that a move-free near-optimal decomposition with $\Theta(m)$ zippers exists).**
- A line term has dimension 1, so it is low and at most 2 edges are covered.
- Moves need a common stabilizer with nonzero $X$-part between two *non-orthogonal* terms. A zipper line $\ell$ and a carrier on $\mathrm{Even}(B)\times\ldots$ are orthogonal unless they share a point, and they share no $X$-direction (weight-4 direction with both sides nonzero, versus directions inside $\mathrm{Even}(B)$ plus the carrier's other directions). So no forced move.
- Zipper lines do not change block-coherence, since they are classless.

**So the face count alone cannot prove (SL$_\kappa$):** a decomposition may pair up its two sides with $\Theta(m)$ zipper lines, each counted in both $r_B$ and $r'$.

**14.4 A weighted face count removes line-type overlaps but not planes (Sketch).**
- An overlap term that covers $\le2$ edges in total (lines) can be replaced, in the restricted decomposition on $F_B$, by its point trace. So charge each overlap term $\tfrac12$ to each side.
- This needs the restricted problems to tolerate "half terms", i.e. a fractional form of the induction hypothesis: $\sum_kw_k\ge f(b)$ for weights $w_k\ge\mathbf 1[\text{term meets }F_B]\cdot(\text{its share})$. The induction hypothesis is integral, so this is **not available**.
- It also fails for plane or higher overlap terms, which cover 4 or more edges per side at once.

**14.5 Where a proof could come from (Conjecture, with a precise reduction).**
- (SL$_\kappa$) would follow from a **joint induction on the pair of faces**. Define
$$f(b\,\|\,m-b)=\min\chi\big(D^b\oplus D^{m-b}\oplus(\text{all cross edges})+\gamma\delta_0\big)=f(m),$$
  and prove $f(m)\ge f(b)+f(m-b)-\kappa$ by showing that an optimal decomposition either has a move with a kill *on the cross part* (a zipper line is killed by its own weight-4 stabilizer through R2 only if it pairs with a non-orthogonal partner), or has $\lvert O\rvert\le\kappa$.
- This is exactly the DS($\kappa$) superadditivity of route 2 (Thm 7.4) with the cross edges present. Route 2 showed that DS(1) fails **without** cross edges ($\chi(2K_3)=2$), and it is open with them.
- The residual structure (non-carriers classless on $B$, $\le2$ far carriers) settles only case (ii). Cases (i) and (iii) are where DS fails, and I have no argument that they cost anything.

## Summary 3

- **Part VI §17$'$–18 (first pass): arithmetic Verified.** The move-step inequalities hold, and the split inequality $\varphi(b)+\varphi(m-b)-\varphi(m)\ge cs/\log_2^2m$ is correct. With my §1 resets, Thm 18.1 is **correct as an implication** from (SL$_\kappa$) and (GS$'$).
  - Recommendation: weaken (GS$'$), which asserts non-optimality of near-global sieves, to the needed inequality (GS$''$): $r\ge g(m)$ for such decompositions.
- **(G2) = (SL$_\kappa$) is not proved.**
  - **Proved:** $r\ge f(b)+f(m-b)-\lvert O\rvert$, where $O$ is the set of terms meeting both faces. Carriers contribute $\le2$ to $O$. Non-carriers through $0$ cover no edge of $K_B$.
  - **Obstruction (Sketch):** "zipper lines" $\{e_a+e_b,e_c+e_d\}$ across $B\mid B^c$ are classless, low, move-free and block-coherent-compatible, and can make $\lvert O\rvert=\Theta(m)$. So the face count cannot give $O(1)$ loss.
  - Fixing this needs a fractional or joint induction. It is exactly route 2's DS($\kappa$) superadditivity *with cross edges*, which is open. The known counterexample $\chi(2K_3)=2$ has no cross edges, so it does not refute (SL$_\kappa$).
- **Precise remaining gap for an unconditional $\chi(D^n_2)\ge n/2+\Omega(n/\log n)$:**
  - (SL$_\kappa$), i.e. DS($\kappa$) with cross edges, for move-free block-coherent decompositions with a huge block; the face-count loss comes from overlap terms (lines/planes zipping the two faces);
  - (GS$''$), the near-global sieve (route 21's (G1) side).
- **Next step for (G2):** decide whether zipper-line overlaps can actually coexist with near-optimality. A decomposition using $\Theta(m)$ zippers covers only $O(m)$ edges with them. So the rest must cover $\approx N$ edges with $r-\Theta(m)$ terms, and Thm 14.1's fidelity argument might then apply to the non-zipper part: zippers are low-dimensional, so they sit in $L$ and contribute few edges to $U_L$. That is the most promising way to turn the face count into (SL$_\kappa$).

---

# Part 4: the non-zipper part, a random parity kill, and route 57

## 15. A new general lemma: random parity kill (Proved)

**Lemma 15.1$^\ast$ (random parity kill).** Let $D^m_2+\gamma\delta_0=\sum_{k\le r}c_k\hat s_k$ be any decomposition, with $\mathrm{supp}\,\hat s_k=p_k+U_k$ and $\delta_k:=\dim(U_k+\langle p_k\rangle)\in\{d_k,d_k+1\}$. For every $T\subseteq[m]$ with $1\le\lvert T\rvert\le m-1$,
$$r\ \ge\ \#\{k:\ \mathrm{supp}\,\hat s_k\subseteq\{\lvert x_T\rvert\ \text{even}\}\}\ +\ \gamma(\lvert T\rvert,m-\lvert T\rvert)\ \ge\ \#\{\cdots\}+\tfrac m2-1 .$$
Averaging over uniformly random $T$ gives
$$r\ \ge\ \tfrac m2-1+\sum_k2^{-\delta_k}-r\,2^{1-m}.$$

*Proof.*
- $\tfrac12(1-Z^{1_T})$ is a Pauli projector. It maps stabilizer states to stabilizer states or $0$, kills every term supported in $\{\lvert x_T\rvert\text{ even}\}$, and maps the target to the cross edges $K_{T,T^c}\cong W_T\otimes W_{T^c}$. The $\delta_0$ term dies, since $0$ has even $T$-parity.
- Hence $r-\#\{\text{killed}\}\ge\gamma(t,m-t)\ge\lfloor\tfrac{t-1}2\rfloor+\lfloor\tfrac{m-t-1}2\rfloor+1\ge\tfrac m2-1$ (known bound, brief).
- A term is killed iff $1_T\perp U_k$ and $1_T\cdot p_k=0$, i.e. $1_T\in(U_k+\langle p_k\rangle)^\perp$. For uniform $T$ this has probability exactly $2^{-\delta_k}$.
- Discarding $T\in\{\emptyset,[m]\}$ (probability $2^{1-m}$) costs at most $r2^{1-m}$ in the expectation. $\square$

**Checks.**
- $D^6_2$ (sieve pair plus $\delta_{1^6}$): $\delta=5,5,1$, so the bound is $2+\tfrac1{16}+\tfrac12\approx2.56$, i.e. $\ge3$. ✓ Tight.
- $D^5_2$: $\tfrac32+2\cdot2^{-4}-2\cdot2^{-4}=\tfrac32$, i.e. $\ge2$. ✓
- The lemma contains the classical $\lceil(m-1)/2\rceil$.

**Consequence (Proved).** If $r\le(\tfrac12+\epsilon)m$, then $\sum_k2^{-\delta_k}\le\epsilon m+1+o(1)$. So at most $2^{D+1}(\epsilon m+1)$ terms have $d_k\le D$. **Near-tight decompositions have very few low-dimensional terms**, whatever their block structure.

## 16. Applying it to (G2) and to the non-zipper part (not closed)

**16.1 Zippers are now rare, but not rare enough.** A zipper line has $\delta=2$, so $\#\text{zippers}\le4(\epsilon m+1)$. With $\epsilon=c/\log m$ this is $O(m/\log m)$, still far above the $O(1)$ that (SL$_\kappa$) needs.

Combining the face count with the random kill convexly,
$$r\ \ge\ \lambda\big(f(b)+f(m-b)-\lvert O\rvert\big)+(1-\lambda)\Big(\tfrac m2-1+\sum2^{-\delta_k}\Big).$$
Zippers cancel at $\lambda=\tfrac15$, but then only a $\lambda$-fraction of the inductive gain $cm/\log m$ survives. The constant $c$ is not preserved, **so the induction does not close.**

**16.2 The window argument on the non-zipper part (the coordinator's suggestion).** Thm 14.1 needs *all but $O(m/g)$* terms to sit at dimension $\ge m/4$. With a huge block $B$ ($b$ large), the Step-1 count becomes
$$\sum c_k\ \ge\ N-\tbinom b2-\tfrac m2r-O(m\log m).$$
This is informative only for $b\le(1/\sqrt2-\eta)m$, and even then it forces only a *constant fraction* of terms to be high, not all but $O(m/g)$. The random kill controls only dimensions $\le\log(1/\epsilon)+O(1)$. Intermediate-dimensional correctors, of dimension $\log m$ to $m/4$, remain uncontrolled. **The window argument does not transfer.**

**16.3 What is proved toward (G2).**
- Face count $r\ge f(b)+f(m-b)-\lvert O\rvert$ (Part 3).
- Overlap terms of $\delta$-dimension $\le D$ number $\le2^{D+1}(\epsilon m+1)$ (Lemma 15.1$^\ast$).
- Monochromatic or single-carrier blocks of size $\ge(\tfrac12+c/\log m)m+4$ are done outright (route 57, below).

(SL$_\kappa$) remains open for:
- monochromatic blocks with $cm/\log m<b<(\tfrac12+c/\log m)m$ whose overlap consists of $\gg1$ terms of dimension $\gtrsim\log\log m$;
- all bichromatic blocks.

## 17. Referee of route 57 (`57-sieve-blocks.md`)

- **Lemma 1.1: Verified.** This is my §11. For (a), two points $1_F+e_a$ and $1_F+e_{a'}$ differ by a weight-2 vector.
- **Lemma 1.2: Verified.**
  - For a stabilizer phase, $\theta(x+a)/\theta(x)=\mathrm{const}(a)\cdot(-1)^{b_\theta(a)\cdot x}$, including the $i^\ell$ parts: these enter via the diagonal of the Lagrangian $Z$-part.
  - So zero relative Hessian on $\mathrm{Even}(B)$ makes the ratio constant, i.e. a character.
  - Such characters are $\pm1$-valued (since $\chi(a)^2=\chi(0)$) and have the form $(-1)^{\eta\cdot x}$.
  - The product $c_ks_k+c_ls_l=c_ks_k(1-\lambda\rho_0(-1)^{\eta\cdot x})$ at $e_2$-odd points is correct.
- **Prop 2.1: Verified**, all three cases.
  - An active term whose $R_B$-trace is the odd coset or empty does nothing at even points. Then the internal edges alone force $\ge b-1$ outside terms.
  - In the bichromatic case, $F$ can be chosen for $b\ge10$ as stated.
- **Cor 2.2: Verified with a fix.** "$r\ge2+\omega_B$" presumes two active terms.
  - With a single carrier the bound is $r\ge1+(b-5)=b-4$.
  - For a monochromatic pair it is $b-3$ as stated.
  - Slope 1 for giant monochromatic blocks stands.
- **Prop 3.1 (parity kill): Verified.** It is the special case $T=B$ of my Lemma 15.1$^\ast$, with the active terms added to the killed set.
- **§4 (no leverage from depth): agreed.**
- **§5.1 = route 21 Thm 16.2: Verified** (my §9). With $\delta=\tfrac14$ the threshold is $c_1m/\log m$.

**What route 57 gives for (GS$''$).** Near-global blocks ($b\ge m-C\log^2m$) that are single-carrier or monochromatic force $r\ge b-4\ge m-O(\log^2m)\gg g(m)$. So **(GS$''$) reduces to bichromatic near-global sieves.**

For the model bichromatic configuration of route 57 §5.3 (colour classes $P_0,P_1$; pair covering $K_{P_0,P_1}$; classless correctors covering $K_{P_0}\sqcup K_{P_1}$ by matchings), Lemma 15.1$^\ast$ with $T=P_0$ gives $r\ge\#\{\text{correctors of pure }P_0\text{-parity}\}+\tfrac m2-1$.
- Correctors generated by within-class matching edges are pure (all their directions and base points have even $P_0$-weight). If they are, $r\ge m-O(1)$.
- **So the bichromatic adversary must use correctors with odd-$P_0$ directions.** These are exactly route 57's open Lemma P, with $B$ replaced by a colour class.
- Such a corrector's flat contains cross edges $P_0$–$P_1$, which the pair already covers, so it creates extra cancellation needs. I could not turn that into a count.

## Summary 4

- **New, Proved: random parity kill (Lemma 15.1$^\ast$).** For every decomposition of $D^m_2+\gamma\delta_0$,
$$r\ \ge\ \tfrac m2-1+\sum_k2^{-\dim(U_k+\langle p_k\rangle)}-o(1).$$
  It is tight on $D^5_2$ and $D^6_2$, and it contains $\lceil(m-1)/2\rceil$ and route 57's Prop 3.1 as special cases. **So in a near-tight decomposition ($r\le(\tfrac12+\epsilon)m$) at most $2^{D+1}(\epsilon m+1)$ terms have dimension $\le D$.**
- **(G2) is still not closed.**
  - Zipper overlaps are now bounded by $O(\epsilon m)=O(m/\log m)$ (they have $\delta=2$), but (SL$_\kappa$) needs $O(1)$.
  - A convex combination of the face count and the random kill preserves only a fraction of the inductive gain.
  - Thm 14.1's window argument does not transfer to the non-zipper part: with a huge block, the Step-1 count no longer forces all but $O(m/\log m)$ terms to be high-dimensional, and intermediate-dimensional correctors are uncontrolled.
- **Route 57: Verified**, with one fix (single-carrier block: $r\ge b-4$, not $b-3$). **(GS$''$) is proved for single-carrier or monochromatic near-global blocks**, and it reduces to bichromatic near-global sieves.
  - For those, Lemma 15.1$^\ast$ with $T=$ a colour class shows the adversary must use correctors with odd colour-parity directions: route 57's Lemma P in colour form.
- **Precise remaining gap:**
  - (SL$_\kappa$) for monochromatic blocks of intermediate size and for bichromatic blocks;
  - (GS$''$) for bichromatic near-global sieves.

  In both, the missing ingredient is a cost for **mixed-parity (GHZ-like across the split) correctors of intermediate dimension**.

---

# Part 5: weighted parity kills, their exact limits, and a reduction to $W\otimes W$

Notation: term $k$ has support $p_k+U_k$, and $W_k:=U_k+\langle p_k\rangle$ with $\delta_k=\dim W_k$. Put $\varphi_B(w)=w\cdot1_B$. A term is **pure** (for $B$) if $\varphi_B\equiv0$ on $W_k$, and **mixed** otherwise.

## 18. Weighted random parity kill: exact formula (Proved)

Take $T=B\triangle R$ with $R$ a $q$-biased random set (each coordinate independently with probability $q$), and put $\rho=1-2q$.
- Term $k$ dies iff $1_T\in W_k^\perp$.
- Using $\Pr[y\in W^\perp]=\mathbb E_{w\in W}(-1)^{w\cdot y}$ and $\mathbb E(-1)^{w\cdot1_R}=\rho^{\lvert w\rvert}$:
$$P_k(q)\ =\ \frac1{\lvert W_k\rvert}\sum_{w\in W_k}(-1)^{\varphi_B(w)}\rho^{\lvert w\rvert}.$$
- As in Lemma 15.1$^\ast$, $\Pi_{\lvert x_T\rvert\text{ odd}}$ leaves the target $K_{T,T^c}$, of rank $\ge\tfrac m2-1$ for every proper $T$. Hence
$$r\ \ge\ \tfrac m2-1+\sum_kP_k(q)-o(1)\qquad\text{for every }q\in[0,\tfrac12].$$
- Endpoints: $q=\tfrac12$ gives Lemma 15.1$^\ast$ ($P_k=2^{-\delta_k}$). $q=0$ gives the $T=B$ kill, route 57's Prop 3.1 ($P_k=1$ for pure terms, $0$ for mixed).

## 19. The bias cannot price mixed correctors (Proved, as a statement about the method)

**Lemma 19.1.** Let $k$ be mixed.
- (a) If $W_k$ contains a vector of odd $B$-weight and Hamming weight $h$, then $P_k(q)\le\tfrac12(1-\rho^h)\le qh$.
- (b) For every $L$, $P_k(q)\le\#\{w\in W_k:\lvert w\rvert\le L\}/\lvert W_k\rvert+\rho^{L}$.

*Proof.*
- (a) Let $w_1$ be the vector. Pair $W_0=\ker\varphi_B$ with $W_1=W_0+w_1$. Then $\rho^{\lvert w+w_1\rvert}\ge\rho^{\lvert w\rvert+h}$, so
$$\lvert W\rvert P\le\sum_{W_0}\rho^{\lvert w\rvert}(1-\rho^h)\le\tfrac{\lvert W\rvert}2(1-\rho^h).$$
- (b) Split the sum at weight $L$. $\square$

**Consequence.** Consider a mixed corrector of intermediate dimension $\delta$, with $\log m\ll\delta\ll m$ and typical direction weight $\gg L$. By (b), its kill probability is $\le$ (fraction of low-weight directions) $+\rho^L$. A GHZ-like direction of small odd weight (a) makes it even smaller for small $q$.

The needed gain is only $cm/\log m$ over $\approx m/2$ correctors, i.e. an average kill probability $\approx2c/\log m$. By (a) this forces $q\gtrsim1/(h\log m)$. By (b) it then needs a $\gtrsim1/\log m$ fraction of each $W_k$ to have weight $O(\log m\log\log m)$, which intermediate-dimensional spaces need not have.

**So no product-biased parity kill supplies the missing cost.** The same holds for any mixture of such distributions, by linearity.

**The exact limit.** For *any* distribution on proper $T$,
$$\sum_kP_k\ \le\ \max_T\ K(T),\qquad K(T):=\#\{k:1_T\in W_k^\perp\},$$
so parity kills can prove at most $r\ge\tfrac m2-1+K^\ast$ with $K^\ast=\max_{T\ne\emptyset,[m]}K(T)$.
- **Near-tight means no common annihilator.** $r\le(\tfrac12+\epsilon)m$ forces $K^\ast\le\epsilon m+1$: every proper parity $1_T$ annihilates the spans of at most $\epsilon m+1$ terms.
- Equivalently, any $\epsilon m+2$ terms have joint span $\sum W_k$ of dimension $\ge m-1$ (since $1_{[m]}$ annihilates everything).
- **This is a clean structural constraint (Proved), but not a contradiction.** Random subspace families satisfy it, so a proof must combine it with the edge-covering constraints.

## 20. Reduction of the residual to a $W\otimes W$ slope (Proved implication)

The $q=0$ endpoint gives more than the count: for every proper $B$, $r\ge K(B)+\gamma(b,m-b)\ge\gamma(b,m-b)$. So:
- **(G2), proper huge block $B$:** $r\ge\gamma(b,m-b)$.
- **(GS$''$), bichromatic near-global sieve with colour classes $P_0,P_1$:** $r\ge\gamma(\lvert P_0\rvert,\lvert P_1\rvert)$, using $T=P_0$.

Both close if

> **Conjecture $\Gamma$.** $\gamma(a,m-a)\ge(\tfrac12+c/\log m)m-C$ for $cm/\log m\le a\le m/2$ (and for $\lvert P_0\rvert,\lvert P_1\rvert$ both $\ge cm/\log m$).

If one colour class is tiny ($<cm/\log m$), $\Gamma$ does not apply to it. That band needs a separate argument; route 57's monochromatic bound $r\ge b-4$ may extend to "almost monochromatic" pairs, but I did not check this.

**Is $\Gamma$ consistent?**
- Known values: $\gamma(3,3)=3$, $\gamma(3,4)=\gamma(4,4)=4$, $\gamma(3,6)\le5$ (route 25), $\gamma(6,6)\le9$, $\gamma(9,9)\le21$. At $m=9$ the target is $\approx5$, and $\gamma(3,6)\le5$ is consistent only if $\gamma(3,6)=5$. The conjecture needs the $-C$ slack at small $m$, i.e. it is asymptotic.
- $\gamma(a,b)\le\chi(D^{a+b}_2)$, so **$\Gamma$ is at least as strong as the target for $D$** at the split sizes. But the bipartite problem has no $\delta_0$, and its natural sieves are the bichromatic ones (route 25's level set $e_2(x_A)+e_2(x_B)$). I have not checked which other block structures survive there.
- The natural next move is to **run route 21's moves and window argument on $K_{a,m-a}$**. Its huge-block residual would again be bichromatic sieves. So $\Gamma$ and the $D$-target would have to be proved **jointly by induction**:
  - $D$ reduces to $\Gamma$ via §20;
  - $\Gamma$ reduces to smaller $D$'s and $\gamma$'s via faces.

  Whether that joint induction closes is exactly the question for routes 57, 64 and 66. I could not see a loss-free face split for $K_{a,b}$ either: zippers exist there too.

## Summary 5

- **Proved: weighted parity kill.** For $T=B\triangle R$ with $R$ $q$-biased, term $k$ dies with probability $P_k(q)=\mathbb E_{w\in W_k}(-1)^{w\cdot1_B}(1-2q)^{\lvert w\rvert}$, and $r\ge\tfrac m2-1+\sum_kP_k(q)$. It interpolates between route 57's $T=B$ kill ($q=0$) and my Lemma 15.1$^\ast$ ($q=\tfrac12$).
- **Proved: the bias cannot price mixed intermediate correctors (Lemma 19.1).**
  - A mixed term with an odd-$B$ direction of weight $h$ dies with probability $\le qh$.
  - Any term dies with probability $\le$ (fraction of low-weight directions) $+(1-2q)^L$.
  - More generally, every parity-kill argument is capped at $r\ge\tfrac m2-1+K^\ast$, where $K^\ast$ is the largest number of terms sharing a proper annihilating parity. Near-tightness forces $K^\ast\le\epsilon m+1$.
  - **So the optimal bias gives nothing beyond $\max(q=0,q=\tfrac12)$ for the residual.**
- **Proved structural fact:** in a decomposition with $r\le(\tfrac12+\epsilon)m$, any $\epsilon m+2$ terms jointly span a space of dimension $\ge m-1$. This is a strong "no common parity" constraint, but not a contradiction on its own.
- **Proved reduction:** $r\ge\gamma(b,m-b)$ for every proper split (and $\ge\gamma(\lvert P_0\rvert,\lvert P_1\rvert)$ for bichromatic sieves). So (G2) and bichromatic (GS$''$) both follow from **Conjecture $\Gamma$**: slope $\tfrac12+c/\log m$ for $\gamma(a,m-a)=\chi(W_a\otimes W_{m-a})$ at balanced-enough splits.
  - $\Gamma$ is consistent with all known values, is at least as strong as the $D$-target at those sizes, and is the natural object for a **joint** induction with $D$.
- **Recommendation for routes 57/64/66:** stop trying to price GHZ-like correctors by parity kills (capped, §19). Either:
  - (i) prove $\Gamma$ by running route 21's machinery on $K_{a,b}$, where the residual is again bichromatic sieves, and close a joint induction; or
  - (ii) find a non-parity cost for mixed intermediate correctors, which must use the edge-covering constraint together with the "no common annihilator" structure of §19.

---

# Part 6: a joint induction for $D^m_2$ and $K_{a,m-a}$? Where it is circular, and the thin band

## 21. A correction to Part 5 §20: Γ is not weaker than the target (Proved)

For every $t$, restricting to $\{\lvert x_T\rvert\text{ odd}\}$ with $\lvert T\rvert=t$ gives $\chi(D^m_2)\ge\gamma(t,m-t)$ (route 57 Prop 3.1 with no kills; the brief's reduction). So
$$\text{Γ at the balanced split }(\lfloor m/2\rfloor,\lceil m/2\rceil)\ \Longrightarrow\ \chi(D^m_2)\ge(\tfrac12+c/\log m)m-C\ \text{ for all decompositions}.$$
Part 5 §20 is therefore a correct implication, but **not** a reduction to a weaker statement. Γ at balanced splits already implies the Main Theorem outright, with no move analysis at all. (This is the brief's "the exponent of $\chi(D^n_2)$ equals that of $\gamma(m,m)$", now at the level of the $1/\log$ correction.) Γ is useful only if it is easier to *prove* than the $D$-target, and §22–23 show it is not: it is where the difficulty lives.

## 22. Route 21's machinery on $K_{a,b}+\gamma\delta_0$: what transfers (Proved)

Let $\Psi=\mathbf 1_{K_{a,b}}+\gamma\delta_0$ on $\mathbb F_2^{a+b}$ with sides $A,B$.
- **Moves.** Every move of 63 §2 uses only that the target is supported on $\Lambda_2\cup\{0\}$.
  - R1: restrict $x_i=0$.
  - R5 with $\lvert a\rvert\ge4$: after 3 restrictions the shift $x+a$ has weight $\ge3$, so it vanishes.
  - Weight-2 R5, cross kill and block double kill: shifts of weight 2 or 4 contribute only at $x=0$.

  So each move maps $K_{a,b}+\gamma\delta_0$ to $K_{a',b'}+\gamma'\delta_0$ with $a'+b'=a+b-j$, the same $(k,j)$ rates, and $\gamma$-drift $\le1$ per vertex. (For a weight-2 X-part inside one side there is no junk at all, since that pair is not an edge.) ✓
- **Structure.** (E), (L4.4), (Fact), (BC), Lemma 5.1 and (Fid) never used completeness of the graph. They transfer verbatim. ✓
- **Fidelity half of the window argument.** Steps 3–5 and 7 of Thm 4.2 transfer. With $N$ replaced by $ab$, an empty window gives $\lvert H\rvert\ge(ab/2)^2/(2.07\cdot\tfrac{225}{32}(ab+\lvert\gamma\rvert^2))$. This is route 66's Thm 4.1 ($r\ge s^2/350$ on the cross edges). ✓

## 23. What does not transfer: the structure step, and why (Proved)

Step 1 of Thm 4.2 forced all but $O(\epsilon m)$ terms to high dimension through **coverage slack**:
- for $D^m_2$, a classless term covers $\le m/2$ of $N=\binom m2$ edges, so classless-only decompositions need $r\ge m-1$ (slope 1);
- reaching slope $\tfrac12$ therefore forces pair-blocks, hence dimension.

For $K_{a,b}$ the same bound gives nothing. A term covers $\le c_k+\tfrac{a+b}2$ cross edges, with $c_k$ counting only classes that meet both sides, and a classless term covers a matching of $\le\min(a,b)$ cross edges. So classless-only decompositions need only
$$r\ \ge\ ab/\min(a,b)=\max(a,b)\ \ \le\ \ \tfrac{a+b}2+\tfrac{\lvert a-b\rvert}2 .$$
At the balanced split this is exactly the slope-$\tfrac12$ baseline. **There is zero coverage slack, so nothing forces high-dimensional terms, and no empty window can be guaranteed.** Everything in $K_{a,a}$ above slope $\tfrac12$ is junk cost: for example, a 1-factorisation into $a$ matchings would be optimal if matchings were flats, and they are not (three matching edges sum to a weight-6 point).

**So Γ's move-free residual is the pure junk-cost problem**, the same obstruction as (G1)/(G2) and routes 26/38. Running Γ and $D$ as one induction on $m$ is formally possible, since both target classes are closed under all moves. But the Γ-branch has **no** mechanism at its move-free stage. **Circularity:**
- $D$'s residual reduces to Γ (§20/§21);
- Γ's residual is the junk-cost problem, which is (G1)/(G2) again;
- Γ never calls back to $D$ (faces of $K_{a,b}$ are smaller $K$'s and stars, never cliques), but it has no base mechanism of its own.

**Conclusion:** the joint induction does not close, and switching to $K_{a,b}$ removes the coverage slack that made the $D$-side argument work. Route 21's unconditional progress comes precisely from $D$'s slope-1 coverage baseline, which $K_{a,b}$ lacks.

## 24. The thin band: small colour classes (Proved, using route 57)

Let $B$ be bichromatic with colour classes $P_0,P_1$. Route 57 Prop 2.1(iii) (Verified in Part 4 §17) gives $r\ge\max(\lvert P_0\rvert,\lvert P_1\rvert)-3$.
- **Near-global $B$ ($b\ge m-c_3m/\log m$) with a small class $\lvert P_{\rm small}\rvert\le(\tfrac12-c'/\log m)m$:** then $\max\lvert P_i\rvert\ge b-\lvert P_{\rm small}\rvert\ge(\tfrac12+c'/\log m-c_3/\log m)m$. So $r\ge(\tfrac12+c''/\log m)m-3$, which reaches the target for $c'>c_3+c$. ✓
- **Proper huge bichromatic $B$** with $\max\lvert P_i\rvert\ge(\tfrac12+c/\log m)m+3$: done the same way. ✓
- The same for monochromatic or single-carrier $B$ with $b\ge(\tfrac12+c/\log m)m+4$ (route 57 Cor 2.2, with my fix $b-4$). ✓

**What remains after the thin band:**
- (G1$'$) bichromatic near-global blocks whose two colour classes are both within $O(m/\log m)$ of $m/2$ (nearly balanced);
- (G2$'$) proper huge blocks with $c_1m/\log m<b<(\tfrac12+c/\log m)m+4$, and bichromatic blocks with both classes below $(\tfrac12+c/\log m)m$.

For (G1$'$), the $T=P_0$ kill gives exactly $r\ge\#\text{pure}+\gamma(\approx m/2,\approx m/2)$, which is Γ at the balanced split, i.e. the full problem (§21).

Note: route 63's Thm 6.1 (G1) is already refereed and covers near-global blocks by the slice + window argument. So (G1$'$) is closed there. The bichromatic balanced case is handled by its "Tightness (bichromatic case)" step. Only (G2$'$) remains, which is route 63's (SL$_\kappa$) in the middle range.

## Summary 6

- **Correction (Proved):** Conjecture Γ at the balanced split implies the Main Theorem outright ($\chi(D^m_2)\ge\gamma(\lfloor m/2\rfloor,\lceil m/2\rceil)$ by one restriction). So Part 5 §20 is not a reduction to a weaker statement. Γ is the whole problem in bipartite form.
- **Joint induction: formally possible, substantively circular (Proved).**
  - All moves, block-coherence, the two-term limit on large blocks, (Fact), (Fid) and the fidelity half of the window argument transfer to $K_{a,b}+\gamma\delta_0$. Route 66's Thm 4.1 is exactly that half.
  - The structure step does not transfer. For $K_{a,b}$, classless (matching) terms already reach the slope-$\tfrac12$ baseline $\max(a,b)$, so there is zero coverage slack and no forced high dimension. Γ's residual is pure junk cost, i.e. (G1)/(G2) again.
  - $D$'s unconditional progress comes precisely from its slope-1 coverage baseline, which $K_{a,b}$ lacks. **Switching to Γ loses the one lever that worked.**
- **Thin band (Proved, via route 57 Prop 2.1(iii)):** bichromatic blocks whose larger colour class has $\ge(\tfrac12+c/\log m)m+3$ vertices (in particular every near-global bichromatic block with a small class) already give the target.
- **Precise remaining gap (unchanged in substance):** route 63's (SL$_\kappa$) for proper huge blocks in the middle range, $c_1m/\log m<b<m-c_3m/\log m$, whose carriers are bichromatic with both classes $<(\tfrac12+c/\log m)m$, or monochromatic with $b<(\tfrac12+c/\log m)m+4$. My recommendation: attack it on the $D$ side (where coverage slack exists), not via Γ. A promising form: route 57's slice bound gives $\ge\max\lvert P_i\rvert-5$ outside terms at $B$; combine it with Thm 4.4's window argument applied to $[m]\setminus B$, where coverage slack is available because $B$'s outside terms are matchings on $K_B$.

---

# Part 7: bichromatic middle blocks

(Coordination: route 21 takes monochromatic and single-carrier middle blocks. `21-slope.md` has no Part VII yet; it currently ends at Summary 6.)

## 25. Referee of route 57 Parts 3–4 (the tools I build on) — Verified

- **Lemma 6.1 (sector identity).**
  - Even terms live in $S_{ee}\cup S_{oo}$, so $r=r_{oo}+\lvert\mathrm{pure}\rvert$.
  - $r_{oo}\ge\gamma(b,m-b)$ by restriction to the flat $\{\lvert x_B\rvert\text{ odd}\}$.
  - (d) follows from $f(b)+f(m-b)-\lvert O_F\rvert\le r_{ee}=\lvert\mathrm{pure}\rvert+\lvert\mathrm{mix}\rvert$. ✓
- **Prop 7.1.** Both points of a zipper, and its direction ($B$-weight 2), are even–even, so zippers are pure. This dissolves my Part 3 obstruction, and I accept the correction. ✓
- **Prop 7.2.** Verified, including (iii): a weight-2 cross direction $e_a+e_c$ ($a\in B$, $c\in O$) would put $c$ in the class $B$. ✓
- **Lemma 9.1 and Thm 10.1: Verified** (modulo the refereed steps of route 21 Thm 19.3):
  - the three counts: $\lvert\mathcal C_B\rvert\ge\tfrac{b-5}2$ or $b-5$; $\lvert\mathcal C_O\rvert\ge f(m-b)$; pure $\le\epsilon m+1$;
  - the near-tightness bounds $\lvert\mathcal C_B\rvert\le\tfrac b2+\delta m$ and $\lvert\mathcal C_O\rvert\le\tfrac{m-b}2+\delta m+3$;
  - the deficiency and coverage counts, giving few low terms;
  - the window among dimensions $<s/5$;
  - the fidelity finish.

  Scope: extra assumption (A) (no second huge block in $O$, and large blocks in $O$ of size $\le cm/\log^2m$); a triple-term bound $\le c''m/\log^2m$; gain only $1/\log^2m$.

## 26. A new general lemma: three-part sector count (Proved)

**Lemma 26.1.** Let $[m]=Q_1\sqcup Q_2\sqcup Q_3$ with all $q_i=\lvert Q_i\rvert\ge1$, and take any decomposition of $D^m_2+\gamma\delta_0$ into $r$ even terms.
- The parity patterns $(\lvert x_{Q_1}\rvert,\lvert x_{Q_2}\rvert,\lvert x_{Q_3}\rvert)\bmod2$ of even points form the Klein group $V=\{000,110,101,011\}$. Each **sector** (pattern class) is a flat.
- A term's support meets a set of sectors that is a coset of a subgroup of $V$. Let $\mu(t)\in\{0,1,2,3\}$ be the number of **odd** sectors ($110,101,011$) it meets.
- Then:
  - (a) $\sum_t\mu(t)\ \ge\ \gamma(q_1,q_2)+\gamma(q_1,q_3)+\gamma(q_2,q_3)\ \ge\ m-3$;
  - (b) $\mu(t)=3$ iff $t$ meets all four sectors, and a term meeting $000$ has $\mu\in\{0,1,3\}$;
  - (c) if $r\le(\tfrac12+\epsilon)m$, then $\#\{t:\mu(t)\le1\}\le n_4+2\epsilon m+3$, where $n_4=\#\{\mu=3\}$, and
$$n_4\ \ge\ \tfrac12\big(n_{000}-2\epsilon m-3\big),\qquad n_{000}:=\#\{t\text{ meeting }000\}\ \ge\ \max_i f(q_i).$$

*Proof.*
- (a) Restricting to the odd sector $\{ij\}$ (a flat: two parity conditions) leaves exactly the edges between $Q_i$ and $Q_j$, $K_{q_i,q_j}$, and kills $\delta_0$. So at least $\gamma(q_i,q_j)$ terms meet it. Sum over the three sectors and use $\gamma(a,b)\ge\tfrac{a+b}2-1$.
- (b) A coset containing $000$ is a subgroup $H$, and $\mu=\lvert H\rvert-1\in\{0,1,3\}$. A coset not containing $000$ has size 1 or 2 and consists of odd patterns.
- (c) $\sum_t(\mu-2)\ge m-3-2r\ge-2\epsilon m-3$, while $\sum_t(\mu-2)\le n_4-\#\{\mu\le1\}$. Terms meeting $000$ have $\mu\in\{0,1,3\}$, so $n_{000}\le n_4+\#\{\mu\le1\}\le2n_4+2\epsilon m+3$. The face $\{x_{[m]\setminus Q_i}=0\}$ lies in sector $000$ and carries $D^{q_i}_2+\gamma\delta_0$, which gives $n_{000}\ge f(q_i)$. $\square$

**Checks.**
- $D^6_2$ with $Q=\{12\},\{34\},\{56\}$: the two sieve terms (support $V_{\rm even}(6)$) meet all four sectors ($\mu=3$), and $\delta_{1^6}$ lies in $000$. So $\sum\mu=6\ge3$ ✓ and $n_4=2\ge(3-3)/2$ ✓.
- The lemma holds for every decomposition, not only residual ones.

**Moral (Proved).** **Near-tight decompositions are forced to mix across every tripartition.** At least $\tfrac12\max_if(q_i)-\epsilon m-O(1)\ge\tfrac m{12}-\epsilon m-O(1)$ terms meet all four parity sectors, and all but $n_4+2\epsilon m+3$ terms meet at least two odd sectors.

## 27. Consequences for bichromatic middle blocks

Apply Lemma 26.1 to $(P_0,P_1,O)$, where $B=P_0\sqcup P_1$ is a bichromatic huge block with both colour classes $<(\tfrac12+c/\log m)m$ and $O=[m]\setminus B$.

**27.1 Fully mixed terms are forced (Proved).** If $r\le(\tfrac12+\epsilon)m$, then
$$n_4\ \ge\ \tfrac12\big(\max(f(m-b),f(\lvert P_0\rvert),f(\lvert P_1\rvert))-2\epsilon m-3\big)\ \ge\ \tfrac m{12}-\epsilon m-O(1).$$
A fully mixed non-carrier has directions of all three patterns:
- $110$ ($P_0$–$P_1$ odd–odd): weight $\ge4$, since a weight-2 one would make it a carrier of $B$;
- $101$ and $011$ ($B$–$O$ odd–odd): weight $\ge4$ by block-coherence (route 57 Prop 7.2(iii)).

**So in the bichromatic middle range a near-tight decomposition has $\Theta(m)$ fully mixed terms, all of whose cross-part directions have weight $\ge4$.**

**27.2 Consequence for route 57's Thm 10.1.**
- Route 57's *triple terms* (meeting the $B$-slice $F_T$, the $O$-face $F'$ and $S_{oo}$) are not the same as my fully mixed terms. My terms need not meet $F_T$ or $F'$, only the four sectors.
- But 27.1 shows the hypothesis "few mixed terms" is the wrong kind of hypothesis. **Mixing across the colour split is forced at linear scale in every near-tight bichromatic configuration.**
- Whether route 57's triple terms specifically can be few remains open. I expect a counterexample to Thm 10.1's conclusion to have them, since fully mixed terms that also meet $000$ at a face point are exactly its triple terms.

**27.3 What the counts give together (Proved).** Put $p_i=\lvert P_i\rvert$ and $o=m-b$. In a near-tight bichromatic middle configuration:
- $r_{110}\ge\gamma(p_0,p_1)\ge\tfrac b2-1$, $r_{101}\ge\tfrac{p_0+o}2-1$, $r_{011}\ge\tfrac{p_1+o}2-1$;
- all but $n_4+2\epsilon m+3$ terms meet exactly two odd sectors or all four;
- the carriers (2 terms) supply only 2 of the $\ge b/2-1$ terms needed on $110$. So $\ge b/2-3$ non-carriers meet $110$: these are the $B$-junk correctors. All but at most $n_4+2\epsilon m+3$ terms in total have $\mu\ge2$, so these correctors, up to that many exceptions, also meet a second odd sector (101 or 011) or are fully mixed.

**In words: in a counterexample, the $B$-correctors (up to $n_4+O(\epsilon m)$ exceptions) also serve the cross edges $B\times O$ through a weight-$\ge4$ odd–odd direction, and $\Theta(m)$ terms serve all three cross families at once.**

## 28. The last configuration, described precisely

Combining route 57 Prop 7.2, route 57 Thm 10.1, route 21 Thm 19.3 and §26–27: if $\chi(D^n_2)\ge(\tfrac12+c/\log n)n-O(\log n)$ fails, then at some stage of the induction there is a move-free, block-coherent decomposition of $D^m_2+\gamma\delta_0$ ($\lvert\gamma\rvert\le m$) with $r\le(\tfrac12+\epsilon)m$ and $\epsilon=\Theta(1/\log m)$, such that:
1. it has a huge block $B$ with $c_1m/\log m<b<m-c_3m/\log m$, carried by a bichromatic sieve pair with colour classes $P_0,P_1$, both $<(\tfrac12+c/\log m)m$ (the other cases are route 21's or covered by the thin band, Part 6 §24);
2. $\le\epsilon m+1$ terms are pure for $B\mid O$ (route 57 Lemma 6.1);
3. $\ge\tfrac m{12}-\epsilon m-O(1)$ terms meet all four $(P_0,P_1,O)$-parity sectors, with all cross-part directions of weight $\ge4$ (§27);
4. all but $O(\epsilon m)$ further terms meet exactly two odd sectors (§26);
5. $\ge\tfrac b2-3$ non-carrier $B$-correctors (on $110$) coexist with the fidelity-free regime: the dimension profile has no empty window of width $2\log_2r+6$ below $s/5$, since otherwise route 57 Thm 10.1 steps 4–5 or route 66's Thm 4.1 finish.

The last condition is what makes it "the last configuration". The other four are forced by counting and cannot be excluded by counting alone. Excluding it needs a *value* argument, as route 57 §11 says: a fully mixed term's traces on the four sectors are linked by the stabilizer shift formula through its weight-$\ge4$ cross directions. On sector $110$ it must reproduce the carriers' junk values, and on $101/011$ it must fit $W\otimes W$ targets.

## Summary 7

- **Route 57 Parts 3–4: Verified.** This includes the sector identity, Prop 7.1 (zippers are pure and paid for, which corrects my Part 3 obstruction), Prop 7.2, and Thm 10.1. Thm 10.1 is valid under its stated hypotheses: assumption (A), a triple-term bound, and gain $1/\log^2m$.
- **New, Proved: three-part sector count (Lemma 26.1).** For every tripartition and every decomposition, $\sum_t\mu(t)\ge m-3$ over the three odd sectors. Near-tightness then forces $n_4\ge\tfrac12\max_if(q_i)-\epsilon m-O(1)$ terms meeting all four sectors, and all but $n_4+O(\epsilon m)$ terms meet $\ge2$ odd sectors. So **near-tight decompositions must mix across every tripartition, at linear scale.**
- **Bichromatic middle blocks (Proved consequences).** With $(P_0,P_1,O)$:
  - $\Theta(m)$ fully mixed terms are forced, with cross directions of weight $\ge4$ (never 2, by block-coherence and non-carrier status);
  - almost every $B$-corrector must also serve $B\times O$.
  - So hypotheses of the form "few mixed/triple terms" cannot hold in near-tight bichromatic configurations. The remaining proof must price mixed terms by **values**, not counts.
- **The last configuration is now fully specified (§28):** bichromatic middle-size sieve, almost no pure terms, $\ge m/12$ fully mixed terms, two-sector terms otherwise, and a gapless dimension profile below $s/5$. Everything except the gaplessness is forced by counting. A proof must show that the shift formula linking a fully mixed term's sector traces is incompatible with reproducing the sieve's junk on $110$ while fitting $W\otimes W$ on $101/011$.

---

# Part 8: the value argument for fully mixed terms

(`57-sieve-blocks.md` has no Part 5 yet; it ends at Summary 4. No duplication so far.)

## 29. Shift structure of a fully mixed term (Proved)

Let $t\propto i^{\phi}\mathbf 1_{p+U}$ be fully mixed for $(P_0,P_1,O)$, and let $\pi:U\to V$ send a direction to its parity pattern. Fully mixed means $\pi$ is onto $V$ (order 4), so $U_{000}:=\ker\pi$ has dimension $d-2$.
- **(a) Traces.** The four sector traces are $A_\sigma=p_\sigma+U_{000}$: parallel cosets of one $(d-2)$-dimensional space, all of the same size.
- **(b) Shift formula.** For $v\in U$ with $\pi(v)=\sigma$, the stabilizer $X^vZ^{b(v)}$ gives
$$t(x+v)=\lambda_v(-1)^{b(v)\cdot x}\,t(x)\qquad(x\in A_{000}),\quad\lvert\lambda_v\rvert=1 .$$
  So all four traces are determined by the $000$-trace, up to a unit constant and a $\pm1$ character per sector. The characters for $110,101,011$ multiply to a character on $U_{000}$ (cocycle), because $v_{110}+v_{101}+v_{011}\in U_{000}$.
- **(c) Weights.** Directions of patterns $110$, $101$, $011$ have weight $\ge4$ for non-carriers (§27.1).

## 30. No single-term obstruction exists (Proved)

**Proposition 30.1.** For every choice of four points $a_\sigma$, one in each sector, with $a_{000}+a_{110}+a_{101}+a_{011}=0$ (a 2-flat), and every prescribed values $w_\sigma\in\{\pm1\}$, there is a stabilizer state on $\{a_\sigma\}$ taking these values up to a common scalar.

*Proof.* Any $\pm1$ pattern on a 2-flat is $(-1)^{c+\alpha\lambda+\beta\mu+\delta\lambda\mu}$ in affine coordinates. $\square$

So a single fully mixed term can locally match any sign pattern. It can put one point on a junk point of $110$ with the value needed to cancel the carriers, one on a $P_0$–$O$ edge in $101$ with value $+1$, and so on. Choosing $a_{110}$ = a weight-6 junk point in $B$ and $a_{101}=e_u+e_c$ forces $a_{011}+a_{000}=a_{110}+a_{101}$ ($B$-weight 7). This is realisable by points of the right patterns. **So the value argument cannot be per-term.** The stabilizer shift formula constrains a term only relative to its own other sectors. The targets on each sector are met by *sums* of many terms.

The per-term reading "the carriers' rigid junk, translated by $v$, cannot match the $W\otimes W$ pattern" has no content for a single corrector, because no single corrector carries the carriers' junk. The junk is split among $\ge b/2-3$ correctors (§27.3).

## 31. What a global value argument must use (Proved facts, Sketch strategy)

**31.1 Common-direction families are what the shift formula can exploit (Proved).** Let $\mathcal F_v$ be the terms whose direction space contains a fixed cross direction $v$ with $\pi(v)=101$. On the union of their supports, $X^v$ acts on each by a character (29(b)). If the characters and constants agreed, $\sum_{\mathcal F_v}c_ts_t$ would be $X^v$-covariant, and the sector-$000$ and sector-$101$ equations would be linked. But:
- if two terms of $\mathcal F_v$ have **equal** signs on some stabilizer $X^vZ^b$ in both groups, that is an R5 move (two terms sharing a stabilizer with $X$-part of weight $\ge4$). Move-freeness forbids it;
- so within $\mathcal F_v$, every two terms that share a full stabilizer $X^vZ^b$ carry **opposite** signs, and any single Pauli stabilizes at most 2 terms (one per sign).

**So move-freeness makes common-direction families anti-coherent.** No two terms move together under any single Pauli with $X$-part $v$. This is the precise reason no global shift identity is available: the natural covariance is broken by the move-free condition itself.

**31.2 Low-dimensional fully mixed terms are few (Proved).** A fully mixed term has $\delta=\dim(U+\langle p\rangle)\ge2$. By Lemma 15.1$^\ast$, if $r\le(\tfrac12+\epsilon)m$ then at most $2^{D+1}(\epsilon m+1)$ terms have $\delta\le D$. With $n_4\ge\tfrac m{12}-\epsilon m-O(1)$ and $\epsilon=c/\log m$:
$$\#\{\text{fully mixed},\ \delta\ge\log_2\log m-\log_2(48c)\}\ \ge\ \tfrac m{24}.$$
So the last configuration has $\ge m/24$ fully mixed terms of dimension $\gtrsim\log\log m$. Each of their sector traces then has dimension $\ge\log\log m-O(1)$.

**31.3 The dimension gap between the Fact and what is forced.** The Fact makes terms of dimension $>D_0=2\log_2(2r)$ far from everything. Fully mixed terms are forced only to dimension $\gtrsim\log\log m$. If they were forced above $D_0$, then:
- the $\ge m/24$ fully mixed terms would be Gershgorin-well-conditioned;
- a mass/fidelity argument on the cross sectors (route 66's Thm 4.1 form, with target $K_{P_0,O}\cup K_{P_1,O}$, $\approx b(m-b)$ edges) would need them to carry $\Omega(b(m-b))$ edges with $\gg m$ terms.

**So the precise missing statement is a dimension lift:**

> **(DL)** In the last configuration, all but $O(m/\log m)$ fully mixed terms have dimension $>2\log_2(2r)$.

With (DL), the fully mixed terms (at least $m/24$) plus the near-tight families would give an empty window below $s/5$, and route 57 Thm 10.1 steps 4–5 would finish.

**31.4 Why (DL) is plausible but not provable by counting.**
- Lemma 26.1 and Lemma 15.1$^\ast$ are both parity counts. They see a term only through $\delta$ or through its sector coset, and they bound low-$\delta$ terms only down to $\log(1/\epsilon)=\log\log m$ (the random kill loses a factor $2^{\delta}$).
- To reach $\delta\approx2\log r$ one needs a *coverage* statement per term: e.g. each fully mixed term covering $\gtrsim m/\mathrm{polylog}$ edges of some sector would force $\delta\ge\log_2(\text{coverage})$ (a flat with $k$ edge points in a matching has dimension $\ge\log_2k$).
- Coverage per term is exactly what near-tightness forced in route 21 Thm 19.3 step 1 and route 57 Thm 10.1 steps 2–3. There it worked because each family had a *per-sector* tight count. Here the sector counts ($\ge m-3$ total over the three odd sectors) are tight only on average, $\sum\mu\approx2r$, not per term.

## Summary 8

- **No per-term value obstruction exists (Prop 30.1, Proved).** Any sign pattern on a 2-flat with one point per sector is a stabilizer state. So a single fully mixed term can cancel a junk point on $110$ and cover a $P_0$–$O$ edge on $101$ with the right values. The carriers' rigid junk is split among $\ge b/2-3$ correctors, so "the translate of the junk cannot match $W\otimes W$" has no per-term meaning. **The value argument must be global.**
- **Shift structure (§29, Proved):** a fully mixed term's four sector traces are parallel cosets of one $(d-2)$-dimensional space, related by the shift formula with one character per sector (cocycle-linked).
- **Move-freeness kills global covariance (§31.1, Proved).** Two terms sharing a stabilizer $X^vZ^b$ with equal sign would be an R5 move. So common-direction families are sign-anti-coherent, and no Pauli with $X$-part $v$ moves more than one term per sign. The natural global shift identity is exactly what the move-free condition destroys.
- **Low-dimensional fully mixed terms are few (§31.2, Proved):** at least $m/24$ of them have dimension $\gtrsim\log\log m$.
- **Precise missing statement (DL):** in the last configuration, all but $O(m/\log m)$ fully mixed terms have dimension $>2\log_2(2r)$. It would finish the bichromatic middle range via the Fact, the window and fidelity. Parity counts reach only $\log\log m$; the lift to $2\log r$ needs a per-term coverage bound, which the sector counts give only on average.
- **For route 57's Part 5:** I suggest aiming at (DL), or at a per-term coverage bound for fully mixed or triple terms, rather than at a local value incompatibility. Prop 30.1 shows the latter is false for single terms.

---

# Part 9: coverage instead of parity

## 32. A coverage gain for all middle blocks with $h\le m/2-Cm/\log m$ (Proved)

Setting: a move-free (hence block-coherent) decomposition of $\psi_{m,\gamma}$. Put $s_1:=m/\log_2^2m$ and call a block **big** if its size is $\ge s_1$. Let $H$ be the union of the big blocks, $h=\lvert H\rvert$, and $o=m-h$.

**Theorem 32.1.**
$$r\ \ge\ \frac{m(m-1)-h(h-1)-8ms_1}{2m-h}\ =\ \frac m2+\frac{h(m-2h)}{2(2m-h)}-O\Big(\frac m{\log^2m}\Big).$$

*Proof.* Every edge lies in some support, so $N\le\sum_te_t$. Bound $e_t$ with the charges of Lemma 4.1 (63 §4): 2 per active pair-block, $\tfrac12$ per singleton, and the extra $x$ for active large blocks.
- **Pair-blocks lie outside $H$** (blocks are disjoint, and a pair is not big). So every term has $c_t\le o/2$, and its pieces made only of small parts and singletons contribute $\le c_t+\tfrac m2\le\tfrac{m+o}2$.
- **Active small large blocks** (size $3..s_1$) add $x_t$ with $\sum_tx_t\le2s_1m$, since each is active in $\le2$ terms by Lemma 5.1.
- **Big blocks.** Only their $\le2$ carriers each (Lemma 5.1) have them as parts. The edges carriers cover through big parts are:
  - within big classes, or between two big parts: all inside $H$, at most $\binom h2$ as a set;
  - pieces $A\times P$ with $A$ big and $P$ small: $\le\lvert A\rvert s_1$ per carrier, hence $\le2hs_1$ summed over big blocks.
- **Total:** $N\le\binom h2+2hs_1+r\tfrac{m+o}2+2s_1m$. Rearranging gives the bound. The identity $m(m-1)-h(h-1)=o(m+h-1)$ and $\tfrac{o(m+h)}{2m-h}-\tfrac m2=\tfrac{h(m-2h)}{2(2m-h)}$ give the second form. $\square$

**Checks.** $D^6_2$ ($h=6$): the gain is negative, so no claim. ✓ Graphs with no big block: gain $0$, the known slope $\tfrac12$. ✓

**Corollary 32.2 (Proved).** Suppose a move-free decomposition has a huge block ($b>c_1m/\log m$, so $h\ge b$) and total big size $h\le m/2-Cm/\log m$. Then
$$r\ \ge\ \tfrac m2+\min\big(\tfrac{c_1}4,\tfrac C3\big)\tfrac m{\log m}-O\big(\tfrac m{\log^2m}\big).$$
*Proof.* $G(h)=h(m-2h)/(2(2m-h))$ is positive and concave on $[0,m/2]$. Its values at the endpoints of $[c_1m/\log m,\ m/2-Cm/\log m]$ are $\approx\tfrac{c_1}4\tfrac m{\log m}$ and $\approx\tfrac C3\tfrac m{\log m}$. $\square$

**This closes (G2) for every middle block whenever the big blocks occupy at most $m/2-Cm/\log m$ vertices.** It covers monochromatic, bichromatic and single-carrier blocks alike, and it needs neither route 57's assumption (A) nor any triple-term bound. It uses no parity, only coverage per term. **The reason:** big blocks are carried by $\le2$ terms each, so only those few terms can cover edges inside $H$ densely. Every other term covers $\le\tfrac{m+o}2<m$ edges, and when $H$ is small the outside edges alone need more than $m/2$ terms.

## 33. What remains, and a partial (DL) in the balanced band

**33.1 The remaining range.** After Thm 6.1 (near-global) and Cor 32.2, a counterexample stage has:
- a huge block with $b<m-c_3m/\log m$;
- big blocks covering $h\ge m/2-Cm/\log m$ vertices.

So the **big blocks cover about half or more of the vertices, and none is near-global.**

**33.2 Per-term tightness in the balanced band (Proved).** Suppose $r\le(\tfrac12+\epsilon)m$, and let the **deficiency** of term $t$ be $\tfrac{m+o}2-e_t'$, where $e_t'$ counts only its edges outside $H$ (edges touching $O$). The proof of 32.1 gives a total deficiency
$$\le\ \tfrac12h\big(h-\tfrac m2\big)+\epsilon m^2+O(m^2/\log^2m).$$
In the balanced band $\lvert h-\tfrac m2\rvert\le C'm/\log m$ this is $O(m^2/\log m)$. So all but $O(m/\log m)$ terms cover $\ge\tfrac{m+o}4\ge\tfrac m4$ edges touching $O$. Since $e(d)=\binom{d+1}2$, **these terms have dimension $\ge\sqrt{m/2}\gg2\log_2(2r)$**.

**So (DL) holds in the balanced band:** all but $O(m/\log m)$ terms, fully mixed or not, have dimension $>D_0$ and are far from everything (the Fact). **Proved.**

**33.3 Correction to Part 8 §31.3.** There I said (DL) would let the window argument finish. That is too quick. The window-and-fidelity argument needs an empty window of width $g=2\log_2r+6$ **below the dimension floor** of the forced-high terms, and the number of windows is about $\text{floor}/g$.
- In route 21/57's settings the floor was linear ($m/5$ or $s/5$), giving $\approx m/\log m$ windows against $O(\epsilon m)$ low terms.
- Here the floor is only $\sqrt{m/2}$, giving $\approx\sqrt m/\log m$ windows against $O(m/\log m)$ low terms, so there is **no guaranteed empty window**.
- Route 23's mass form (Thm 7.4) has the same problem. The $O(m/\log m)$ low and middle terms can carry mass $\Theta(1)$ each on one another's supports.

The correct form of the missing statement is therefore a **linear floor**:

> **(DL$'$)** In the remaining range, for some constant $\eta>0$, all but at most $\kappa\,\eta m/\log m$ terms have dimension $\ge\eta m$, with $\kappa$ below the window-count constant.

Equivalently, find a coverage statement forcing $c_t$ (active pair-blocks), not just $e_t$, to be linear.

**33.4 Why the floor is only $\sqrt m$, and when it can be linear (Sketch).** Coverage $e_t'\ge m/4$ forces $d_t\ge\sqrt{m/2}$ via $e(d)$. It forces $c_t\ge e_t'-\tfrac m2-x_t$ only when $e_t'>m/2$, i.e. only if outside edges per term must exceed $m/2$. In the band this happens iff $o$ is large: the per-term cap is $(m+o)/2$, and tightness needs $e_t'\approx(m+o)/2>m/2$ when $o>0$. Precisely, near-tightness gives $e_t'\ge\tfrac{m+o}2-\Delta_t$ with $\sum\Delta_t$ small. Then $c_t\ge\tfrac o2-\Delta_t-x_t$. For $o\ge\eta m$ this is a **linear floor** $\eta m/2$ for all but $O(m/\log m)$ terms, and the window argument (≈ $\eta m/(2g)$ windows against $O(m/\log m)$ low terms, which suffices for a small constant in the $O(\cdot)$) then finishes with route 57 Thm 10.1 steps 4–5.

**Constants.** In the band, the total positive deficiency is $\le\tfrac12h(h-\tfrac m2)_++\tfrac\epsilon2m(2m-h)+O(m^2/\log^2m)$ (the carriers' excess pieces are the $O(ms_1)$ term). Also $\sum x_t\le2m^2/\log^2m$. So the terms with $\Delta_t\ge o/4$ or $x_t\ge o/8$ number $\le(2C'+8c+o(1))\,m/\log m$ (natural log). All other terms have $c_t\ge o/8\approx m/16$, hence dimension $\ge m/16$. The windows below $m/16$ number $\approx m\ln2/(32\ln m)$. So an empty window exists once $2C'+8c<\ln2/32$. The upper band edge $C'$ must be small, but the lower side needs no constraint ($h<m/2$ makes the first term negative). **Proved, modulo re-running route 57 Thm 10.1 steps 4–5 (window, Gershgorin, mass, fidelity) with floor $m/16$.**

**33.5 What is left after §32–33.** A counterexample stage has big blocks with total size $h\ge m/2+C'm/\log m$. Then the deficiency bound $\tfrac12h(h-\tfrac m2)$ is $\Theta(m^2/\log m)$ or more, and per-term tightness fails. At the same time no block is near-global, so there are at least two big blocks, or one block $B$ with $m/2<b<m-c_3m/\log m$. This is the **"majority-sieve" regime**: sieve-carried blocks cover a majority of the vertices, and their $\le2$ carriers each cover $\Theta(m^2)$ edges.

## Summary 9

- **New, Proved (Thm 32.1, coverage gain):** every move-free decomposition satisfies
$$r\ \ge\ \frac m2+\frac{h(m-2h)}{2(2m-h)}-O\Big(\frac m{\log^2m}\Big),$$
  where $h$ is the total size of blocks of size $\ge m/\log^2m$. Big blocks have $\le2$ carriers, and every other term covers $\le(m+o)/2$ edges.
- **Cor 32.2:** middle blocks with $h\le m/2-Cm/\log m$ are **closed**, for monochromatic, bichromatic and single-carrier blocks alike, without assumption (A) and without any triple-term bound.
- **Balanced band ($h=m/2\pm O(m/\log m)$), Proved modulo re-running route 57 Thm 10.1 steps 4–5:**
  - per-term tightness forces all but $O(m/\log m)$ terms to have $\ge o/8$ active pair-blocks, hence dimension $\ge m/16$ (a linear floor), for a small enough upper band edge $C'$;
  - (DL) holds there, and the window-plus-fidelity finish applies.
- **Correction to §31.3:** (DL) as stated (dimension $>2\log r$) is not enough. The window argument needs a **linear** dimension floor. §33.2's $e(d)$ route gives only $\sqrt m$; the pair-block route (§33.4) gives a linear floor.
- **What remains: the majority-sieve regime.** Big (sieve-carried) blocks cover $h\ge m/2+C'm/\log m$ vertices, and none is near-global.

---

# Part 10: the majority-sieve regime with thick products

**Inputs.**
- Route 57 Thm 16.4: no thick product, done (slack identity, Lemma 16.2).
- Route 57 Thm 17.1: the residual is (R1)–(R3).
- The coordinator reports that route 21 Part VIII closes any block of size $\approx m/2$.

So the configuration left is:
- thick products $A\times A'$ joining blocks of size $<(\tfrac12-\eta)m$;
- large blocks covering $S\ge\tfrac12+\Omega(1/\log m)$ of the vertices;
- every block in a thick product single-carried on its region.

The model is the split two-block sieve with $a,a'\approx0.45m$.

## 34. The slack identity with thick products (Proved)

Let $\mathcal P$ be the set of thick product pieces $A_i\times A_j$. There are $O(\log m)$ of them, since each block has $\le2$ active terms and there are $\le\log m/c_1$ blocks of size $>c_1m/\log m$. Put $\pi:=\tfrac2{m^2}\sum_{\mathcal P}a_ia_j$. Let $V_{ij}$ be the product edges at which the terms active on the product give a value $\ne1$. Re-running route 57 Lemma 16.2 with the product edges treated like block-internal edges (covered by their carriers, except on $V_{ij}$):

**Lemma 34.1.** If $r\le(\tfrac12+\epsilon)m$, then
$$\sum_k\sigma_k\ \le\ \frac{\big(2Q+2\pi-S\big)m^2}4-\sum_i\lvert V_i\rvert-\sum_{\mathcal P}\lvert V_{ij}\rvert+\epsilon m^2+O(m\log m).$$

*Proof.* As in 57 Lemma 16.2. $\lvert E^{\ast\ast}\rvert\ge N-\sum\binom{b_i}2-\sum_{\mathcal P}a_ia_j+\sum\lvert V\rvert$, and the product carriers ($O(\log m)$ terms) are charged separately, at $\le m$ non-product edges each. $\square$

**In the residual (R1), $2Q+2\pi-S\ge c_0/\log m$.** In the model it is a **constant**: $a=a'=0.45m$ gives $S=0.9$, $Q=0.405$, $\pi=0.405$, and $2Q+2\pi-S=0.72$. Single-carried regions have $V_i=\emptyset$ (the single carrier has unit modulus on its internal edges). If the product is exact, $V_{ij}=\emptyset$ too. So **the global slack is $\approx0.18m^2$**. Tightness, i.e. few under-used terms, is not forced.

**Answer to the coordinator's first question: no.** After removing the $O(\log m)$ product carriers, the slack identity has a **positive $\Theta(m^2)$ right-hand side**. The thick products supply $\Theta(m^2)$ edges for free, which is exactly the coverage the non-carriers would otherwise have to provide at slope $\tfrac12$. So the slack identity gives no linear dimension floor. My Thm 32.1 gives nothing either ($h>m/2$ makes its gain negative).

## 35. Per-block slice tightness: linear slack (Proved)

Each block $A$ of a thick product is single-carried on $R_A$ (57 Thm 17.1 (R2)). So all $\binom{a-4}2$ slice edges on $F_T\subseteq R_A$ must be covered by correctors, each covering a matching of $\le\tfrac{a-4}2$.

**Lemma 35.1.** With $r\le(\tfrac12+\epsilon)m$, the correctors $j$ of $A$ satisfy
$$\sum_j\Big(\tfrac{a-4}2-\mathrm{cov}^A_j\Big)\ \le\ \tfrac{a-4}2\,(r-a+5).$$
So at most $2(r-a+5)$ correctors have $\mathrm{cov}^A_j<\tfrac{a-4}4$.

*Proof.* There are $\le r$ correctors, and they must cover $\binom{a-4}2$ edges. $\square$

**Since $a<(\tfrac12-\eta)m$, the slack $r-a\ge\eta m$ is linear.** So up to $2\eta m$ correctors may be under-used on each slice. For two blocks this allows $\Theta(m)$ low-dimensional terms, whereas the window argument needs $O(m/\log m)$.

**Joint slice count (Proved).** At least $a+a'-r-O(1)$ terms correct both slices. Terms near-perfect on both slices have dimension $\ge\tfrac a4+\tfrac{a'}4-O(1)$, by additivity (57 §12.3). Their number is
$$\ \ge\ (a+a'-r)-2(r-a)-2(r-a')-O(1)\ =\ 3(a+a')-5r-O(1),$$
which is positive only if $a+a'>\tfrac53r\approx\tfrac56m$. **So even the double-duty structure is forced only when the product blocks cover more than $5/6$ of the vertices**, and even then the low terms number $\Theta(m)$.

## 36. What fails, precisely

In the thick-product residual every available count is tight only up to **linear** slack:
- **(F1) Global coverage slack:** $\tfrac14(2Q+2\pi-S)m^2$, which is $\Theta(m^2)$ in the model. Thick products cover $\Theta(m^2)$ edges with $O(1)$ terms.
- **(F2) Slice slack per block:** $\tfrac a2(r-a)=\Theta(m^2)$, because product blocks have size $<(\tfrac12-\eta)m$.
- **(F3) Sector counts** (Lemma 26.1 for $(A,A',O)$): $\sum\mu\ge m-3$ against $2r\approx m$. This is tight on average only; it forces $\Theta(m)$ fully mixed terms but no dimension.

The window argument needs the number of terms below a **linear** dimension floor to be $O(m/\log m)$. All three slacks allow $\Theta(m)$. **So coverage cannot finish the thick-product residual.** The finish needs a genuinely new lower-bound input that sees *junk cost*. The precise candidate is route 64's Conj 13.2 (joint face-junk rank): the $A$-slice, $A'$-slice and $(A,A')$-sector corrector families, each of size $\approx a$, $a'$, $\max(a,a')$, cannot mostly coincide.

**A quantitative form of what is needed (the threshold is exact).** In the model, suppose the correctors shared by the two slices number at most $(1-\theta)a'$ ($a'\le a$). Then $\lvert\mathcal C_A\cup\mathcal C_{A'}\rvert\ge a+a'-(1-\theta)a'-O(1)=a+\theta a'-O(1)$. This reaches $(\tfrac12+c/\log m)m$ iff $\theta\ge\big((\tfrac12+c/\log m)m-a\big)/a'$. With $a,a'<(\tfrac12-\eta)m$ this needs $\theta\ge\eta m/a'>2\eta/(1-2\eta)$, **a constant**. This is why the problem is not a $1/\log$ perturbation: it needs a constant-fraction no-sharing statement.

## Summary 10

- **Answer: no.** After removing the $O(\log m)$ thick-product carriers, the slack identity (route 57 Lemma 16.2, extended with product edges as Lemma 34.1) has right-hand side $\tfrac14(2Q+2\pi-S)m^2$. In the residual this is $\ge c_0m^2/(4\log m)$, and in the split two-block model it is $\approx0.18m^2$. The thick products supply $\Theta(m^2)$ edges with $O(1)$ terms, so the non-carriers are not forced to be tight, and no linear dimension floor follows. Thm 32.1's gain is negative here ($h>m/2$).
- **Per-block slice tightness has linear slack (Lemma 35.1, Proved).** Since product blocks have size $<(\tfrac12-\eta)m$, up to $2(r-a)\ge2\eta m$ correctors per slice may be under-used. Double-duty (near-perfect on both slices, hence dimension $\ge(a+a')/4$) is forced only when $a+a'>5m/6$, and even then $\Theta(m)$ terms stay low.
- **Precisely what fails:** the global coverage slack, the slice slack and the sector counts are all tight only up to **linear** error. The window-and-fidelity finish needs $O(m/\log m)$ terms below a linear floor.
- **What is needed:** a constant-fraction no-sharing statement, route 64's Conj 13.2. In the model, the correctors shared between the $A$- and $A'$-slices must be at most $(1-\theta)\min(a,a')$ with $\theta\ge2\eta/(1-2\eta)$, a constant. This is a junk-cost statement, the sieve self-similarity again. It is not reachable by coverage, parity kills (Part 5) or per-term values (Prop 30.1).
- **Overall status of Target T after routes 21/56/57/64:** proved for every move-free configuration except the thick-product residual of 57 Thm 17.1, where it is equivalent in difficulty to a joint junk-rank superadditivity. Coverage slack vanishes there, because the few carriers cover $\Theta(m^2)$ edges each. That is where the remaining difficulty is, with a clear quantitative boundary.
