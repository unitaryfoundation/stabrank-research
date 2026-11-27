---
id: S3951
aliases: [S3951]
kind: lemma
title: Syndrome rank gives the exact codimension in a sunflower subflat of a flat missing all petals
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2841, S3360]
assumes: []
concludes: []
related: [S3121, S3363, S3950, S3952]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-21]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [round35, Dicke, sunflower-subflat, syndrome-rank, codimension-2-law]
lean:
statement_sha: 74e3a39101690cd0
---

## Statement

In the setting of `S3360` with $p \ge 3$, let $A = \{y \in \mathbb{F}_2^n : My = b\}$ be an affine flat with $A \cap \mathcal{X} = \emptyset$. Put $u_i := M x_i + b$ ($1 \le i \le p$), $\rho := \mathrm{rank}_{\mathbb{F}_2}(u_1, \dots, u_p)$, $\Delta U := \mathrm{span}_{\mathbb{F}_2}\{u_i + u_1 : 2 \le i \le p\}$ and $W := \iota^{-1}(F_p \cap A)$. Then every $u_i$ is non-zero, and
$$W = \Big\{c \in \mathrm{Odd}(\mathbb{F}_2^p) : \sum_{i=1}^p c_i u_i = 0\Big\}.$$
Moreover $F_p \cap A \ne \emptyset \iff u_1 \in \Delta U \iff \dim \Delta U = \rho$, and in that case $\rho \ge 2$ and
$$\mathrm{codim}_{F_p}(F_p \cap A) = \rho, \qquad |F_p \cap A| = 2^{p - 1 - \rho} \le \min\big(2^{p-3},\, 2^{\dim A}\big).$$

## Description

Replaces S3121(1), (2), which is deprecated. The law needs only that $A$ misses the petals, so it is stated for any such flat and no decomposition appears. S3121 applied it to every piece outside $T$, which fails on the deep branch: a shallow piece can contain a petal, so $u_i = 0$ and $\rho$ may be 0 (Ex A of `attacks/round35-repair/referee-R16.md`). By S3950 the hypothesis $A \cap \mathcal{X} = \emptyset$ holds for $A = A_{l'}$, $l' \in \mathcal{E}$, on both branches.

S3363 extends the law to flats containing some petals; it quotes this card for the case $s_l = 0$.

## Evidence

Route 42 Theorem 2.1, proofs of (1), (2): they use only $x_i \notin A_{l'}$. Referee: `attacks/round35-repair/referee-R16.md`, S3121.

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3121(1), (2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Correct. Linear algebra on $\mathrm{Odd}(\mathbb F_2^p)$ re-derived: every equivalence, $\rho\ge2$, the codimension and the size bound hold. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
