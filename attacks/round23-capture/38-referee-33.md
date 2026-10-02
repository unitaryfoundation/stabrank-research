# Route 38: referee of 33-c1star.md

**Status (2026-09-27): DONE; see Hand-back.** No counterexample to any displayed inequality. Lemmas 2.1, 2.2, 2.4, Lemma 3.1, Cor 3.2, Lemma 5.1, Cor 5.2, Prop 5.3, Props 1.2 and 1.3: **Correct**. Lemma 2.3: **Correct after a typo fix** (the weight $\theta$). Lemma 4.1(3), Thm 4.2 and Cor 4.3: **Correct after a fix**: one dimension can occur twice per anchor, which changes the constant only. Thm 5.4: **Correct after a fix**: the proof must cite 28 Lemma 2.1, not Lemma 2.2, because the "covered remainder" is not empty. **Wrong comparative claims:**
- "Lemma 2.2 is strictly stronger than 28 Lemma 2.1" is false. It is more general in scope but never better inside 28's domain.
- "Lemma 2.2 is strictly better than iterated peeling" is false. Lemma 2.2 is idempotent and cannot iterate.
- "Lossless" should read "condition-free". Example 1.1 itself shows that splitting can turn an unconditionally closed configuration into an open hub cell.

Verdict scale: Correct / Correct after fixes / Gap / Wrong. Notation is 33's: $N=\binom nk$, $u=D^n_k$, $F^\sharp_j=D(m_j)^22^{-m_j}/N$, $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$. Sources read: 00-brief, REPORT (top), 28 (all), 32 (all), 04 (all), 06 (all).

## (1) Section 2: splitting and peeling

### Lemma 2.1 (set splitting). Verdict: Correct
- Each $\tau_j=\sum_\alpha\mathbf 1_{S_\alpha}\tau_j$, so $V\subseteq\bigoplus_\alpha\mathbf 1_{S_\alpha}V$.
- The summands lie in $L^2(S_\alpha)$ with the $S_\alpha$ disjoint, so they are mutually orthogonal.
- Capture is monotone under inclusion, and additive on orthogonal sums because $P_{\oplus W_\alpha}=\sum P_{W_\alpha}$.
- This is 04 Lemma 5.1 with arbitrary sets.

**Wording: "lossless" is wrong; "condition-free" is right.** The lemma is an inequality, and it can be far from tight.
- *Toy example.* $V=\mathrm{span}\{(\delta_a-\delta_b)/\sqrt2\}$ and $u=(\delta_a+\delta_b)/\sqrt2$ give $\mathrm{cap}(V)=0$. The split into $\{a\},\{b\}$ gives $1$.
- *Relevant example: 33's own Example 1.1 with arbitrary phases.*
  - The whole family is closed **unconditionally** by Prop 1.3 (any phases), which uses Lemma 2.3 and 28 Prop 4.1: $\mathrm{cap}=O(p^2)D(m)^22^{-m}/N$.
  - After excising the hub (Thm 5.4), the hub cell is a cluster of $1+p$ states on subflats of codimension $\le1$ with arbitrary phases. For $p\approx m$, Cor 5.2 is vacuous ($2\Delta\approx8m>h$), and 33 itself calls it "the only open part" (needs 04 Conj 3.2).
  - So the split produced an open problem where the original was closed.
- 33 means "no multiplicative constant". It should say "condition-free (no Gram input), but the cell captures can exceed the capture of $V$".

### Lemma 2.2 (private splitting). Verdict: the inequality is Correct; the comparison sentences are Wrong
*Proof check.*
- **Cells.** Take $R_j$ ($j\in P$) and $R^c$. The $R_j$ are pairwise disjoint: $R_j\subseteq A_j$, and $R_i\cap A_j=\emptyset$ for $i\ne j$.
- **Private cells.** On $R_j$ only $\tau_j$ is nonzero, so $\mathbf 1_{R_j}V=\mathbb C\,\mathbf 1_{R_j}\omega_j$. Its capture is
$$\frac{\lvert\sum_{x\in R_j\cap\Lambda_k}\bar\omega_j(x)\rvert^2}{N\lvert R_j\rvert}\le\frac{\lvert R_j\cap\Lambda_k\rvert^2}{N\lvert R_j\rvert}\le\frac{D(m_j)^2}{N\pi_j2^{m_j}}=\frac{F^\sharp_j}{\pi_j},$$
  using $\lvert R_j\cap\Lambda_k\rvert\le\lvert A_j\cap\Lambda_k\rvert\le D(m_j)$ (04 Lemma 2.1). If $R_j=\emptyset$ the cell is empty and the term is $0$; read $F^\sharp/\pi$ only for $\pi_j>0$.
- **Remainder.** For $j\in P$, $R^c\cap A_j=A_j\setminus R_j$ because the other $R_i$ miss $A_j$. For $j\notin P$, $\mathbf 1_{R^c}\tau_j=\tau_j$. So $V^{\rm cov}$ is as stated. ✓

**"Strictly stronger than 28 Lemma 2.1": Wrong.**
- Suppose every piece has private fraction $\pi_j>0$, which is 28's domain with singleton classes.
  - 28 Lemma 2.1 gives $\mathrm{cap}\le\sum_j\kappa_j/\pi_j\le\sum_jF^\sharp_j/\pi_j$ with **no remainder**.
  - Lemma 2.2 gives the same main term **plus** $\mathrm{cap}(V^{\rm cov})\ge0$.
  - $V^{\rm cov}$ is spanned by the covered parts $\mathbf 1_{A_j\setminus R_j}\tau_j$, which are nonzero whenever $\pi_j<1$.
