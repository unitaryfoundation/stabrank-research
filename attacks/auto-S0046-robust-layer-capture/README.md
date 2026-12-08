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

## Log

- Run 120: claim opened (draft PR 215). Section 02 compares the exact superlinear engine at $k=2$ with the robust linear engine of S0062. Isotropic averaging extends from one term's group to any common stabilizer group of a cluster ("group kill"). Two gaps remain: (G1) one Pauli versus a group, and (G2) optimality. Next: S37384 and S36372.
