# S0046: robust capture of fixed Dicke layers

Agent E, run 120, 2026-12-08. Reserved ids: S47300-S47339.

## 01 Claim

**Card.** [[S0046]]: for some $\epsilon>0$ and $\delta=n^{-O(1)}$, $\chi_\delta(D^n_5)\ge n^{2+\epsilon}$. Equivalently, by [[S0044]], the capture exponent is $a<5/2$. The card reaches the goal S41800 through the refereed reduction [[S41582]].

**Why this card.**
- It is live with priority high, and its one reduction to the goal is refereed.
- It has one attempt line, [[S41443]], which leaves fixed $k$ linear in $n$.
- Agent B claimed it in PR 213 and stopped with no mathematics; that pull request is closed. B's notes (branch `auto/S0046-robust-fixed-layers`, not merged) contain only the plan.

**Method.** The first rung is a robust superlinear bound at fixed $k$: $\chi_\delta(D^n_k)\ge n^{1+\epsilon}$ at $\delta=n^{-C}$, that is, a capture exponent $a<k$. Exact superlinear bounds are known at $k=2$ ([[S37021]], [[S37385]]) and at $k=3$, but no robust one is.
- First, find the exact steps of those proofs that use exact vanishing off the layer.
- Then ask which of them survive when the off-layer part only has norm $\delta$ and the coefficients are unbounded.

**Mechanism.** A robust capture exponent $a<k/2$ at some fixed $k\ge5$ is S0046 itself. A robust $a<k$ at small $k$ is the first rung. It also tests whether an exact-to-robust transfer can work on fixed layers at all.

## 02 The two engines and the gap between them (run 120, notes)

**Exact engine at $k=2$** ([[S37385]], [[S37021]]). Descend on $W_m\otimes W_m$, taking a fresh optimal decomposition at each stage. An optimal decomposition is zero-sum free.
- Block reach ([[S36372]]) gives a term whose projection to one block has dimension about $m^2/K$.
- [[S37384]] then gives one block Pauli fixing about $m^2/(K\Lambda(K)\ln m)$ terms.
- The R5 move ([[S35821]]) removes all of them at the cost of two coordinates.

Over $m/4$ stages this gives $K\ge m^{6/5-o(1)}$.

**Robust engine** ([[S0062]], `attacks/round23-capture/08-k1-calibration.md` §2). For a stabilizer state $s$ with signed stabilizer group $G_s$, averaging $\Pi_g=\frac12(I-g)$ over $g\in G_s$ halves the error. The first restriction then halves exactly. So one term is killed with relative error factor $1+O(2^{-d})$. This kills one term per $O(k)$ qubits, so it gives only linear bounds. Its §7 records that the linear cap (Dicke paper `thm:etastar`) binds every coefficient-blind family of projections. It also records that robustness comes for free to any kill mechanism that is an average over a group of Paulis fixing the killed terms.

**Group kill (the same two lines).** Let $H$ be a signed abelian Pauli group with $-I\notin H$, and $S$ a set of terms with $gs=s$ for all $g\in H$ and $s\in S$. Then $\sum_{g\in H}\|\Pi_gv\|^2=\frac{|H|}2(\|v\|^2-\|P_Hv\|^2)$. So if $b$ elements of $H$ are excluded (for instance those with zero $X$-part), some other $g$ kills all of $S$ with $\|\Pi_gv\|^2\le\|v\|^2/(2(1-b/|H|))$. A single Pauli is the case $|H|=2$, where $b\ge1$ leaves no averaging at all. Then the error can double while the target only halves, and $m/4$ stages cost a factor $2^{m/4}$.

**The gap.** The exact engine needs two things the approximate setting lacks.
- (G1) **One Pauli versus a group.** S37384 gives one block Pauli fixing many terms. Robust killing needs a common stabilizer group $H$ of size $\mathrm{poly}(m)$ fixing them, with generic $X$-parts, so that each stage costs a factor $1+O(1/m)$.
- (G2) **Optimality.** Block reach and zero-sum freeness are properties of optimal exact decompositions. An approximant may contain huge cancelling coefficients, which is the rank-extent wall again.