- Concrete case: an interval chain without zigzags or nesting.
  - 28 Thm 2.2 closes it with $4\sum F$.
  - Lemma 2.2 leaves the whole chain restricted to $\bigcup_i(H_i^-\cup H_i^+)$, a nested and zigzag-like family that still has to be bounded.
  - 33's own Thm 4.2 (the $\mathcal K^c$ step) correctly uses 28 Lemma 2.1 here, not Lemma 2.2.
- **Correct statement.** Lemma 2.2 is *more general in scope*: it needs no private mass for the pieces outside $P$, and no private mass for the covered parts. The price is an additive remainder that 28 does not have. The two lemmas are complementary, and neither implies the other.

**"Lemma 2.2 is strictly better than Lemma 2.3 (no multiplicative loss per layer)": Wrong. Lemma 2.2 does not iterate (Proved here).**
- After one application, the new family consists of the covered parts $\sigma_j=\mathbf 1_{S_j}\tau_j$ with $S_j=A_j\setminus R_j=A_j\cap\bigcup_{i\ne j}A_i$ (for $j\in P$), and the untouched $\tau_q$ (for $q\notin P$).
- **The $\sigma_j$ have no private mass.** Take $x\in S_j$. Then $x\in A_i$ for some $i\ne j$. If $i\notin P$, $x\in\mathrm{supp}\,\tau_i$. If $i\in P$, then $x\in A_i\cap A_j\subseteq S_i$.
- **The $\tau_q$ gain nothing.** For $j\in P$, $A_q\cap S_j=A_q\cap A_j$, since every point of $A_q\cap A_j$ is covered by $q\ne j$. So the private region of $q$ in the new family equals its private region in the old one.
- Hence a second application of Lemma 2.2 removes nothing new. The operation is idempotent.
- A peeling sequence $Q_1$ that is private "against the current family after $P$ is removed" is exactly what Lemma 2.2 cannot use: the covered parts of $P$ stay and keep covering $Q_1$.
- So the multiplicative Lemma 2.3 is the only tool here that can use depth. The "Use" paragraph should say Lemma 2.2 handles **first-level** private mass only.

### Lemma 2.3 (peeling, Gram form). Verdict: Correct after a typo fix
- $\lVert v\rVert^2\ge\lVert\mathbf 1_Rv\rVert^2=\sum_{j\in P}\lvert c_j\rvert^2\lVert\mathbf 1_{R_j}\tau_j\rVert^2\ge\pi a^2$, because $\lvert\tau_j\rvert^2=2^{-m_j}$ is constant on $A_j$. ✓
- $\lVert v\rVert\ge\lVert w_Q\rVert-\lVert w_P\rVert\ge\sqrt{\lambda_Q}\,b-\sqrt{\Lambda_P}\,a$. ✓
- **Typo.** Put weight $\theta$ on the second bound and $1-\theta$ on the first. The coefficient of $a$ in $(1-\theta)\sqrt\pi\,a+\theta(\sqrt{\lambda_Q}b-\sqrt{\Lambda_P}a)$ vanishes iff $\theta=\sqrt\pi/(\sqrt\pi+\sqrt{\Lambda_P})$, not $\sqrt{\Lambda_P}/(\sqrt\pi+\sqrt{\Lambda_P})$ as written. With 33's $\theta$ the $a$-coefficient is $\sqrt\pi-\sqrt{\Lambda_P}\le0$ and the step fails. With the corrected $\theta$ one gets $\lVert v\rVert\ge\theta\sqrt{\lambda_Q}\,b=\kappa b$, exactly 33's $\kappa$.
- **Rest of the proof.** $\min_a\max(\pi a^2,\kappa^2(1-a^2))=\pi\kappa^2/(\pi+\kappa^2)$. ✓
- **Second form.**
  - $\lambda_Q\le1\le\Lambda_P$ (unit diagonals), so $\kappa^2\le\pi$ and $\pi\kappa^2/(\pi+\kappa^2)\ge\kappa^2/2$.
  - $(\sqrt\pi+\sqrt{\Lambda_P})^2\le4\Lambda_P$ when $\pi\le1\le\Lambda_P$.
  - Together: $\ge\pi\lambda_Q/(8\Lambda_P)$. ✓
- **Iteration.** $\Lambda_P\le\lvert P\rvert\le M$, so each layer costs a factor $\ge\pi_0/(8M)$, and $(\pi_0/8M)^L\lambda_{\min}(G_{Q_L})$ follows. The depth threshold combined with 28 Prop 4.1 is right up to an additive $\log_2\rho_k$, which 33 drops. Cosmetic.

