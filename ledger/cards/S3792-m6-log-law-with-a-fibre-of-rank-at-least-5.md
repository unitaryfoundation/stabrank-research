---
id: S3792
aliases: [S3792]
kind: theorem
title: Single-flat log law at M=6 when some mod-2 fibre has rank at least 5
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2100, S2462, S3788, S3789, S3791]
assumes: []
concludes: []
related: [S2465, S2107, S3793, S3795]
proofs: [attacks/round35-repair/W2-A-note.md#sec-9, attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: [attacks/round37-referee/referee-R05.md]
superseded_by:
tags: [round35, single-flat, m6, log-law, mod2-fibre]
lean:
statement_sha: bf94122a14506095
---

## Statement

Let $V$ be the span of $6$ independent Clifford phases on a single flat $A\cong\mathbb F_2^d$, with mod-2 fibres $F_a$ as in S2462, and suppose $\rho_{\max}=\max_a\mathrm{rank}(N_{F_a})\ge5$. Then $a_{\max}(V)\le6$.

## Description

Partial successor of S2465: Cases 1 and 2 of route 09 Theorem 4.1 with R02's repairs. S2465 itself stays open: route Case 3 ($\rho_{\max}\le4$) has no proof.

What was wrong in the root's proof of these cases. Subcase 2a: "$|S|^2<36$ is not divisible by $32$" is false, and $\min v(S)\le4$ is false, by the family with $S=(4-4i)\mathbf 1_{\{y_1=y_2=\mu=1\}}$, $\min v=5$ (R02). Subcase 2c: $\varpi^2\psi\in L_S(V_4)$ is false for $V_4$ of S0940, and $\psi$ need not be supported on a flat.

The repair: reduce $\varpi^ft=\kappa\psi+\sum d_l\tau_l$ modulo $\varpi$ and $\varpi^2$, using $\tau_l\equiv1+\varpi\ell_l$ (note Lemma 9.1). Either the coefficient drops, or $\mathrm{supp}\,\psi$ is a hyperplane. At $\min v=6$ a hyperplane forces all $\ell_l=0$, a contradiction. In profile $(0,0,1,1,1,1)$ it makes $\psi$ a stabilizer state in $V$.

The proof is organised by $v_2(\det A)$ of S3791, not by the sealed $w'_H$. It uses S3789, not the false sizes of S2463, and $s_{\mathbb R}(6)=6$ from S2100.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 9.
- `attacks/round31-argon/09-single-flat-l1-code-merging.md`, Theorem 4.1, Cases 1, 2.
- `attacks/round35-repair/referee-R02.md`, S2465.

## History

- 2026-10-30 created in round 35 by agent W2-A, partial successor of S2465.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R05.md`): Correct. Rank 6 is S2462(3). In rank 5, every profile and every $k$ of S3791 is covered; Lemma 9.1 and the $m=4,5,6$ branches all check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