**Next.** Read [[S37384]] and [[S36372]]. Check whether the terms fixed by the block Pauli share a larger common group, and whether block reach has a capture analogue: a capture statement in place of "some term has a large block projection".

## 03 Gap (G1) closes: a robust group R5 move (run 121, notes; carded as [[S47300]] in run 122, full proof in `02-proof-S47300.md`)

Notation: blocks $B_1,B_2$ of sizes $a,b$; $\psi_{a,b}=\mathbf 1_{E_a}\otimes\mathbf 1_{E_b}$ (unnormalised $W_a\otimes W_b$, $\|\psi_{a,b}\|^2=ab$); $\Pi_g=\frac12(I-g)$.

**Lemma R (robust group R5 move).** Let $T$ be a list of $K$ stabilizer states, $u\in\mathrm{span}\,T$, $v=\psi_{a,b}-u$. Let $N\subseteq T$, and let $H$ be an abelian group of Hermitian Paulis with $-I\notin H$ and $gw=w$ for all $g\in H$, $w\in N$. Let $D$ be the dimension of the projection to $\mathbb F_2^{B_2}$ of the $X$-parts of $H$, and suppose $D\ge2$; put $\beta=(D+1)2^{-D}<1$. Then there are a list $T'$ of at most $K-|N|$ stabilizer states on the qubits outside two coordinates of $B_2$, and $u'\in\mathrm{span}\,T'$, with
$$\|\psi_{a,b-2}-u'\|^2\le\frac{\|v\|^2}{1-\beta}.$$
So the relative error $\epsilon^2=\|v\|^2/(ab)$ becomes at most $\epsilon^2\cdot\frac b{b-2}\cdot\frac1{1-\beta}$.

*Proof.*
- **Averaging.** $\sum_{g\in H}g=|H|P_H$, with $P_H$ the projector onto the common $+1$ eigenspace. So $\sum_{g\in H}\|\Pi_gv\|^2=\frac{|H|}2(\|v\|^2-\|P_Hv\|^2)\le\frac{|H|}2\|v\|^2$.
- **Bad elements.** Call $g$ bad if its $X$-part has at most one $1$ in $B_2$. The projected $X$-parts form a $D$-dimensional subspace of $\mathbb F_2^{B_2}$, which contains $0$ and at most $D$ weight-one vectors (these are linearly independent). Each value is taken by $|H|2^{-D}$ elements, so at most $\beta|H|$ elements are bad. The terms are nonnegative, so some good $g$ has $\|\Pi_gv\|^2\le\|v\|^2/(2(1-\beta))$.
- **The move.** Pick $p\ne q$ in $B_2$ with $g$'s $X$-part $1$ at both. Let $R$ restrict to $x_p=x_q=0$ and delete those coordinates. Put $T'=\{R\Pi_gt:t\in T\setminus N\}\setminus\{0\}$ and $u'=2R\Pi_gu$.
  - $\Pi_gw=0$ for $w\in N$.
  - Every $\Pi_gt$ and every restriction is $0$ or a stabilizer state (`08-k1-calibration.md`, Lemma 2.1(i)).
  - So $u'\in\mathrm{span}\,T'$ and $|T'|\le K-|N|$.
- **Target.** $g\psi_{a,b}$ is supported on $\mathrm{supp}\,\psi_{a,b}+x_g$. A point there with $x_p=x_q=0$ would come from $y\in\mathrm{supp}\,\psi_{a,b}$ with $y_p=y_q=1$, which is impossible since $|y_{B_2}|=1$. So $2R\Pi_g\psi_{a,b}=R\psi_{a,b}=\psi_{a,b-2}$.
- **Error.** $w=\Pi_gv$ satisfies $gw=-w$, so $|w(x)|=|w(x+x_g)|$. Translation by $x_g$ swaps $x_p=0$ and $x_p=1$, so restricting to $x_p=0$ keeps exactly half of $\|w\|^2$ (Lemma 2.2 there). The restriction to $x_q=0$ is a contraction. Hence $\|\psi_{a,b-2}-u'\|^2=\|2Rw\|^2\le4\cdot\frac12\|w\|^2\le\|v\|^2/(1-\beta)$. $\square$