**Referee addition (Proved): peeling closes one-hub stars unconditionally, better than Thm 5.4.**
- *Setting.* All pieces have dimension $\ge m\ge m_0(k)$. $P$ is a set of pieces, each with private fraction $\ge\pi$ against all others, and $Q$ is the rest.
- *Claim.* Lemma 2.3 and 28 Prop 4.1 give
$$\mathrm{cap}\ \le\ \frac{8M\Lambda_P}{\pi\lambda_Q}\cdot\frac{D(m)^22^{-m}}{N}\ \le\ \frac{8M^2}{\pi\lambda_Q}\cdot\frac{D(m)^22^{-m}}{N}.$$
- *Consequence.* The bound is negligible unless $\lambda_Q\lesssim M^22^{-m}\mathrm{poly}(m)/\pi$. For a single hub, $\lambda_Q=1$: every dependent-trace star, **with any number of neighbours, any trace codimensions and any phases**, is closed as soon as each neighbour keeps private fraction $\ge\pi$ with $\log(1/\pi)\ll m$.
- Thm 5.4's hypothesis gives exactly this: $\pi\ge\pi_0\max_Q\lvert Q\rvert/\lvert A_j\rvert\ge\pi_0/2$.
- **So the residual of §5 is not the hub cell.** It is a *large, ill-conditioned set $Q$ of fully covered pieces*, i.e. (C2) itself. Thm 5.4's "for $p\approx m$ the hub term is the only open part" is an artifact of splitting (see Lemma 2.1 above). Prop 1.3's "any phases" bullet already says this for Example 1.1; §5 and the Hand-back should be made consistent with it.

### Lemma 2.4 (flat excision). Verdict: Correct
- With $A_j\cap E=\{\ell_1=a_1,\dots,\ell_c=a_c\}$ and the $\ell_i$ independent on $A_j$, the sets $\{\ell_1=a_1,\dots,\ell_{r-1}=a_{r-1},\ \ell_r\ne a_r\}$ ($r\le c$) are disjoint flats of dimension $m_j-r$ covering $A_j\setminus E$. ✓
- $\mathbf 1_{E^c}V$ is spanned by the whole restrictions $\mathbf 1_{A_j\setminus E}\tau_j$, not by the flat parts. Replacing each restriction by its $c_j$ flat parts only enlarges the span, so monotonicity keeps every downstream use (Thm 5.4) valid. Say so in one line.
- The "Cost" paragraph is right, with one caveat: "a cell carrying many states" can be *created* by excision, as the Lemma 2.1 remark shows.

**Principle 2.5.** As a necessary condition it is correct: if $V$ amplifies, then some cell of every partition has large capture. It is not a reduction in the other direction. A hard cell does not make $V$ hard (Example 1.1). "Private mass is free" holds only for first-level private mass (the idempotence above).

## (2) Sections 3 and 4: window levels and mixed zigzag chains

### Lemma 3.1 (window levels). Verdict: Correct
1. Let $i<j<k$ and $x\in I^\ell_i\cap I^\ell_k$, and let $t\in[j,j+\ell-1]$.
   - If $t\le i+\ell-1$, then $t$ is in window $i$, since $t\ge j>i$.
   - If $t\ge k$, then $t$ is in window $k$, since $t\le j+\ell-1<k+\ell-1$.
   - Otherwise $i<t<k+\ell-1$, and $x\in A_i\cap A_{k+\ell-1}\subseteq A_t$. ✓
2. By (1), $I^\ell_i\cap I^\ell_{i'}\subseteq I^\ell_{i\pm1}$, taking the neighbour towards $i'$.
   - Also $I^\ell_i\cap I^\ell_{i+1}=I^{\ell+1}_i$.
   - So $P^\ell_i$ is exactly the set of points lying in one level-$\ell$ window only. Points of $\bigcup I^\ell\setminus\bigcup I^{\ell+1}$ lie in exactly one $I^\ell_i$.
   - The levels are nested ($I^{\ell+1}_i\subseteq I^\ell_i$) and empty for $\ell>L$. ✓ Boundary conventions ($I^{\ell+1}_0=\emptyset$, windows inside $[1,L]$) are implicit and fine.
3. Take $j<i-1$. The interval property with $j<i-1<i+\ell-1$ gives $A_j\cap I^\ell_i\subseteq A_{i-1}\cap I^\ell_i=I^{\ell+1}_{i-1}$, which is removed from $P^\ell_i$. The case $j=i-1$ is immediate, and the right side is symmetric. ✓

### Cor 3.2. Verdict: Correct
- A flat minus two subflats of codimensions $a,a'$: $I\setminus F_1$ is $a$ flats, and each of them minus $F_2$ is at most $\max(a',1)$ flats. So there are at most $a\max(a',1)\le(a+1)(a'+1)$ flats. ✓
- Full support on each flat follows from 3.1(3). ✓
- The scope remark $I^3_{i-1}=H_i^-\cap H_i^+=\emptyset$ at a zigzag is right.

### Lemma 4.1. Verdict: (1), (2), (4) Correct; (3) Correct after a fix (one dimension repeats)
- **(1)** is the definition of a zigzag. ✓
- **(2).**
  - $x\in A_z\cap A_{z\pm1}$ lies in a unique $P^\ell_i$, and by 3.1(3) the window is exactly the set of pieces containing $x$. So the window contains $z,z\pm1$, and $\ell\ge2$.
  - $I^\ell_i\ni x$ is nonempty, so by (1) $z$ is not interior.
  - Hence $z$ is the endpoint on the side away from $z\pm1$. ✓
