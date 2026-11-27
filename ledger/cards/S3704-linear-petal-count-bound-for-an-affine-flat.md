---
id: S3704
aliases: [S3704]
kind: lemma
title: Linear bound on the number of sunflower petals in an affine flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3703]
assumes: []
concludes: []
related: [S3362, S3705]
proofs: [attacks/round35-repair/succ-07-note.md#sec-4]
referees: [attacks/round36-referee/referee-N103.md]
superseded_by:
tags: [round35, Dicke, sunflower, linear-intersection-bound]
lean:
statement_sha: d92117380652c0b6
---

## Statement

In the setting of [[S3703]], with $s_A \ge 0$ allowed and $\dim\emptyset := -1$,
$$|A \cap \mathcal{X}| = s_A \le \dim\big(F_p \cap A^{(k)}\big) + 1 \le \min\big(\dim(A \cap F_p),\ \dim A^{(k)}\big) + 1 \le \dim A + 1.$$
In particular a flat $A$ with $\dim A^{(k)} \le T_*$ contains at most $T_* + 1$ points of $\mathcal{X}$.

## Description

Corrected form of clause (2) of S3362. The sealed chain put $\dim(A \cap F_p) + 1 \le \dim A^{(k)} + 1$, which is false: for $p \ge 3$ and $A = \{x_1, x_1 + x_2 + x_3\}$ one has $\dim(A \cap F_p) = 1$ and $\dim A^{(k)} = 0$. The two quantities are not comparable, so the chain now passes through their common lower bound $\dim(F_p \cap A^{(k)})$. Both end bounds of the sealed chain survive, and those are what downstream cards use.

## Evidence

Proof and counterexample in `attacks/round35-repair/succ-07-note.md` Section 4.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N103.md`): Correct. $F_{I_A}\subseteq F_p\cap A^{(k)}$ of dimension $s_A-1$ from S3703, and $F_p\cap A^{(k)}$ lies in both $A\cap F_p$ and $A^{(k)}$; $s_A=0$ is covered by $\dim\emptyset=-1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