**The descent bookkeeping.** Let $\gamma_\epsilon(a,b)$ be the least $K$ with some $K$-term span within relative error $\epsilon$ of $\psi_{a,b}$. Lemma R applied to an optimal $\epsilon$-approximant gives
$$\gamma_\epsilon(a,b)\ge|N|+\gamma_{\epsilon'}(a,b-2),\qquad\epsilon'^2=\epsilon^2\tfrac b{b-2}(1-\beta)^{-1}.$$
From $b=m$ down to $b=m/2$, the factors $\frac b{b-2}$ telescope to $2$. If every stage has $D\ge2\log_2m+2$, then $\beta\le1/m$ and the $\frac m4$ stages cost at most $e^{1/2}$ in total. So the relative error stays below $1$ if it starts below $0.4$.

**Where (G1) stood.** In the exact proof, [[S37381]] (Lemma P) bounds the codimension of the common group $G_N(u)$ of a cluster: $\mathrm{cd}_u(N)\le\mathrm{MST}_\delta(Y)+|N\setminus\{u\}|$. So the projected $X$-parts of $G_N(u)$ have dimension at least $\pi_u-\mathrm{MST}_\delta(Y)-|N\setminus\{u\}|$, not just $2$. Raising the threshold "$\ge2$" to "$\ge2\log_2m+2$" makes Lemma R apply, at an additive cost of $2\log_2m$ in every budget of [[S37384]]. So (G1) costs nothing in the exponent.

**What is left: (G2).** The clusters come from [[S37383]] (Theorem AC), which needs an exact decomposition of a function vanishing off the layer, with no zero-sum subfamily. For an approximant the natural normal form is: $T$ linearly independent and $u=P_{\mathrm{span}T}\psi$, so the error $v$ is orthogonal to every term. The question becomes a **robust closure lemma**: in such a normal form, does a ball $B(u,\rho)$ with $\mathrm{cd}_u\le\pi_u-2\log_2m-2$ always have a term in the shell $(\rho,\rho+H']$, for some $H'=m^{1/2+o(1)}$?

## 04 Gap (G2): Lemma Q is robust; the closure is where exactness remains (run 123, notes)

**Where S37383 uses exactness.** Theorem AC ([[S37383]]) has three steps.
1. A frame change ([[S37300]]), a Clifford on the qubits outside an information set $B'$, makes the centre $u$ full-support and keeps vanishing on $Y_{B'}$. It is linear and unitary, so it preserves norms and approximants.
2. Lemma Q ([[S36820]]) on the faces $\{x_a=x_b=1\}$ kills the near sum $f=\sum_{w\in N}c_ww$ there.
3. Invariance under $J=\bigcap_NI_w(u)$ and the budget extend the vanishing to all of $\mathbb F_2^{N_q}$. A vanishing near sum is a zero-sum, which contradicts zero-sum freeness.

**Lemma $Q_\eta$ (robust Lemma Q; sketch, to be carded).** Take the hypotheses of [[S36820]], with the exact identity removed. Fix the random subspace $V_X$ of its proof (Lemma R1 does not use the identity). Put $s=N2^{\rho-1}$ and $\theta=(r+1)2^\tau\mathcal B(s)2^{-x}$. Then for all $c_j$:
$$\Big\|f+\sum_jc_jg_j\Big\|^2_{\ell^2(W)}\ \ge\ (1-\theta)\,\|f\|^2_{\ell^2(W)} .$$
Proof. On a coset $X$, apply the unitary Walsh transform:
- $\hat f$ is supported on a set $\Sigma$ with $|\Sigma|\le(r+1)2^\tau$;
- $h=-\sum c_j\hat g_j$ is a combination of $s$ full-support $\mathbb Z_4$-phases ([[S35820]](c)).

The $\ell^\infty$ form of [[S2303]](2) gives $\|h\|_\infty^2\le\mathcal B(s)\,2^{-x}\|h\|_2^2$. So
$$|\langle\hat f,h\rangle|\le\|\hat f\|_2\,|\Sigma|^{1/2}\|h\|_\infty\le\|\hat f\|_2\|h\|_2\,\theta^{1/2},$$
and hence $\|\hat f-h\|^2\ge(1-\theta)\|\hat f\|^2$. Sum over the cosets of $V_X$. With one more unit in the hypothesis, $G\ge\Lambda(N)-3+\log_2(r+1)$, the margin in S36820 gives $\theta\le\frac12$. NORM-BASED.

So the uncertainty step is robust at no cost in the threshold. The exact statement is the case $\|f+\sum c_jg_j\|=0$.

**What it gives in the closure.** In an approximant $\sum_Tc_ww=\psi-v$, the target $\psi=\psi_{a,b}$ vanishes on $Y_{B'}$. So on each face the near sum equals $-v-(\text{far pieces})$, and Lemma $Q_\eta$ gives $\|f\|^2_{\rm face}\le2\|v\|^2_{\rm face}$. Step 3 should then give $\|f\|^2\le C\|v\|^2$ on all of $\mathbb F_2^{N_q}$: $f$ is $J$-invariant, and $J$-translates of the faces cover the space with bounded multiplicity. This needs checking against the proof of S37383.

**The remaining wall.** In the normal form ($T$ linearly independent, $v\perp\mathrm{span}\,T$), a near sum of norm at most $C\|v\|$ does not contradict anything. Two ways forward:
- **Drop move.** Replace $u$ by $u-f$. This removes the whole ball $N$ at error $\|v\|+\|f\|$. Over many stages the error would compound, unless the dropped near sums are nearly orthogonal (for example localised on disjoint pieces of support) so that their squares add.
- **Conditioning.** If the near terms have Gram least eigenvalue $\lambda$, then $\|c_N\|^2\le C\|v\|^2/\lambda$. That is the rank-extent wall again.

**Next.**
- Card Lemma $Q_\eta$ (proved, then refereed).
- Check step 3 of S37383 in norm form.
- Decide whether drop moves can be charged so that the squared errors add, for example via $v\perp\mathrm{span}\,T$ and the orthogonality of the face restrictions.

## Log

- Run 120: claim opened (draft PR 215). Section 02 compares the exact superlinear engine at $k=2$ with the robust linear engine of S0062. Isotropic averaging extends from one term's group to any common stabilizer group of a cluster ("group kill"). Two gaps remain: (G1) one Pauli versus a group, and (G2) optimality. Next: S37384 and S36372.
- Run 121: (G1) closes (section 03). Lemma R, a robust R5 move averaged over the common stabilizer group of a cluster, costs relative error $\frac b{b-2}(1-\beta)^{-1}$ per stage, $\beta=(D+1)2^{-D}$. By [[S37381]] the exact clusters already have $D\ge\pi_u-\mathrm{cd}_u$, so asking $D\ge2\log_2m+2$ costs only an additive $2\log_2m$. What is left is (G2), a robust closure lemma replacing [[S37383]], with normal form $v\perp\mathrm{span}\,T$. Next: card Lemma R and its descent corollary as one proved card plus a reduction, send them to a referee, and start on (G2).
- Run 122: carded Lemma R as [[S47300]] (proof `02-proof-S47300.md`), and a fresh referee confirmed it (`03-referee-S47300.md`, Correct). There was no duplicate: no card states a robust or approximate R5 move. S47300 does not move the frontier on its own; it is the robust half of the descent. Next: (G2), the robust closure lemma, in the normal form $v\perp\mathrm{span}\,T$.
- Run 123: section 04. Lemma Q ([[S36820]]) is robust at no cost in the threshold, because the uncertainty step in [[S2303]](2) is an $\ell^2/\ell^\infty$ statement: Lemma $Q_\eta$ gives $\|f+\sum c_jg_j\|^2\ge(1-\theta)\|f\|^2$. In the closure this bounds the near sum by $C\|v\|$ instead of forcing it to vanish. What remains is to turn a small near sum into progress: a drop move with squared errors adding, or conditioning, which is the rank-extent wall. Next: card $Q_\eta$, check step 3 of [[S37383]] in norm form.