- **(3), shell identity.** $I^{\ell+1}_{w-1}\cap I^\ell_w\subseteq A_{w-1}\cap A_w\cap A_{w+1}=\emptyset$ for $\ell\ge2$, so $P^\ell_w=I^\ell_w\setminus I^{\ell+1}_w$. ✓
- **(3), dimensions.** "Across $\ell$ these dimension intervals are disjoint" is **false by one**.
  - Let $d_\ell=\dim I^\ell_w$, and let $\ell^\ast$ be the last level with $I^{\ell^\ast}_w\ne\emptyset$. That is, $I^{\ell^\ast+1}_w=\emptyset$, or the window has reached $L$.
  - Then $P^{\ell^\ast}_w=I^{\ell^\ast}_w$ has dimension $d_{\ell^\ast}$.
  - The previous shell $P^{\ell^\ast-1}_w$, if nonempty, has flats of dimensions $[d_{\ell^\ast},d_{\ell^\ast-1}-1]$, which contains $d_{\ell^\ast}$.
  - *Example.* $d_2=5$, $d_3=3$, $I^4_w=\emptyset$: $P^2_w$ has flats of dimensions $4,3$, and $P^3_w=I^3_w$ has dimension $3$.
  - **Fix:** every dimension occurs at most once per $(w,\pm)$, except $d_{\ell^\ast}$, which occurs at most twice. There is exactly one collision, because the non-terminal ranges $[d_{\ell+1},d_\ell-1]$ are pairwise disjoint.
- **(4)** is Lemma 3.1(3). ✓
- The remark about double-sided stretches (a window anchored at both ends) is right: the partition is intrinsic, so nothing is double counted.

### Thm 4.2 (mixed chains). Verdict: Correct after the Lemma 4.1(3) fix
- **Partition.**
  - An anchored $P^\ell_i$ lies in $I^\ell_i\subseteq A_w\cap A_{w\pm1}$, a cell.
  - A $P^\ell_i$ that meets $\mathcal K$ is anchored, by 4.1(2).
  - So $\mathcal K$ is exactly the disjoint union of the anchored shells, and Lemma 2.1 applies. ✓
- **$\mathcal K^c$.**
  - A zigzag satisfies $A_z=H_z^-\sqcup H_z^+=K_{z-1,z}\sqcup K_{z,z+1}\subseteq\mathcal K$. ✓
  - For a non-zigzag $i$, a cell $K_{z,z+1}$ with $i\notin\{z,z+1\}$ meets $A_i$ inside $A_z\cap A_i$, which lies in $H_i^-$ (if $z<i$) or in $H_i^+$ (if $z+1>i$) by the interval property. ✓
  - So $R_i=A_i\setminus(H_i^-\cup H_i^+)$ survives and stays private.
  - Thm 2.2, with non-nesting (32's fix, part of 33's setting "no containments") and non-zigzag, gives $\lvert R_i\rvert\ge\tfrac14\lvert A_i\rvert$. Non-adjacent containment $A_i\subseteq A_j$ ($\lvert i-j\rvert\ge2$) implies adjacent containment by the interval property, so the setting's hypothesis suffices.
  - $\pi_i'=\lvert R_i\rvert/\lvert A_i\setminus\mathcal K\rvert\ge\tfrac14$, and
$$\kappa_i\le\frac{\lvert(A_i\setminus\mathcal K)\cap\Lambda_k\rvert^2}{N\lvert A_i\setminus\mathcal K\rvert}\le\frac{D(m_i)^2}{N2^{m_i}/4}=4F^\sharp_i .$$
  - 28 Lemma 2.1 with singletons gives $16\sum F^\sharp_i$. ✓ This is where 28 Lemma 2.1, not 33 Lemma 2.2, is the right tool: see (1).
  - End pieces are non-zigzag, and this step handles them, so 32's end-cell fix of 28 Prop 4.3 is built in automatically. Good.
- **Shells.** The window states have full support on each flat $E$ (4.1(4)). 04 Lemma 4.1 (Correct per 06) gives $N\mathrm{cap}(\mathbf 1_EV)\le\min(D(e),\gamma_ED(e)^2)$. ✓
- **Interior zigzag cells.** If $w,w+1\in Z$, a window of length $\ge3$ through both would have an interior zigzag. So $\ell=2$ and $P^2_w=I^2_w$ is a single flat carrying a pair. ✓
- **Needed fix.** "For each $(w,\pm)$ the dimensions $e_E$ are pairwise distinct" becomes "distinct except one repeated value".

### Cor 4.3 (end-cell charge). Verdict: Correct after the fix; the constant changes
- **Low flats** ($e\le T$). They contribute $\le D(e)\le(e+1)^k$ each. With one repeat the sum is $\le(T+1)^{k+1}+(T+1)^k\le(T+2)^{k+1}$.
- **High flats** ($e>T\ge d_k$). $\gamma_ED(e)^2\le\gamma_E2^{e/2}$.
  - (a) $\gamma_E\le2^{3N_w-e}$ (06 Remark 2, which applies because the shell states are full-support Clifford phases on $E$). The sum is $\le2^{3N_w}\sum_{e>T}2^{-e/2}\le2^{3N_w-T/2}\cdot2^{-1/2}/(1-2^{-1/2})\le2.42$ for $T\ge6N_w$.
  - (b) Same with $C_0N_w^22^{-T/2}\le1$.
  - The repeated dimension at most doubles this, so $\le8$ replaces $\le4$.
