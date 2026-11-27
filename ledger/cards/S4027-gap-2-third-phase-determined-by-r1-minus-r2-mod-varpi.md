---
id: S4027
aliases: [S4027]
kind: theorem
title: Gap 2 on a deep 3-cell - the third phase class is decided by r_1 minus r_2 modulo varpi
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S4080]
assumes: []
concludes: []
related: [S2641, S3246, S3001]
proofs: [attacks/round35-repair/W2-L-note.md#s2641]
referees: [attacks/round37-referee/referee-R13.md]
superseded_by:
tags: [round35, deep-3-cell, valuation-gap, phase-locking]
lean:
statement_sha: b107bfad1f6a95be
---

## Statement

In the setting of [[S2401]], let all pieces of $H_{\mathrm{deep}}$ be $\varpi^3$-normalized by [[S2342]](1), $c_l=\varpi^{-e_l}(1+\varpi^3r_l)$, and let $T=\{l_1,l_2,l_3\}\in\binom{H_{\mathrm{deep}}}3$ have $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, $e_1=e_2$, $e_3=e_1-2\ge e_{\mathrm{sh}}+2$. At every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ we have $\tau_{l_2}(x)=\tau_{l_1}(x)$ and:

- if $r_{l_1}\equiv r_{l_2}\pmod\varpi$, then $\tau_{l_3}(x)\in\{\pm i\tau_{l_1}(x)\}$ and $\varpi^{-e_3}(\tau_{l_3}(x)-i\tau_{l_1}(x))\in\varpi^{-(e_3-2)}R$;
- if $r_{l_1}\not\equiv r_{l_2}\pmod\varpi$, then $\tau_{l_3}(x)\in\{\pm\tau_{l_1}(x)\}$ and $\varpi^{-e_3}(\tau_{l_3}(x)-i\tau_{l_1}(x))$ has exact valuation $-(e_3-1)$.

## Description

Corrected form of S2641 clause 2. That clause claims the first alternative always. It is false: at $e_{\mathrm{sh}}=0$, $e_1=e_2=4$, $e_3=2$, $r_{l_1}=1$, $r_{l_2}=r_{l_3}=0$, all phases $i$, the three coefficients sum to $-i$, so the cell sum is $1$ with $\tau_{l_3}=\tau_{l_1}$ (R20; a full decomposition is in the note). The error in route 18: "the only elements of $\mu_4$ congruent to $i\pmod\varpi$ are $\pm i$". All four are.

The quantity $\varpi^{-e_3}(\tau_{l_3}-i\tau_{l_1})$ is the shell-constant sum $\varpi^{-e_1}\Sigma_{e_1}+\varpi^{-e_3}\Sigma_{e_3}$ of S2640. So one step of simultaneous shell subtraction drops the depth to $e_3-2$ only in the first case; in the second it stops at $e_3-1$.

Proof: reduce the cell congruence modulo $\varpi^4$, which is available because $e_1\ge e_{\mathrm{sh}}+4$.

## Evidence

`attacks/round35-repair/W2-L-note.md`, section S4026-S4028, with the counterexample.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S2641 clause 2.
- 2026-10-30 attacks/round36-referee/Z1-report.md: gap 2 phase, S4080(3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R13.md`): Correct. Reduction modulo $\varpi^4$ gives $\rho=1$ and $\sigma-i\equiv\varpi(r_1+r_2)\pmod{\varpi^2}$; both bullets and both valuation claims follow; checked on explicit coefficient triples. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
