---
id: S33371
aliases: [S33371]
kind: lemma
title: number of n-qubit stabilizer states orthogonal to a 2^j-dimensional stabilizer code, and the frame operator of those states
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S33372, S33373]
proofs: [attacks/round52-first-rungs/18-theorem-A-general-a.md]
referees: [attacks/round52-first-rungs/26-referee-18.md]
superseded_by:
tags: [stabilizer, counting, structure]
lean:
statement_sha: a731913f9fea28fa
---

## Statement

Let $N_k=2^k\prod_{i=1}^k(2^i+1)$ and let $V$ be a stabilizer code of dimension $2^j$ on $n\ge j$ qubits. (a) Exactly $N_j\prod_{k=j+2}^{n+1}(2^k+1)$ stabilizer states (up to phase) are not orthogonal to $V$; so the fraction orthogonal to $V$ is $P^{(j)}_n=\frac{2^{n-j}-1}{2^{n-j}(2^{j+1}+1)}<\frac1{2^{j+1}+1}$. In particular a fixed stabilizer state is orthogonal to exactly $(2^n-1)\prod_{k=2}^n(2^k+1)$ stabilizer states. (b) Summing over normalised representatives, $\sum_\beta|\beta\rangle\langle\beta|=\frac{N_n}{2^n}\mathbb 1$ and $\sum_{\beta\perp V}|\beta\rangle\langle\beta|=\frac{N_n}{2^n(2^{j+1}+1)}(\mathbb 1-\Pi_V)$.

## Description

Route file Section 1.3 (Lemma 2). (a) by the recursion over the first qubit: every stabilizer state is $|0\rangle\beta'$, $|1\rangle\beta'$ or $(|0\rangle\beta'+\omega|1\rangle\beta'')/\sqrt2$ with $\beta''$ in the stabilizer basis of $\beta'$; for $V=|0\rangle\otimes V'$ this gives $M_n=(2^{n+1}+1)M_{n-1}$ for the non-orthogonal count. At $j=0$ the count $\prod_{k=2}^{n+1}(2^k+1)$ is also the $q$-binomial identity $\sum_k\binom nk_22^{\binom k2}4^k=\prod_{i<n}(1+4\cdot2^i)$. (b) by Clifford invariance: the operator commutes with the Cliffords preserving $V$, whose commutant is spanned by $\Pi_V$ and $\mathbb 1-\Pi_V$. Limits: the orthogonal fraction tends to $\frac13$ for a single state and to $\frac1{2^{j+1}+1}$ for fixed $j$. Used in [[S33372]] (exact charging rates) and [[S33373]] (the cap).

## Evidence

`attacks/round52-first-rungs/18-theorem-A-general-a.md`, Section 1.3. Checks: $n=1,2,3,4$, $j=0$: $1,15,315,11475$ orthogonal (the $15$ agrees with the referee count in `06-referee-01.md` Section 3.2); $j=n-1$: $N_{n-1}$ (the complementary code).

## History

- 2026-11-21 created in round 52 (wave 2b) by line 18.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/26-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