- **Corrected charge:** $(T+2)^{k+1}+8$ per $(w,\pm)$. Nothing asymptotic changes.
- **Hypothesis (b), wording.** "The shell cluster is a phase group" must mean that the *set of $\ell$ restricted phases on $E$* is a group, or else that $N_w$ is replaced by the order of the group they generate (06's Cor 5.2 fix 1). The generated group can have order up to $4^{\ell}$, and then (b) degenerates into (a). Groups are rare in practice. Post-R5 must be checked shell by shell, because restriction does not preserve it (06).

### Conclusion for mixed chains. Verdict: Correct, with the scope stated precisely
- $\mathrm{cap}\le16\sum F^\sharp_i+2\lvert Z\rvert((T+2)^{k+1}+8)/N$.
- The "$O_k(L\log^{k+1}M)F/\rho_k$" form is right under (b). Under (a) it is $O_k(\sum_wN_w^{k+1})/N$.
- **Overstatement.** Hand-back item 5 and §4 say "**any phases, no coherence hypothesis**". The truth:
  - any phases, when the load $N_w$ per zigzag cell is polylog;
  - otherwise a per-shell phase hypothesis (group or post-R5), or 04 Conj 3.2.

  It is still a genuine improvement over 28's Sketch, which needed a *relation* between the phases of different pieces. 33's hypothesis concerns each shell cluster separately. Rephrase as "no cross-piece phase relation".
- **Sanity checks (1)–(4).** Correct. For (2), "no zigzag" also needs no nesting (32).

## (3) Section 5: single-hull Warning and the hub reduction

### Lemma 5.1 (single-hull Warning). Verdict: Correct
- **Extension.** A Clifford phase on a subflat $B\subseteq H$ extends to $H$. Choose affine coordinates on $H$ in which $B$ is a coordinate subflat, and let $\ell,q$ ignore the extra coordinates. ✓
- **Fibres.** $s_j(y)=\mathbf 1_{B_j}(y)\tilde\omega_j(y)$, so $V$ lies in the functions constant on the fibres of $\Phi(y)=(s_j(y))_j$. Then $c_V(x)\le c_W(x)=1/\lvert Z_x\rvert$, as in 04 Lemma 3.1 step 1 (06). ✓
- **Degree count, $x\in B_j$.** $s_j(y)=s_j(x)\ne0$ iff $y\in B_j$ ($c_j$ affine equations of degree 1) and $e_j(y)\equiv e_j(x)\pmod4$. The second condition is two bits, the low bit linear and the high bit quadratic (06's check of 04 Lemma 3.1). Total $c_j+3$. ✓
- **Degree count, $x\notin B_j$.** $s_j(y)=0$ iff $y\notin B_j$ iff $\prod_{i\le c_j}(1+\ell_i(y)+a_i)=0$, one polynomial of degree $c_j$. A global constant in $\tilde\omega_j$ changes nothing. ✓
- **Warning.** $Z_x\ni x$ is nonempty, so $\lvert Z_x\rvert\ge2^{h-\Delta_x}$ (trivial if $\Delta_x\ge h$). ✓
- *Remark.* The $x\notin B_j$ equations are expensive (degree $c_j$). The bound $\Delta_x\le\Delta$ is what gets used. At $c_j=0$ it reduces to 06's $2^{3N-d}$. Consistent.

### Cor 5.2. Verdict: Correct
- 04 Lemma 4.1 on $H$ applies, since $V\subseteq L^2(H)$.
- If $h\le T=\max(d_k,2\Delta)$: $D(h)\le(T+1)^k$.
- If $h>T$: $2^{\Delta-h}(h+1)^{2k}\le2^{\Delta-h/2}<2^{\Delta-T/2}\le1$. ✓

### Prop 5.3 (conditional on 04 Conj 3.2). Verdict: Correct
- $\mathbf 1_{B_j}=\prod_i\tfrac12(1+(-1)^{\ell_i+a_i})=2^{-c_j}\sum_S\prod_{i\in S}(-1)^{\ell_i+a_i}$. ✓
- So $V\subseteq\mathrm{span}$ of $\le\sum_j2^{c_j}\le N2^c$ Clifford phases on $H$. Point capture is monotone, and 04 Thm 4.2's arithmetic with $N\to N2^c$ gives $O_k((\log N+c)^k)$. ✓
- *Unconditional instance.* Correct, but weaker than necessary. $\Gamma\cdot\widehat{\F_2^{\lambda_0}}$ is a group of order $\le\lvert\Gamma\rvert2^{\lambda_0}$ (the $\pm$ offsets do not change the span), which gives $\lvert\Gamma\rvert^24^{\lambda_0}2^{-h}$. 04 Prop 5.3 (with 06's "union of fibres" fix) gives the sharper $\lvert\Gamma\rvert^22^{\lambda_0}2^{-h}$, since the $\lambda_0$ equations are linear. Cite that.

### Thm 5.4 (hub reduction). Verdict: Correct after a fix of the proof
- **The proof's parenthesis is false.** "Lemma 2.2 on $\mathbf 1_{E^c}V$ with $P$ = all parts (the covered remainder is then empty)": the covered remainder is spanned by $\mathbf 1_{Q\setminus R_Q}\tau$, which is nonzero whenever $\pi_Q<1$. With only $\pi_Q\ge\pi_0$, Lemma 2.2 leaves a nonempty $V^{\rm cov}$.
- **Fix (Proved).**
  - First enlarge $\mathbf 1_{E^c}V$ to the span of the flat parts (monotone; Lemma 2.4 remark).
  - Then apply **28 Lemma 2.1** with singleton classes: the parts are lines, their private sets $R_Q$ are pairwise disjoint and killed by every other part, and $\lVert\mathbf 1_{R_Q}x\rVert^2=\pi_Q\lVert x\rVert^2$ because the modulus is constant on $Q$.
  - This gives $\sum_Q\kappa_Q/\pi_Q\le\sum_QF^\sharp_Q/\pi_0$ with no remainder. The displayed bound then holds as stated.
  - This is a second place where 28 Lemma 2.1 does what Lemma 2.2 cannot.
- **Hub cell.** Cor 5.2 with $H=E$, $B_j=A_j\cap E$, $c_j=\mathrm{codim}_E(A_j\cap E)$. ✓
- **Application to Example 1.1.**
  - $\Delta=3+4p$, so $2\Delta=8p+6$. ✓
  - The outside parts are $H_j+e_{t_j}$, pairwise disjoint and disjoint from everything else, so $\pi_0=1$. In this case Lemma 2.2's remainder really is empty. ✓
  - Minor: the parts have dimension $m-1$, so $F^\sharp_Q\le2F^\sharp_j$. The display needs a factor $2$.
  - **Main objection (see (1)).** "For $p\approx m$ the hub term is the only open part" is misleading. The full configuration is closed unconditionally, for any phases, by Prop 1.3 (Lemma 2.3 plus 28 Prop 4.1). The open hub cell is created by the excision. The honest statement: Thm 5.4 is the right tool when the fully covered set $Q$ inside $E$ is *large and ill-conditioned*; when it is well conditioned, peeling is strictly better.
- **"Grouped outside directions" paragraph.** Labelled Sketch; fine. The same remark applies: if each neighbour keeps any private fraction $\pi$ with $\log(1/\pi)\ll m$, peeling closes it without any hub recursion.

### Applications to loops (a) and mixed chains (c). Verdicts: (a) needs a Sketch label; (c) Correct
- (a) rests on 28's loop dichotomy ("period $>m+O(1)$ keeps private mass; period $\le m+e$ lives in a hull of dimension $\le m+e$"). Referee 32 required a Sketch label for that dichotomy.
  - The *conditional* statement is Proved (Cor 5.2): a family inside a hull $H$ of excess $e$ over each piece is charged $(\max(d_k,2N_H(e+3))+1)^k$.
  - That "every short-period loop is such a family" is a Sketch.
  - Hand-back item 7 lists loops under "Proved". Relabel.
- The Johnson-ball remark is right: $e=1$, $N_H=m$, $\Delta\approx4m>h=m+1$, so Warning is vacuous there. With equal phases $\lambda_{\min}=\tfrac12$.

## (4) Section 1: the refutation and the Gram of Example 1.1

### Prop 1.2. Verdict: Correct (it refutes the literal structure lemma)
1. **Near-duplicates.**
   - $A\cap A_j=H_j$, of codimension 1 in both.
   - $A_j\cap A_{j'}$: the $t$-coordinates must vanish, because $t_j\ne t_{j'}$ are fresh, so $A_j\cap A_{j'}=(H_j\cap H_{j'})\times0$.
   - Distinct nonzero forms over $\F_2$ are independent, so this has codimension 2 in both. ✓
2. **Non-interval ($q\ge3$).**
   - Take $j,j',j''$ from distinct triples. The three forms are independent, so $H_j\cap H_{j''}$ contains points with $\ell_{j'}=1$, and these are not in $A_{j'}$ (whose trace on $A\times0$ is $H_{j'}$).
   - The condition is symmetric in the three pieces, so whichever of them sits in the middle of an ordering violates the interval property.
   - Every ordering contains such a triple. ✓
   - The within-triple interval remark is right as well: $H_{b1}\cap H_{b2}=\{x_{2b-1}=x_{2b}=0\}\subseteq H_{b3}$.
