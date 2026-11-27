---
id: S33190
aliases: [S33190]
kind: lemma
title: code steps, corrected - k terms with pairwise commuting Lagrangian elements whose X-parts are linearly independent and restrict to a distance-3 code on m qubits give |T| >= chi(D^(n-m)_2) + k
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373]
related: [S33095, S33093, S33191, S33192, S33193, S32862]
proofs: [attacks/round52-first-rungs/12-superadditivity.md, attacks/round52-first-rungs/21-referee-12.md]
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, technique, row-step]
lean:
statement_sha: 491220411dda06bd
---

## Statement

Let $T$ be a finite set of stabilizer states on $n$ qubits whose span contains $\delta_n=\sum_{|x|=2}|x\rangle$. Suppose there are $P\subseteq[n]$ with $|P|=m$, distinct $s_1,\dots,s_k\in T$, and pairwise commuting Hermitian Pauli operators $\sigma_1,\dots,\sigma_k$ with $\sigma_is_i=\pm s_i$ and $X$-parts $u_1,\dots,u_k\in\mathbb F_2^n$, such that for every nonempty $S\subseteq\{1,\dots,k\}$ the vector $\sum_{i\in S}u_i$ has at least three ones in $P$. Then $|T|\ge\chi(D^{n-m}_2)+k$ (with $\chi(D^j_2)=0$ for $j\le1$).

## Description

Corrects [[S33095]], whose hypothesis ("every nonzero $u$ in the span of $u_1,\dots,u_k$ has three ones in $P$") allows dependent $X$-parts; then some product $\sigma_S$ is diagonal and leaves junk on the slice. Counterexample to S33095 as stated: $n=5$, the optimal decomposition $\delta_5=\frac12(\mathbf 1_{E_5}-(-1)^{e_2}\mathbf 1_{E_5})$, $u_1=u_2=11110$, $\sigma_1=X^{u}$, $\sigma_2=X^uZ^u$, $P=\{1,2,3\}$: all hypotheses hold and S33095 would give $|T|\ge3$. The condition here is equivalent to: the $u_i$ are linearly independent and every nonzero vector of their span has three ones in $P$; then the $u_i|_P$ span a binary $[m,k,\ge3]$ code, so $k\le m-\lceil\log_2(m+1)\rceil$.

Proof (that of `12`, Lemma 5, now complete). $\Phi=R_P\prod_i\frac12(1+\epsilon_i\sigma_i)$ with $\epsilon_i$ minus the eigenvalue of $s_i$ and $R_P$ the restriction to $x_P=0$; the factors commute, so $\Phi s_i=0$, and $\Phi$ maps stabilizer states to stabilizer states or $0$. Expanding, every summand with $S\ne\emptyset$ is a phase times a Pauli with $X$-part $u_S\ne0$ having three ones in $P$, so on the slice it sees $\delta_n(x+u_S)=0$; hence $\Phi\delta_n=2^{-k}\delta_{n-m}$, in the span of at most $|T|-k$ stabilizer states. The case $k=1$, $m=3$ is [[S33093]]. With dependent data the bound holds with $k$ replaced by $\dim\operatorname{span}\{u_i\}$.

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.6 (Lemma 5); `attacks/round52-first-rungs/21-referee-12.md`, Section 6.1 (the gap, the counterexample, the fix).

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 21 as the corrected form of [[S33095]] (proposed: S33095 status refuted, `superseded_by: S33190`).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
