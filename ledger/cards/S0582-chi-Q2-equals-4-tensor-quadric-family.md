---
id: S0582
aliases: [S0582]
kind: theorem
title: chi(Q_2) = 4 for the tensor quadric Hadamard family (S0170 open clause at d = 2, tensor case)
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0001, S0378, S0581]
related: [S0170, S0171, S0134]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md, attacks/round36-referee/referee-N39.md]
superseded_by:
tags: [exact, quadric, tensor, tower]
statement_sha: 4d10d37a55098543
---

## Statement

Let $q_1,q_2$ be quadratic forms of alternating rank $2k\ge6$ on disjoint blocks of $2k$ variables (so every nontrivial combination has alternating rank $\ge6>4$, the hypothesis of [[S0170]] at $d=2$), and $Q_2=\mathbf 1_{\{q_1=0\}}\otimes\mathbf 1_{\{q_2=0\}}$. Then $\chi(Q_2)=4=2^d$, so the quadric Hadamard decomposition $Q_2=\frac14\sum_\epsilon(-1)^{\epsilon\cdot q}\mathbf 1$ of [[S0170]] is rank-attaining and has depth $4$ in a single valuation class.

## Description

Each factor $\mathbf 1_{\{q=0\}}$ with $q$ hyperbolic of rank $2k\ge4$ restricts to $u=\mathbf 1_{\{|y|\le1\}}$ on the 3-flat spanned by $e_1,e_2,e_1+e_2+e_3+e_4$ (round 26 route 01 Lemma 4.1: $q(b_i)=0$ and all polar values equal $1$, so $q|_F=e_2(y)$). Restricting factorwise ([[S0378]], general clause) gives $\chi(Q_2)\ge\chi(u\otimes u)=4$ ([[S0581]]); the product of the two rank-2 decompositions gives $\le4$. This settles the open clause "$\chi(Q)=2^d$" of [[S0170]] for $d=2$ in the tensor case only; the non-tensor pencils on $\mathbb F_2^6$ (alternating rank 6 for all three members, $|Z|\in\{10,14,18,22\}$) remain a 6-qubit question, and $d\ge3$ is open.

## Evidence

`attacks/round28-amax/03-target-relative.md` Theorem 3.4.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`). The route's proof is written for the hyperbolic normal form; the Statement allows any nondegenerate quadratic form on the $2k$-block, which follows by the same flat inside an $H\perp H$ summand (Witt index $\ge k-1\ge2$ for $k\ge3$).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N39.md`): Minor. Route covers hyperbolic forms only; sealed text also allows elliptic ones; repaired by an $H\perp H$ summand for $k\ge3$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
