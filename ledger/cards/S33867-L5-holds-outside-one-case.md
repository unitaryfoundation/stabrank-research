---
id: S33867
aliases: [S33867]
kind: proposition
title: a 3-dim subspace V of the 4-qubit odd sector through W_4 holding five stabilizer states, any three independent, must vanish nowhere on the odd strings, meet the weight-one span only in C W_4, contain at least three full-support states and no pairs of types (D1), (D3)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33865]
related: [S33866, S33868, S33870]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/49-referee-41.md]
superseded_by:
tags: [W-state, product-class, structure, exact-values]
lean:
statement_sha: 44f340624b628156
---

## Statement

Let $V$ be a $3$-dimensional subspace of the span $\mathcal O_4$ of the odd-weight basis states of $4$ qubits, with $W_4\in V$, and suppose $V$ contains five stabilizer states $\lambda_1,\dots,\lambda_5$, any three of which are linearly independent. Then:
- for every odd string $x$ some $v\in V$ has $v(x)\ne0$;
- $V\cap\operatorname{span}\{|e_1\rangle,\dots,|e_4\rangle\}=\mathbb CW_4$;
- no two of the $\lambda_k$ form a decomposition of type (D1) or (D3) of [[S33865]];
- at least three of the $\lambda_k$ have support equal to all eight odd strings;
- the others (at most two) have pairwise disjoint, nonempty sets of weight-three zeros.

## Description

Line 41, Lemma 7: the finite lemma L5 of [[S33866]], proved except in one case, and the remaining case is [[S33868]].

Three tools:
- (F1) at most two of the $\lambda_k$ vanish at any point where $V$ does not vanish identically;
- (F2) two states $\lambda,\mu$ that are not a two-term decomposition of $W_4$ give $V=\operatorname{span}\{\lambda,\mu,W_4\}$, so $V$ vanishes off $\operatorname{supp}\lambda\cup\operatorname{supp}\mu\cup E_4$;
- (F3) the classification [[S33865]].

How the cases are excluded:
- If $j$ weight-three strings lie in the support of $V$, the cases $j=0,1,3$ die by counting supports, and $j=2$ dies by (F2).
- At $j=4$ with $\dim(V\cap\mathbb C^{E_4})=2$, the full-support states share one junk vector. Their frames are $\varphi_0\odot\varepsilon$ with $\varepsilon$ among the eight even sign vectors $\pm h_0,\dots,\pm h_3$ (rows of the Hadamard matrix), and an affine plane holds at most four of these. Each sub-case then yields a dependent triple.
- With a (D3) pair, a direct computation on the plane $P_4$ and a translation argument in the square $\{\pm1,\pm i\}$ force a dependent triple.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.5 (Lemma 7 and proof).

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/49-referee-41.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
