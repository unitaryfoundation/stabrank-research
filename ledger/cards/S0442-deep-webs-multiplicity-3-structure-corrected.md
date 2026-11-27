---
id: S0442
aliases: [S0442]
kind: proposition
title: structure of deep webs of multiplicity at most 3, corrected: exact 2-cover top level, same-flat pairs, compressibility of pairs
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0142, S0144, S0100, S4224]
related: [S0146, S0147, S0383, S0055]
proofs: [attacks/round26-towers/05-referee-r25-03.md]
referees: [attacks/round36-referee/referee-N96.md]
superseded_by:
tags: [exact, 2-adic, exchange]
statement_sha: d891cfd82bb943d0
---

## Statement

Let $W$ be a family of independent stabilizer pieces $s_l=\tau_l\mathbf 1_{A_l}$ with coefficients $b_l$, $v(b_l)<0$ for all $l\in W$, integral sum $t_W=\sum_Wb_ls_l$, multiplicity $\mu_W\le3$ and depth $e$, and let $W^{(1)}=\{l:v(b_l)=-e\}$. Then:
(1) at every point of $\bigcup_WA_l$ exactly two pieces attain the minimal valuation, and a third piece, if any, has strictly larger valuation;
(2) $W^{(1)}$ is an exact $2$-cover of its support, so each $A_l$, $l\in W^{(1)}$, is the disjoint union of the flats $A_l\cap A_{l'}$, $l'\in W^{(1)}\setminus\{l\}$;
(3) if $e\ge3$ and $l,l'\in W^{(1)}$ share a point lying in no third piece, then at every shared point where $\rho=\overline{\tau_l}\tau_{l'}$ takes a different value, a (unique) third piece has valuation exactly $-e+1$ or $-e+2$;
(4) if $\{l,l'\}$ is a connected component of size $2$ of the $2$-cover, then $A_l=A_{l'}=:A$ and $b_ls_l+b_{l'}s_{l'}=b_l\tau_l(1+c\rho)\mathbf 1_A$ with $c=b_{l'}/b_l$ a unit; this sum is proportional to a stabilizer state (the pair is compressible, [[S0142]](b)) iff $(1+c\rho)\mathbf 1_A$ is a multiple of a stabilizer state; if $\rho=\pm(-1)^q$ is real and $1+c\rho_0=0$ for a value $\rho_0$ of $\rho$, the sum equals $2b_l\tau_l\mathbf 1_{A\cap\{\rho\ne\rho_0\}}$ and is compressible iff $A\cap\{\rho\ne\rho_0\}$ is a flat; neither the realness of $\rho$ nor the exact vanishing $1+c\rho_0=0$ is implied by the hypotheses;
(5) if $\mu_W\le2$ then $e\le2$.

## Description

Corrected successor of [[S0146]] (round 25 route 03, Prop 2.7). Items (1), (2), (3), (5) are those of S0146. Item (4) of S0146 claimed that the pair sum is supported on a level set of $\rho$ and is compressible iff $\rho=\pm(-1)^q$ with a flat level set. All three parts fail. A depth-2 pair with $c=-1+\varpi^3$ has a full-support sum. The depth-1 pair $\{\mathbf 1,i^x\}$ on $\mathbb F_2$ has a stabilizer sum with non-real ratio. In the deep chain with the coefficient of $P_L$ raised by an integer (route 02, [[S0383]], where the result is even rank-attaining), the top pair has a real ratio with flat level sets $X_L,Y_L$ but a full-support sum of two different moduli. Deep cancellation holds only modulo a power of $\varpi$, so pairs with flat level sets and inexact cancellation are part of the $K=3$ residual, not only quadric chains ([[S0147]]).

## Evidence

`attacks/round26-towers/05-referee-r25-03.md` §9; `scripts/r26_05_counterexamples.py` Part C; route 02 `attacks/round26-towers/02-tall-towers.md` §1 (perturbed chain).

## History

- 2026-10-05 created in round 26 by route 05 (referee of round 25 route 03), superseding S0146.
- 2026-10-10 item (5) independently re-proved and refereed in two forms in round 30: [[S1920]] (local deep-web form) and [[S1900]] (basis form).
- 2026-10-30 Edge S0110 dropped: section 9 of the round 26 referee proves (1)-(5) from S0144, S0441, S0142, S0053, and (4) directly; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N96.md`): Correct. (1)-(4) direct, both examples in (4) checked; (3) has $v(t)\ge0>m+\delta$, so it escapes the S0441 failure; (5) re-proved below. |
- 2026-10-31 Per attacks/round36-referee/referee-N96.md, S0100 is invoked and not otherwise reached; there is no rigidity hypothesis, and sealed S0053 does not state the general lemma.
- 2026-10-31 Edge S0441 re-pointed to S4224: (3) has $v(t)\ge0>m+\delta$, the subcase in which exactly holds; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
