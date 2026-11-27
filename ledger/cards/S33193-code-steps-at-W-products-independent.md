---
id: S33193
aliases: [S33193]
kind: proposition
title: code steps at W_a x W_b, corrected - independent R-side X-parts of distance 2 give gamma(a,b) >= gamma(a,b-m) + k; at a = 3, rate above 5/6 fails for infinitely many b
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0301, S0350, S33190]
related: [S33098, S0363, S0364, S0366, S33191]
proofs: [attacks/round52-first-rungs/12-superadditivity.md, attacks/round52-first-rungs/21-referee-12.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, row-step, barrier]
lean:
statement_sha: a35936fed207f8fe
---

## Statement

Let $T$ be a finite set of stabilizer states whose span contains $\psi_{a,b}=W_a\otimes W_b$ (qubits $L\sqcup R$, $|R|=b$). (i) If there are $P\subseteq R$ with $|P|=m$, distinct $s_1,\dots,s_k\in T$ and pairwise commuting Hermitian Paulis $\sigma_i$ with $\sigma_is_i=\pm s_i$ and $X$-parts $u_i$ such that for every nonempty $S\subseteq\{1,\dots,k\}$ the vector $\sum_{i\in S}u_i$ has at least two ones in $P$, then $|T|\ge\gamma(a,b-m)+k$ ($\gamma(a,0)=0$). (ii) For every $m\ge7$ there are infinitely many $b$ such that no optimal decomposition of $\psi_{3,b}$ contains such data with $k=m-1$.

## Description

Corrects [[S33098]], whose condition ("every nonzero vector of the span") allows dependent $X$-parts. Counterexample to S33098(i) as stated: $\psi_{1,3}=\frac12(|1\rangle\otimes\mathbf 1_{O_3}+|1\rangle\otimes v)$, $v=(-1)^{\binom{|x|}2}\mathbf 1_{O_3}$, with $\sigma_1=X^{110}$, $\sigma_2=X^{110}Z^{001}$ on $R$, $P=\{1,2\}$: the hypotheses hold and S33098(i) would give $|T|\ge\gamma(1,1)+2=3$ for a two-term decomposition; the product $\sigma_1\sigma_2=Z^{001}$ leaves junk that cancels the image. Proof of (i) here: the map of [[S33190]] with distance $2$; on $x_P=0$ every $x+u_S$, $S\ne\emptyset$, has $R$-weight $\ge2$, so the image of $\psi_{a,b}$ is $2^{-k}\psi_{a,b-m}$. The case $(m,k)=(2,1)$ is the row step $\gamma(a,b)\ge\gamma(a,b-2)+1$ ([[S0364]], [[S0363]], [[S0366]]). (ii): with $k=m-1$ the $u_i|_P$ span the even-weight code of $P$; if such data existed in some optimal decomposition for all large $b$, (i) would give $\gamma(3,b)\ge\gamma(3,b-m)+m-1$, so $\lambda(3)\ge\frac{m-1}m>\frac56$, against [[S0350]]. Calibration for [[S33191]].

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.8 (Proposition 7); `attacks/round52-first-rungs/21-referee-12.md`, Section 6.3.

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 21 as the corrected form of [[S33098]] (proposed: S33098 status refuted, `superseded_by: S33193`).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
