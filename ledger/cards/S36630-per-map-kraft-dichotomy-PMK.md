---
id: S36630
aliases: [S36630]
kind: lemma
title: per-map Kraft dichotomy PMK - after any stabilizer map, either the low-Schmidt survivors alone have at least chi(L psi) members or they carry the Kraft rank mass 2^rho / B_*(h), h the number of high survivors
status: proved
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S35900, S36590]
assumes: []
concludes: []
related: [S35902, S36593, S36633, S36634]
proofs: [attacks/round55-beyond-linear/04-global-count.md, attacks/round55-beyond-linear/05-referee-04.md]
referees: []
superseded_by:
tags: [operator-picture, NORM-BASED, survival-count, second-layer, round55]
lean:
statement_sha: 262af2aad5bb58c3
---

## Statement

Let $\psi=\sum_{s\in T}c_ss$ with $T$ a finite multiset of stabilizer states on $n$ qubits, let $\mathcal L\in\mathcal M(k_0,k_1)$ (as in [[S36590]]) act on $n$ qubits with uncontracted set $X^c$ and $\mathcal L\psi\ne0$, let $T_{\mathcal L}=\{s\in T:\mathcal Ls\ne0\}$, let $S$ be a cut of $X^c$, $\rho\ge0$, $R=\operatorname{rank}_S(\mathcal L\psi)$, $\ell=\#\{s\in T_{\mathcal L}:r_S(\mathcal Ls)<\rho\}$ and $h=|T_{\mathcal L}|-\ell$, where $r_S$ is the Schmidt exponent across $S$. If $h\ge1$, then $\ell\ge\chi(\mathcal L\psi)$ or $R+\sum_{s\in T_{\mathcal L},\,r_S(\mathcal Ls)<\rho}2^{r_S(\mathcal Ls)}\ge2^\rho/\mathcal B_*(h)$, with $\mathcal B_*$ as in [[S35900]]. If $h=0$, then $\ell\ge\chi(\mathcal L\psi)$.

## Description

Lemma 4 of the line-04 file, carded by its referee so that reductions can cite it. Each $\mathcal Ls$ is $0$ or a nonzero multiple of a stabilizer state, so the survivors decompose $\mathcal L\psi$. If the high part $H=\sum_{r_S\ge\rho}c_s\mathrm{Op}_S(\mathcal Ls)$ vanishes, the low survivors decompose $\mathcal L\psi$. Otherwise pad the cut to $n':n'$. The nonzero high terms (at most $h$) are scaled partial Cliffords of corank $\le n'-\lceil\rho\rceil$. S35900 gives $\mathrm{sr}(H)\ge2^\rho/\mathcal B_*(h)$ ($\mathcal B_*$ nondecreasing), while $\operatorname{rank}H\le R$ plus the low rank mass. NORM-BASED. Coefficient-free as a constraint, so it applies to configurations (the PMK condition of Q-SK, [[S36633]]). The demand uses the number $h$ of high survivors, not $|T|$, which avoids the slip S1 of round 54's S35902 Description.

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 1.4, Lemma 4; check in `attacks/round55-beyond-linear/05-referee-04.md`, Section 1.4. Depends on S35900 (round 54, refereed Correct in `attacks/round54-second-layer/05-referee-04.md`, not yet in the ledger).

## History

- 2026-11-22 created in round 55 by the referee of line 04 (file 05), from the line's Lemma 4, with the $h=0$ case made explicit.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
