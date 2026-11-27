---
id: S3872
aliases: [S3872]
kind: theorem
title: 2-term cell congruence on a phase atom, parity lock at depth e_sh+2, phase lock at depth e_sh+3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S3870, S3871]
related: [S3001, S2401, S2403, S3266]
proofs: [attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N82.md]
superseded_by:
tags: [project-b, phase-atom, parity-locking]
statement_sha: 31608cdcc16647dc
---

## Statement

In the setting of [[S3870]], let $\{l_1,l_2\}$ be a leader pair, $l_3\in H_{\mathrm{deep}}\setminus\{l_1,l_2\}$, $T=\{l_1,l_2,l_3\}$, $\zeta\in\mu_4$, $S:=\Omega_T^\circ\cap Q_{12}(\zeta)\ne\emptyset$, and $w(x):=\overline{\tau_{l_1}(x)}\tau_{l_3}(x)$. Then:

1. $e_3=e_{12}(\zeta)$, and $\hat c_{12}(\zeta)+w(x)c_{l_3}\in\varpi^{-e_{\mathrm{sh}}}R$ for every $x\in S$.
2. If $e_3\ge e_{\mathrm{sh}}+2$, then $\lambda_{l_1}\oplus\lambda_{l_3}$ is constant on $S$.
3. If $e_3\ge e_{\mathrm{sh}}+3$, then $w$ is constant on $S$.

## Description

Successor of the three bullets of S3001(1), with the thresholds raised.

What was wrong. S3001 locks the parity for every $e_3\ge e_{\mathrm{sh}}+1$ and the phase for every $e_3\ge e_{\mathrm{sh}}+2$. The route's step "reducing modulo $\varpi$ fixes $\bar\tau_{l_1}\tau_{l_3}$" is false: all of $\mu_4$ is $1$ mod $\varpi$; mod $\varpi^2$ sees the parity, mod $\varpi^3$ the element. R11's counterexamples: at $e_{\mathrm{sh}}=0$, $e_3=1$, $c=(\varpi^{-2},-\varpi^{-2},\varpi^{-1})$, $\tau_1\equiv i$, $\tau_2\equiv-1$, $\tau_3=i\cdot i^y$ gives $\mathbf 1_{\{y=0\}}$ on a flat with parities both occurring; at $e_3=2$, $c=(\varpi^{-3},-\varpi^{-3},\varpi^{-2})$, $\tau_1\equiv-1$, $\tau_2\equiv-i$, $\tau_3=i(-1)^y$ has the same parity and two phases. So the thresholds in 2 and 3 are sharp.

Proof. For $x\in S$, $T_{\mathrm{deep}}(x)=T$ and $x\notin U_{\le T_*}$, so by [[S2240]](1) and [[S3871]], $\hat c_{12}(\zeta)\tau_{l_1}(x)+c_{l_3}\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\overline{\tau_{l_1}(x)}$. Since $e_3\ge e_{\mathrm{sh}}+1$, ultrametricity forces $e_{12}(\zeta)=e_3$. For $x,x'\in S$, subtracting gives $(w(x)-w(x'))c_{l_3}\in\varpi^{-e_{\mathrm{sh}}}R$, so $w(x)=w(x')$ or $v_\varpi(w(x)-w(x'))\ge e_3-e_{\mathrm{sh}}$. For distinct elements of $\mu_4$ this valuation is $1$ if the ratio is $\pm i$ and $2$ if it is $-1$. The ratio is $\pm i$ exactly when the parities of $\lambda_{l_1}\oplus\lambda_{l_3}$ differ.

Consequences. By [[S3871]], the value $e_3=e_{12}(\zeta)$ determines the atom: $\Omega_T^\circ\subseteq H_{12}^{\mathrm{odd}}$ if $e_1-e_3=1$, $\Omega_T^\circ\subseteq Q_{12}(-\zeta_{12})$ if $e_1-e_3=2$, $\Omega_T^\circ\subseteq Q_{12}(\zeta_{12})$ and $e_3=e_{\mathrm{diff}}$ if $e_1-e_3\ge3$. The last two are in S2403 for $e_1\ge e_{\mathrm{sh}}+3$. So S3001's "single ambient subflat for $\delta\ge2$" holds for $e_3\ge e_{\mathrm{sh}}+2$, not below. Multiplying 1 by $\bar w(x)$ gives the coefficient congruence $c_{l_3}\equiv-\overline{w(x)}\hat c_{12}(\zeta)\pmod{\varpi^{-e_{\mathrm{sh}}}R}$.

Reader of S3265, S3266: "one parity per atom" is available only from depth $e_{\mathrm{sh}}+2$.

## Evidence

W2-E-note section 5. R11 note on S3001.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of the bullets of S3001(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N82.md`): Correct. S2240(1) and S3871 give the congruence, ultrametricity gives $e_3=e_{12}(\zeta)$, two points give $v_\varpi(w-w')\ge e_3-e_{\mathrm{sh}}$, and $w^2$ records the parity. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
