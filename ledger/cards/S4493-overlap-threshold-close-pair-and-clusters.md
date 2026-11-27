---
id: S4493
aliases: [S4493]
kind: theorem
title: every full-support decomposition of delta_0 has total overlap at least 1 - s 2^(-n), a close pair of rank distance at most 2 log2(2(s-1)), and a merging cluster of at least 1 + (n - log2(2s))/3 terms
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S2300, S2384, S4490]
assumes: []
concludes: []
related: [S2385, S4271, S4492, S4494]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T09.md]
superseded_by:
tags: [full-support, clustering, rank-distance, structure, round39]
lean:
statement_sha: 13bae62bf2c4dd4e
---

## Statement

Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$ with distinct normalised phases of classes $B_j$ ([[S4490]]), $\langle\phi,\phi'\rangle=\mathbb E\bar\phi\phi'$, $L=\log_2(2s)$.

1. $\max_j\sum_{k\ne j}|\langle\phi_j,\phi_k\rangle|\ge1-s2^{-n}$. If $s\le2^{n-1}$, there are $j\ne k$ with $\langle\phi_j,\phi_k\rangle\ne0$ and $\mathrm{rk}(B_j+B_k)\le2\log_2(2(s-1))$.

2. Run the merging of [[S2300]](3) at threshold $(2s)^{-1}$ with no size cap, and let $q$ be the largest final cluster size. Then $q\ge1+(n-L)/3$, and $q\ge1+(n-L)/2$ if all phases are real.

3. For every integer $2\le r\le q$ there is a set $I$ of terms with $r\le|I|\le2r-2$ inside a stabilizer code of dimension at most $(2s)^{4r-6}$.

4. If terms $I$ lie in a stabilizer code of dimension $2^a$, there is a subspace $W\le\mathbb F_2^n$ of codimension $a$ such that $\phi_j\bar\phi_k$ is $W$-periodic for $j,k\in I$. So $\mathrm{rk}(B_j+B_k)\le a$.

## Description

Clause 1 is Gershgorin plus $1=\sum_jc_j\le\sqrt s\|c\|_2$. It is the dispersed regime of S2385 read as a statement on every decomposition. It holds with equality on the norm form [[S4492]]: $\Sigma=1-2^{-c}$. There the rank distance is $n$ and the bound is below $n+2$. So the threshold is exact, and at $s=2^{n/2}$ no pair need be closer than $n$. Below that, $s<n^3$ forces a pair at rank distance at most $6\log_2n+2$.

Clause 2 is the "In particular" clause of [[S2384]], with $r-1=q$ and $g=\delta_0$. Clause 3 is the first moment a cluster of size at least $r$ appears, with [[S2300]](2). Clause 4: the stabilizer group has no nonidentity diagonal element, since it fixes a full-support function. So the $X$-parts form a subspace $W$ of dimension $n-a$, and an element with $X$-part $v$ forces $B_jv$ and $\phi_j(v)$ to be independent of $j\in I$.

Limits. The code bound in clause 3 is vacuous once $(4r-6)L\ge n$. So clauses 3 and 4 carry structure only up to $r\approx n/(4L)$. Above that, clause 2 only says a large cluster exists in the sense of the merging run, whose edges are overlaps of codes, not of phases.

Tests: characters, $q=1$. Tower at $n=2$, $q=2$. Norm form, $q=2^c$.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Section 5.

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T09.md`): Correct. Gershgorin with $\sum_jc_j=1$ is right; S2384 "In particular" applies, even at $q=s$, since it needs no $r\le K$; cluster size and exponent $4r-6$ rederived; clause 4 follows from injective $X$-part and (0.1). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
