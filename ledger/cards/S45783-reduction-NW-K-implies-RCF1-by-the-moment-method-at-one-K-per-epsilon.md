---
id: S45783
aliases: [S45783]
kind: theorem
title: reduction - NW_K (S45782) implies RCF1 (S45543), by the moment method of S45544 run at the single value K = 3/epsilon^2 for each epsilon
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-doubling
uses: []
assumes: [S45782]
concludes: [S45543]
related: [S45544, S45540, S45781]
proofs: [attacks/auto-S45540-doubling/README.md#02-nwk-implies-rcf1]
referees: [attacks/auto-S45540-doubling/referees.md#s45783]
superseded_by:
tags: [reduction, reed-muller, fidelity, phase-state]
lean:
statement_sha: bcfc3be3f75d9dd4
---

## Statement

If [[S45782]] (NW_K) holds, then [[S45543]] (RCF1) holds: for $p$ of degree at most $3$ whose cubic coefficients are independent uniform bits, and every $\epsilon>0$, $\Pr[F(u_p)>2^{-(1-\epsilon)n}]\to0$ as $n\to\infty$.

## Description

**Proof** (`README.md#02-nwk-implies-rcf1`). This is the proof of [[S45544]] with $\gamma$ replaced by $\gamma_K$ at $K=3/\epsilon^2$.
- NW enters that proof only at the end of its Step 3, for weights $w\le2t\le Kd$ in dimension $d>\epsilon n$, and in Step 4, through $q=C_K\sqrt{2t}\,2^{-(1/2-\gamma)d}\le1/2$.
- Both uses take one $K$, fixed by $\epsilon$. So $\gamma_K<1/2$ suffices.

**Why it is needed.** NW, the hypothesis of [[S45544]], is false ([[S45781]]), so S45544 is now vacuous. This card keeps the route to RCF1 open through the weaker hypothesis.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent D (claim S45540, PR 175, run 33).
- 2026-12-03 refereed by a fresh-context referee (`referees.md`, section 03): Correct. Status refereed.
