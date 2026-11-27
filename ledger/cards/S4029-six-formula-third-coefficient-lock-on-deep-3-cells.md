---
id: S4029
aliases: [S4029]
kind: lemma
title: Six-formula lock of the third coefficient on deep 3-cells modulo varpi to the power minus e_3 plus 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S4028, S4080]
assumes: []
concludes: []
related: [S3246, S4026, S4027, S2622]
proofs: [attacks/round35-repair/W2-L-note.md#s4029]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, deep-3-cell, coefficient-locking]
lean:
statement_sha: 8655681561af419c
---

## Statement

In the setting of [[S2401]], let all pieces of $H_{\mathrm{deep}}$ be $\varpi^3$-normalized by [[S2342]](1), and let $T=\{l_1,l_2,l_3\}\in\binom{H_{\mathrm{deep}}}3$ have $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, $e_1=e_2>e_3\ge e_{\mathrm{sh}}+2$, $\delta:=e_1-e_3$. Write $c_j=c_{l_j}$, and at $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ put $\rho:=\overline{\tau_{l_1}(x)}\tau_{l_2}(x)$, $\sigma:=\overline{\tau_{l_1}(x)}\tau_{l_3}(x)$. Then, modulo $\varpi^{-(e_3-2)}R$,
$$c_3\equiv\omega\,(c_1+\rho c_2),\qquad\omega:=\begin{cases}1&\sigma\in\{\pm1\},\\i&\sigma\in\{\pm i\}.\end{cases}$$
Here $\rho=-1$ if $\delta\ge3$, $\rho=1$ if $\delta=2$, and if $\delta=1$ either $\rho=i$ with $\omega=1$ or $\rho=-i$ with $\omega=i$. So $c_3$ is congruent to one of
$$c_1-c_2,\quad i(c_1-c_2),\quad c_1+c_2,\quad i(c_1+c_2),\quad c_1+ic_2,\quad ic_1+c_2.$$

## Description

Corrected form of S3246 clause 1. The sealed four-element set omits $i(c_1-c_2)$ and $c_1+c_2$. Both occur: $\delta=3$, $r_{l_1}-r_{l_2}=i$, $\sigma=-i$ gives $c_3=-i(c_1-c_2)$ outside the sealed set, and $\delta=2$ with $r_{l_1}\not\equiv r_{l_2}\pmod\varpi$ has $\sigma=\pm1$ (S4027). The sealed "anchor phase alignment" is a hypothesis that S2641 does not supply: S2641(1) says nothing on $\tau_{l_3}$, and S2641(2) is false. Which of the two values holds at $\delta\ge2$ is determined by the coefficients alone: $\sigma\equiv\varpi^{e_3}(c_1+\rho c_2)\pmod{\varpi^2}$.

Clause 2 of S3246 has no successor. It dropped the superset hypothesis and the condition on $T_*$ of S2622(2) (R20's counterexample has $g_{T'}^H=x_2$); with them restored it is S2622(2) followed by S2622(3), so a user cites S2622.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4029.
- `attacks/round35-repair/referee-R20.md`, S3246.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3246 clause 1.
- 2026-10-30 attacks/round36-referee/Z1-report.md: phases $\rho$ are S4080(2), (3), (4a).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. $c_1+\rho c_2+\sigma c_3\in\varpi^{-(e_3-2)}R$ and $2c_3\in\varpi^{-(e_3-2)}R$ give the congruence; $\rho$, $\sigma$ from S4080 and S4028, recomputed; all six values follow. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