3. **Non-Harris.**
   - $H_{b1}\cup H_{b2}\cup H_{b3}=A$, because $x_{2b-1}=x_{2b}=1$ gives $\ell_{b3}=0$. ✓
   - "No affine basis makes the traces coordinate": three coordinate functionals of one basis are linearly independent, while $\ell_{b1}+\ell_{b2}+\ell_{b3}=0$. ✓
4. **Hull.** The hull is $\F_2^m\times\F_2^{3q}$, so the excess is $3q$. With $q=m/2$ it is $\tfrac32m$, and the piece count $3q+1\le M$ is compatible with $q\gg\log M$. ✓

*Scope remark.* The refutation is of the literal lemma: a *common* hull for the whole neighbourhood. Each triple plus the hub has hull excess $3$. So "every non-interval, non-Harris sub-neighbourhood contains a sub-configuration with a small hull" is not refuted. The literal version is what 28 wrote, though, and 33's reading of the true obstruction (ill-conditioning, not hull size) is right.

*Coordinate variant.*
- Kraft sum $p\cdot2^{-1}=p/2$, and the Harris bound $2^{-p}$ for the hub. Beyond $(\ln2/2)m\approx0.347m$ once $p\ge0.35m$. ✓
- "Hull excess $p$" ✓ (each neighbour adds one fresh $t_s$).
- This variant is also closed by peeling: the neighbours have private fraction $\tfrac12$ through $t_s$, and the hub is one piece. So it is harmless as well.

