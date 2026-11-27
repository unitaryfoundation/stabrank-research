---
id: S4380
aliases: [S4380]
kind: proposition
title: The 21 absolute profiles of primitive nullvectors of rank-6 sign sets at M=7
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S3401, S3788]
assumes: []
concludes: []
related: [S3400, S4381, S4382]
proofs: [attacks/round38-prove/P07-note.md#sec-5]
referees: [attacks/round38-prove/referee-Q13.md]
superseded_by:
tags: [round38, single-flat, M7, nullspace-classification]
lean:
statement_sha: dd73f47d4334a226
---

## Statement

For $w\in\mathbb Z^7$ let $Q_w=\{v\in\{1\}\times\{\pm1\}^6:v\cdot w=0\}$. The primitive $w$ with $(1,\dots,1)\in Q_w$ and $\mathrm{rank}\,Q_w=6$, sorted by $(|w_1|,\dots,|w_7|)$, have exactly the following 21 profiles, with $|Q_w|$ as shown:

| profile | $|Q_w|$ | profile | $|Q_w|$ | profile | $|Q_w|$ |
|---|---|---|---|---|---|
| $(0,0,0,0,0,1,1)$ | $32$ | $(1,1,1,1,1,1,2)$ | $15$ | $(1,1,1,2,2,2,5)$ | $6$ |
| $(0,0,0,1,1,1,1)$ | $24$ | $(1,1,1,1,1,1,4)$ | $6$ | $(1,1,1,2,2,3,4)$ | $8$ |
| $(0,0,1,1,1,1,2)$ | $16$ | $(1,1,1,1,1,2,3)$ | $11$ | $(1,1,1,2,3,3,5)$ | $6$ |
| $(0,1,1,1,1,1,1)$ | $20$ | $(1,1,1,1,2,2,2)$ | $12$ | $(1,1,2,2,2,3,3)$ | $8$ |
| $(0,1,1,1,1,1,3)$ | $10$ | $(1,1,1,1,2,2,4)$ | $8$ | $(1,1,2,2,3,3,4)$ | $7$ |
| $(0,1,1,1,1,2,2)$ | $14$ | $(1,1,1,1,2,3,3)$ | $9$ | $(1,1,2,2,3,4,5)$ | $6$ |
| $(0,1,1,1,2,2,3)$ | $10$ | $(1,1,1,1,3,3,4)$ | $6$ | $(1,1,1,2,2,2,3)$ | $10$ |

## Description

Successor of S3400(1), and the hand proof that replaces the enumeration of $\binom{63}{5}$ subsets, which never ran. What was wrong with the root: profiles are not $\mathrm{Sym}_7$-orbits; $(0,1,1,1,1,2,2)$ and $(0,1,1,1,2,2,3)$ each hold two classes of signed vectors. The profile list of route 08 Table 1 is right.

Proof: zero coordinates reduce to S3788. For full support, S3401(2) and Cauchy-Binet give $|w_l|\le5$, $\sum w_l^2\le114$. Exactly two odd entries force a relation modulo 4. That leaves 116 multisets, and the note disposes of each: size, residues modulo 3 and 5, or the listed rows. The 14 survivors have kernel $\mathbb Qw$ by direct solution.

Every profile has $\min_{w_l\ne0}|w_l|=1$ and an even number of odd entries.

## Evidence

- `attacks/round38-prove/P07-note.md`, section 5.
- `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`, Table 1.

## History

- 2026-10-31 created in round 38 by agent P07, successor of S3400(1).
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q13.md`): Minor. All 116 multisets re-enumerated, every disposition redone, 14 survivors rank 6, every $|Q_w|$ recounted. Only slip: S3401(2) is sealed for submatrices of $N^{\mathbb R}_{F_0}$; its proof covers any sign matrix. |
- 2026-10-31 attacks/round38-prove/P07-report.md: successor of S3400(1); the 21 absolute profiles by hand.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
