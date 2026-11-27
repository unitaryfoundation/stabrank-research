---
id: S33924
aliases: [S33924]
kind: proposition
title: zero-point inequality for the pencil sigma(b) - a minimal family of excess e < B has its r coefficient zeros at Q(i)-points, at most e-1 at each stabilizer point and at most e - ex_phi elsewhere; B + e <= 6(e-1) + sum (e - ex_phi)^+, i.e. the defect sum of the exceptional set is >= sigma(b)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0316, S0335, S33120, S33342, S33921]
related: [S33460, S33461, S33344, S33925, S33927, S33130]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md]
referees: [attacks/round52-first-rungs/48-referee-43.md]
superseded_by:
tags: [W-state, magic-qubit, pencil, genericity, lower-bound]
lean:
statement_sha: 458b461c35d9f41e
---

## Statement

Let $b\ge3$, $B=\lceil b/2\rceil$, $\sigma(b)=B+e$ with $e<B$, and let $F$ be a minimal family for $\mathbb C^2\otimes W_b$ with coefficient functionals $c_j$ ([[S33921]]). Let $p_j\in\mathbb P^1$ be the zero of $c_j$, $z_p=\#\{j:p_j=p\}$ and $\mathrm{ex}_p=\kappa_p(b)-B$. Then every $p_j$ is $\mathbb Q(i)$-rational, $\sum_pz_p=\sigma(b)$, $z_p\le e-\mathrm{ex}_p$ for all $p$, and $z_p\le e-1$ at the six stabilizer points. Hence $B+e\le6(e-1)+\sum_{p}(e-\mathrm{ex}_p)^+$, the sum over non-stabilizer $\mathbb Q(i)$-points. In particular $\sigma(b)\ge B+2$; if $\sigma(b)=B+2$, the zeros are distinct, at least $B-4$ of them are non-stabilizer points $\varphi$ with $\kappa_\varphi(b)=B+1$, and the other $B+1$ terms at each zero form a rigid decomposition there; if $\sigma(b)=B+e$, at least $(B-5e+6)/(e-1)$ non-stabilizer $\mathbb Q(i)$-points have $\kappa_\varphi(b)\le\sigma(b)-1$.

## Description

The terms with $c_j(p)\ne0$ decompose $p\otimes W_b$. At a stabilizer point with $z_p=e$ the complementary $B$ terms are optimal, [[S0316]] aligns them with $p$, and contracting $p^\perp\otimes W_b$ leaves $W_b$ in the span of $e<B$ states. Equivalent form: with $E_b=\{\varphi:\kappa_\varphi(b)<\sigma(b)\}$ (finite, [[S0335]]), $\sum_{p\in E_b}(\sigma(b)-\kappa_p(b)-[p\ \text{stabilizer}])\ge\sigma(b)$. Recovers [[S33460]] (case $e=1$ is impossible). The $T$ point is never a zero ([[S33461]]). What it cannot do: bound the number of cheap non-stabilizer rational points at one $b$. Rigidity bites only at stabilizer points. Reduction to a counting statement: [[S33925]].

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Proposition 43.6 and the defect-sum paragraph.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/48-referee-43.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
