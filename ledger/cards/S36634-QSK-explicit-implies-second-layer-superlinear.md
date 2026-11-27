---
id: S36634
aliases: [S36634]
kind: theorem
title: reduction - Q-SK with explicit values (S36633) implies gamma(m,m) >= m^(1+eps) and chi(D^n_2) >= n^(1+eps/2) for large n, i.e. S1125 (corrected S36595)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0030, S0314, S0320, S36630]
assumes: [S36633]
concludes: [S1125]
related: [S36595, S36593, S36590, S36631, S35907]
proofs: [attacks/round55-beyond-linear/04-global-count.md, attacks/round55-beyond-linear/05-referee-04.md]
referees: []
superseded_by:
tags: [reduction, second-layer, survival-count, NORM-BASED, round55]
lean:
statement_sha: 4528412155dd4746
---

## Statement

If [[S36633]] has a yes-answer with exponent $\epsilon>0$, then $\gamma(m,m)=\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ for all large $m$, and $\chi(D^n_2)\ge n^{1+\epsilon/2}$ for all large $n$.

## Description

Corrected form of S36595: same proof, with the values of S36633 (which makes $v\le\chi$ a proved fact) and with the per-map dichotomy cited as a card. Every stabilizer decomposition $T$ of $W_m\otimes W_m$ is admissible. (SV): for $\mathcal L\in\mathcal M(1,3)$ the survivors with nonzero coefficients decompose $\mathcal L\psi$, so $|T_{\mathcal L}|\ge\chi(\mathcal L\psi)\ge v(\mathcal L)$ (S36633's Description, via [[S0030]] and the odd-parity projector). (PMK): [[S36630]] with $\chi(\mathcal L\psi)\ge v(\mathcal L)$. So $\gamma(m,m)\ge m^{1+\epsilon}$. Then $\chi(D^n_2)\ge\chi(D^{2\lfloor n/2\rfloor}_2)\ge\gamma(\lfloor n/2\rfloor,\lfloor n/2\rfloor)$ by [[S0314]] and [[S0320]], and $\lfloor n/2\rfloor^{1+\epsilon}\ge(n/3)^{1+\epsilon}\ge n^{1+\epsilon/2}$ once $n^{\epsilon/2}\ge3^{1+\epsilon}$. NORM-BASED through S36630, hence through S35900 (round 54, refereed Correct, not yet in the ledger).

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 2, item 2; `attacks/round55-beyond-linear/05-referee-04.md`, Section 1.5(g).

## History

- 2026-11-22 created in round 55 by the referee of line 04 (file 05), correcting S36595 (`uses` += S0314, S36630; assumes the corrected question S36633).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
