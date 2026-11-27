---
id: S34555
aliases: [S34555]
kind: conjecture
title: collective rigidity CR(c, eps) - every optimal decomposition of D^n_3 with fewer than c n^2 terms has a non-diagonal Pauli shared by at least eps n terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S34101, S34104, S34220, S34221, S34553, S34556, S33281, S33803]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, diversity, collective, open]
lean:
statement_sha: 210e88b18f7590dd
---

## Statement

There are $c,\epsilon>0$ and $n_0$ such that for every $n\ge n_0$ and every set $T$ of $\chi(D^n_3)$ stabilizer states with $\delta_{n,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$: if $|T|<cn^2$, then some Hermitian Pauli operator $Q$ with nonzero $X$-part and some $\lambda\in\{\pm1\}$ satisfy $|\{s\in T:Qs=\lambda s\}|\ge\epsilon n$.

## Description

The collective step that [[S34220]] (W$_\epsilon$) is missing, stated absolutely: a small optimal decomposition must share one non-diagonal Pauli among $\epsilon n$ terms. No comparison with $\chi(D^{n-5}_3)$ appears. Equivalent to the quadratic third layer: [[S34556]] proves CR $\Rightarrow\chi(D^n_3)\ge\min(c,\frac\epsilon{10})n^2-O(1)$ (the strongly diverse case is exactly where CR is used, and there the diversity bound of [[S34101]](a) is automatic), and conversely a quadratic lower bound makes CR vacuous for every smaller $c$. Implied by W$_\epsilon$ via [[S34221]], hence by TD$^\star$ ([[S34104]], [[S34222]]); unlike W$_\epsilon$ it is not pointwise in $n$ (late slow windows are allowed), and whether it is strictly weaker is unknown.

Known instances of the mechanism: aligned or sieve pieces of a single term through a common direction share one Pauli ([[S34553]]); phase-coherent families share $U_v$ among all terms whose direction space contains $v$ (route file, Proposition 1.9). Tile packings share $X_aX_b$ among about $\frac n5$ terms (line 46, Section 1.6). The fractional odd-Hamming system of [[S33951]] is diverse at weight $n-2$, so CR cannot be proved from covering, restriction and sharing constraints; a proof must use exact cancellation on $E=\Lambda_7\cup\Lambda_{11}\cup\cdots$, at points of large multiplicity.

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Sections 1.6, 1.7 and 2.

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
