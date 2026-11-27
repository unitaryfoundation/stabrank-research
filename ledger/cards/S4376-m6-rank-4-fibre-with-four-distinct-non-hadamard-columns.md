---
id: S4376
aliases: [S4376]
kind: proposition
title: Single-flat log law at M=6 with a rank-4 fibre of four distinct non-Hadamard columns
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S2462, S3790, S4375]
assumes: []
concludes: []
related: [S2465, S3792, S3793, S4373, S2107]
proofs: [attacks/round38-prove/P06-note.md#s2465]
referees: [attacks/round38-prove/referee-Q12.md]
superseded_by:
tags: [round38, single-flat, m6, mod2-fibre, rank-4]
lean:
statement_sha: e0d7b4fe7044fc9d
---

## Statement

Let $V$ be spanned by $6$ independent Clifford phases on $A$, with mod-2 fibres as in S2462. Suppose some fibre $F$ has rank $4$ and $N^{\mathbb R}_F$ has exactly four distinct columns, and that these columns do not form a Hadamard matrix on four rows. Then $a_{\max}(V)\le e_B(V)\le6$.

## Description

Partial result on Case 3 of S2465: a case of $\rho_{\max}\le4$ with a proof, and it needs no stabilizer state outside the basis.

Proof: after normalising, alternative 1 of S3790 gives $2c'\in R^6$ for the coefficients on four column representatives, where $t'=t-c_{b_1}S_1-c_{b_2}S_2$ and $S_j$ is the difference of two phases equal on $F$. Then $2c_{b_1}S_1+2c_{b_2}S_2$ is integral, and S4375 gives $\varpi^6c_{b_j}\in R$.

Not covered: rank-4 fibres with five or six distinct columns, $H_4$-fibres (where S3790 gives only $\varpi^4$ on $c'$), and $\rho_{\max}\le3$. See the missing lemma in `attacks/round38-prove/P06-note.md`.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S2465.

## History

- 2026-10-31 created in round 38 by agent P06, partial result on S2465.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q12.md`): Correct. Hypothesis excludes alternative 2 of S3790; alternative 1 gives $2c'\in R^6$; S4375 applied to $(2c_{b_1},2c_{b_2})$ gives $\varpi^6c_{b_j}\in R$. Normalisation keeps $L_B$ and $\mu_4$ values. |
- 2026-10-31 Created in round 38: $M=6$ with a rank-4 fibre of four distinct non-Hadamard columns; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
