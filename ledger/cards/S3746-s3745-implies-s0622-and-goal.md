---
id: S3746
aliases: [S3746]
kind: theorem
title: S3745 (terminal subcube form) implies chi(D^n_k) > n^2.1, S0622 and S0023
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0623, S3744, S4147]
assumes: [S3745]
concludes: [S0622, S0023]
related: [S3552, S3551]
proofs: [attacks/round35-repair/succ-13-15-note.md#s3746]
referees: [attacks/round37-referee/referee-R04.md]
superseded_by:
tags: [reduction, Dicke, super-quadratic, subcube-cascade, s0622, s0023]
lean:
statement_sha: 20ea7b5f7ddb1117
---

## Statement

If Conjecture [[S3745]] holds, then at its $k\in\{5,7\}$ one has $\chi(D^n_k)>n^{2.1}$ for all sufficiently large $n$, establishing Conjecture [[S0622]] and, by [[S0623]], Conjecture [[S0023]].

## Description

Replaces the refuted reduction [[S3552]]. Assume $M=\chi(D^n_k)\le n^{2.1}$. Then [[S3744]] gives $M^{R+1}D_k(T_*)\ge\delta_0(3\delta_0)^R\binom nk(1-k^2/n')$, with $n'>T_*\to\infty$ and $D_k(T_*)=O_k((\log n)^k)$ by [[S3220]](1). So $M\ge c\,(n/\log n)^{k/(R+1)}$, with exponent $5/2$ at $(5,1)$ and $7/3$ at $(7,2)$, which exceeds $n^{2.1}$ for large $n$.

## Evidence

Proof in `attacks/round35-repair/succ-13-15-note.md`, section S3746.

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as a successor of S3552.
- 2026-10-30 attacks/round36-referee/Z7-report.md: uses only $D_k(T_*)=O_k((\log n)^k)$, clause 1 of S3220, which stands as S4147(1).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R04.md`): Correct. S3744 times $M^R$, $n'>T_*\ge\log_2\binom nk$, S4147(1), and $5/2,\,7/3>2.1$ give the contradiction with thresholds uniform in the decomposition; S0623 finishes. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
