---
id: S34254
aliases: [S34254]
kind: proposition
title: strong diversity is a row bound on squared overlaps - a strongly K-diverse set has sum over s' of |<s,s'>|^2 at most K - 1 + |T| 2^(-d_s)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34250]
assumes: []
concludes: []
related: [S34101, S34104, S34220, S34256]
proofs: [attacks/round52-first-rungs/52-cancellation-rigidity.md]
referees: [attacks/round52-first-rungs/60-referee-52.md]
superseded_by:
tags: [structure, diversity, overlap, gram]
lean:
statement_sha: d4e8a369071ac4dc
---

## Statement

Let $T$ be a finite set of normalised stabilizer states on $n$ qubits such that for every Hermitian Pauli operator $Q$ with nonzero $X$-part and each $\lambda\in\{\pm1\}$ at most $K$ elements $s\in T$ satisfy $Qs=\lambda s$. Then for every $s\in T$, with $d_s$ the dimension of its support,
$$\sum_{s'\in T\setminus\{s\}}|\langle s,s'\rangle|^2\le(K-1)(1-2^{-d_s})+|T|\,2^{-d_s}.$$

## Description

Double counting: each of the $2^n-2^{n-d_s}$ non-diagonal elements of $\mathrm{Stab}(s)$ stabilizes at most $K-1$ other elements of $T$, and by [[S34250]](b),(c) a non-orthogonal $s'$ shares exactly $2^n(|\langle s,s'\rangle|^2-2^{D_F-d_s-d_{s'}})$ of them, with $2^{D_F-d_s-d_{s'}}\le2^{-d_s}$.

Reading. The strong diversity of [[S34104]], which by [[S34101]] holds for every near-optimal decomposition of $D^n_3$ in a counterexample to [[S34220]] with $K\approx\epsilon n$, is (up to the diagonal correction) pairwise-overlap data, a row bound on the squared Gram matrix. Round 21 found that pairwise overlaps cannot decide capture questions at the second layer; so diversity combined with pairwise rigidity ([[S34251]], [[S34253]], [[S34256]]) cannot give the window growth [[S34220]] without a collective step. An aligned partner ($\rho=0$) covering a fraction $\varphi$ of $A_s$ contributes $\varphi|F|/|A_{s'}|$: with $K=\epsilon n$ the bound does not restrict the junk cancellation of a single term.

## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Section 1.6 (Proposition 1.11) and Section 1.7, item 1.

## History

- 2026-11-22 created in round 52 by line 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/60-referee-52.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