### Prop 1.3. Verdict: Correct
- **Entries** (equal phases). $\langle\tau_A,\tau_j\rangle=2^{-m}\lvert H_j\rvert=\tfrac12$ and $\langle\tau_j,\tau_{j'}\rangle=2^{-m}2^{m-2}=\tfrac14$. ✓
- **Spectrum.**
  - On $(0,v)$ with $v\perp\mathbf 1$: $G(0,v)=(\tfrac12\mathbf 1^{\mathsf T}v,\ \tfrac34v+\tfrac14Jv)=(0,\tfrac34v)$. ✓
  - On $\mathrm{span}\{(1,0),(0,\mathbf 1/\sqrt p)\}$ the block is $\begin{pmatrix}1&\sqrt p/2\\\sqrt p/2&(3+p)/4\end{pmatrix}$, with trace $t=(7+p)/4$ and determinant $\tfrac{3+p}4-\tfrac p4=\tfrac34$. ✓
  - The eigenvalues are $\tfrac12(t\pm\sqrt{t^2-3})$.
  - $\lambda_-=\tfrac34/\lambda_+=3/(2(t+\sqrt{t^2-3}))=\tfrac3{4t}(1+O(t^{-2}))=\tfrac3{p+7}(1+O(p^{-2}))$. ✓
  - $\lambda_-<\tfrac34$ always (at $p=1$ it is $\tfrac12$), so it is the global minimum. ✓
- **Any phases.**
  - Private region $\{x_{t_j}=1\}\cap A_j=H_j+e_{t_j}$, fraction $\tfrac12$, met by no other piece. ✓
  - $\Lambda_P\le1+(p-1)/4$ by Gershgorin, since $\lvert\langle\tau_j,\tau_{j'}\rangle\rvert\le2^{-m}\lvert A_j\cap A_{j'}\rvert=\tfrac14$ for any phases. $\lambda_Q=1$.
  - Lemma 2.3 (with the corrected $\theta$) gives $\lambda_{\min}\ge\tfrac12/(8(p+3)/4)=1/(4(p+3))$. So $c=\tfrac14$ works. ✓
- **Capture.**
  - 28 Prop 4.1: $(p+1)F^\sharp/\lambda_{\min}\le4(p+1)(p+3)F^\sharp$. ✓
  - Equal phases: $\mathbf 1_{H_j}=\tfrac12(1+(-1)^{\ell_j})$, and the $3q$ forms are distinct and nonzero. So the hub cell is spanned by $1+3q$ orthogonal characters, each with capture $\le\lvert A\cap\Lambda_k\rvert^22^{-m}/N\le F^\sharp$. ✓
  - The Hand-back's "capture $\le(1+p)F^\sharp$" is the **hub cell only**. The outside parts add $\le2pF^\sharp$ (Thm 5.4 application). The total is still linear.

## (5) Section 6 and the Hand-back claims
- **Conj 6.1.** Labelled Conjecture. The list of proved cases is right after the relabels above:
  - chains: Proved;
  - separated stars: Proved, and better by peeling;
  - loops: Sketch.
- **"Gram conditioning is irrelevant by itself".** Correct as a remark. The converse lesson from Example 1.1 also holds, though: *splitting* can be worse than Gram peeling. The two tools should be combined, not ranked.
- **"A proof of 04 Conj 3.2 with any polynomial exponent would close every (C1\*) configuration listed here".** Overstated. It also needs:
  - the loop dichotomy (Sketch);
  - the hub-recursion termination for grouped outside directions (Sketch/open, which 33 lists as open).

  Correct form: "Conj 3.2 closes mixed chains in full, and hub clusters of excess $O(\log M)$; the cell-count half of Conj 6.1 is still needed in general."
- **Best-exponent paragraph.**
  - (i) is right with the (a)/(b) scope.
  - (ii) is right for stars; "short loops" needs "whose members lie in a hull of excess $e$", as a hypothesis.

## Adversarial checks (brief rule)
- **Nested chains.** Excluded from §4 by "no containments". In Lemma 2.2 they are harmless: a nested chain has $\pi=0$ except at the top, so it all goes to $V^{\rm cov}$ and nothing is claimed.
- **Path basis.** Thm 4.2 sanity check (1). It includes the end-cell fix. ✓
- **Kerdock duals / common support.** Every piece has $\pi=0$, so Lemma 2.2 is vacuous and the family is an $E$-cell for Cor 5.2 or 04 Thm 4.2. Consistent.
- **Fibonacci plane chain / rigid 3-dimensional subspaces.** Low-dimensional, so outside the high-piece statements. Nothing claimed.
- **Johnson ball.** Warning is vacuous there; Conj 3.2 is needed for arbitrary phases. Correctly flagged by 33.
- **Example 1.1 itself** is the counterexample to "splitting is lossless" and to "Lemma 2.2 is better than peeling" (see (1)).

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Lemma 2.1 | **Correct.** "Lossless" should read "condition-free": the cell sum can exceed $\mathrm{cap}(V)$. Example 1.1 with arbitrary phases is closed as a whole (Prop 1.3) but open after hub excision. |
| Lemma 2.2 (inequality) | **Correct.** |
| Lemma 2.2, "strictly stronger than 28 Lemma 2.1" | **Wrong.** More general in scope (no condition on the rest), but it adds a remainder $\mathrm{cap}(V^{\rm cov})$. Inside 28's domain (all pieces private), 28 Lemma 2.1 is at least as good. 33 itself needs 28 Lemma 2.1 in Thm 4.2 and in Thm 5.4. |
| Lemma 2.2, "strictly better than iterated Lemma 2.3" | **Wrong.** Lemma 2.2 is idempotent (Proved here): covered parts have no private mass, and the untouched pieces keep exactly their old private region. It handles first-level private mass only; depth needs Lemma 2.3. |
| Lemma 2.3 | **Correct after a typo fix**: $\theta=\sqrt\pi/(\sqrt\pi+\sqrt{\Lambda_P})$. With the $\theta$ as written, the $a$-coefficient does not vanish. The final bounds are as stated. |
| Lemma 2.4 | **Correct.** Say that the parts may replace the restrictions (monotone). |
| Principle 2.5 | Correct as a necessary condition only. |
| Lemma 3.1, Cor 3.2 | **Correct.** |
| Lemma 4.1 (1), (2), (4) | **Correct.** |
| Lemma 4.1 (3) | **Correct after a fix.** The terminal flat $I^{\ell^\ast}_w$ repeats the lowest dimension of the previous shell. Example: $d_2=5$, $d_3=3$, $I^4_w=\emptyset$ gives dimension 3 twice. So "distinct except one repeat". |
| Thm 4.2 | **Correct after the same fix.** Partition, $\mathcal K^c$ step ($\pi'\ge\tfrac14$, $\kappa\le4F^\sharp$, total $16\sum F^\sharp$) and shells all checked. It absorbs 32's end-cell fix. |
| Cor 4.3 | **Correct after the fix**, with charge $(T+2)^{k+1}+8$ instead of $(T+1)^{k+1}+4$. "Phase group" in (b) means the restricted set is a group, or $N_w$ becomes the generated order; post-R5 must be checked per shell. |
| "Any phases, no coherence hypothesis" (§4, Hand-back 5) | **Overstated.** Any phases only for polylog cell load. Otherwise a per-shell hypothesis (group, post-R5, or Conj 3.2). Correct phrasing: "no cross-piece phase relation". |
| Lemma 5.1 | **Correct.** The degree counts ($c_j+3$ for $x\in B_j$, degree $c_j$ for the product equation when $x\notin B_j$) are checked. |
| Cor 5.2, Prop 5.3 | **Correct.** The unconditional instance can cite 04 Prop 5.3's sharper $2^{\lambda_0}$. |
| Thm 5.4 | **Correct after a proof fix.** "Covered remainder is empty" is false for $\pi_0<1$. Use 28 Lemma 2.1 on the flat parts; the displayed bound then holds. Example 1.1 display: factor 2 ($F^\sharp$ of $(m-1)$-parts). |
| §5 claim "for $p\approx m$ the hub term is the only open part" | **Misleading.** Example 1.1 is closed for any phases by Prop 1.3. |
| Loops application, Hand-back 7 "loops Proved" | **Relabel as Sketch.** The hull-of-excess-$e$ premise is 28's (a) test, which 32 labelled Sketch. The conditional statement is Proved (Cor 5.2). |
| Prop 1.2 | **Correct.** It refutes the literal structure lemma (a common hull), not a local sub-configuration version. |
| Prop 1.3 | **Correct.** Every number re-derived. Any-phase constant: $\lambda_{\min}\ge1/(4(p+3))$. "Capture $\le(1+p)F^\sharp$" is the hub cell only; the total is $\le(1+3p)F^\sharp$. |
| "Conj 3.2 closes all of (C1\*) as catalogued" | **Overstated.** It also needs the loop dichotomy and the hub-recursion termination (both Sketch or open). |

**New (Proved, referee).**
1. *Idempotence of private splitting* (see (1)).
2. *Peeling closes stars without any Nikolskii input.* All pieces of dimension $\ge m$, and each piece in $P$ private with fraction $\ge\pi$ against all others. Then
$$\mathrm{cap}\le\frac{8M\Lambda_P}{\pi\lambda_{\min}(G_Q)}\cdot\frac{D(m)^22^{-m}}{N}.$$
   A dependent-trace star with one (or a few, well-conditioned) hub pieces is negligible for **any** number of neighbours, any trace codimensions and any phases, once $\log(M/\pi)\ll m$. This strictly improves Thm 5.4's application. The genuine (C1\*) residual in §5 is therefore **a large, ill-conditioned set $Q$ of fully covered pieces**, i.e. (C2)-type clusters, not "hub cells of stars".

**Best exponent.** Unchanged in kind: $a=1+o(1)$ on the classes 33 lists, with the scope corrections above. Nothing unconditional for all approximants, and nothing transfers to $T$.

**Next steps suggested.**
1. Combine the tools: apply Lemma 2.3 first, then 28 Lemma 2.1, then Lemmas 2.1/2.4 on what remains, and state Conj 6.1 for the **self-covered core** $Q_L$ of the peeling sequence rather than for the hub cells.
2. For the core: exponential ill-conditioning (28 Prop 4.1) of a family in which **no** piece has private mass, and in which peeling has depth $<m/\log_2(8M/\pi_0)$. That is where 04 Conj 3.2 / the CCP really enters.
3. Fix the constants and labels above in 33 (Lemma 2.3 $\theta$, Lemma 4.1(3) repeat, Thm 5.4 proof, loops Sketch, "any phases" scope).
