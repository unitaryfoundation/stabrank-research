---
id: S4071
aliases: [S4071]
kind: lemma
title: Z4-character pullback of a stabilizer state on the mod-2 image is a stabilizer state on the flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2160]
assumes: []
concludes: []
related: [S2900, S4070, S2902]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, mod2-fibre, character-rays, successor]
lean:
statement_sha: 6e148cf1f261e9da
---

## Statement

In the setting of [[S2160]], with $g_1=\mathbf 1_A$ and $V=\mathrm{span}_{\mathbb Q(i)}B$, let $\bar s\in\Sigma(W)$ be a unit-entry stabilizer state on $W$ and let $\tilde\alpha\in\mathbb Z_4^{M-1}$. Then $\psi(x):=\bar s(L(x))\,i^{\tilde\alpha\cdot u(x)}$ is a stabilizer state on $A$. Consequently, if $c\in\mathbb Q(i)^M$ satisfies $\sum_{l=1}^Mc_lg_l=\psi$ on $A$, then $\psi\in\Sigma(V)$ and $\sum_lc_lg_l\in L_S(V)$.

## Description

Clause (4) of S2900, unchanged. S2902 Case C names it. Not affected by the failure of S2900(3), because $\psi$ is defined on all of $A$.

Proof. $\bar s\circ L$ has flat support $L^{-1}(\mathrm{supp}\,\bar s)$, non-empty as $L$ maps onto $W$, and a Clifford phase there, since $L$ is linear. Each $i^{\tilde\alpha_lu_l}$ is a Clifford phase, with mod-2 part $(\tilde\alpha_l\bmod2)\ell_l$. Products of Clifford phases on a flat are Clifford phases, the carry $2b_1b_2$ being twice a quadratic form. The entries of $\psi$ are units on a flat, so $\psi$ is a stabilizer state in the sense of [[S0100]], and it lies in $V$ by hypothesis.

## Evidence

- `attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md`, Lemma 1.1(4), and proof.
- `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md` passed the same text as S2900. `attacks/round35-repair/referee-X3.md`: clauses 1, 2, 4 of S2900 not at issue. Rechecked by hand by agent W3-E.

## History

- 2026-10-30 created in round 35 by agent W3-E, successor of S2900(4).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Minor. Route 31 Lemma 1.1(4) omits the term $2\sum(\tilde\alpha_l\text{ div }2)\ell_l$, so its display fails at $\tilde\alpha_l=2$. Repair: Clifford phases are a multiplicative group, so $\psi$ is one. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
