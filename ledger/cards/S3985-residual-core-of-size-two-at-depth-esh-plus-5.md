---
id: S3985
aliases: [S3985]
kind: theorem
title: Residual phantom-reduced core of size two forces equal depth, and anti-alignment from depth e_sh + 5
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S2880, S3983]
assumes: []
concludes: []
related: [S3166, S3978]
proofs: [attacks/round35-repair/W2-J-note.md#sec-6]
referees: [attacks/round36-referee/referee-N91.md]
superseded_by:
tags: [round35, Dicke, pair-exchange, residual-phantom-cluster, depth-threshold]
lean:
statement_sha: 155e38ddae5dc6c3
---

## Statement

In the setting of [[S3983]], let $T_{\mathrm{deep}}^{\mathrm{red}}=\{l_1,l_2\}$ and $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$. Then $e_{\mathcal K(l_1)}=e_{\mathcal K(l_2)}=:e$. If $e\ge e_{\mathrm{sh}}+5$, then $\tau_{l_1}+\tau_{l_2}=0$ on $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$. If moreover $\mathcal K(l_1)=\mathcal K(l_2)$, then $(C_T^{\mathrm{deep}}\setminus U_{\le T_*})\cap\Delta_3(H_{\mathrm{deep}})=\emptyset$.

## Description

Corrects [[S3166]](2c), which claims the last conclusion from $e\ge e_{\mathrm{sh}}+4$. The proof there reduces modulo $\varpi^2$ and reads $\tau_{l_1}+\tau_{l_2}=0$, but $v_\varpi(\tau_{l_1}+\tau_{l_2})\ge2$ also allows $\tau_{l_1}=\tau_{l_2}$, since $v_\varpi(2)=2$.

The threshold is sharp. Referee R18's example: $e_{\mathrm{sh}}=0$, $n=14$, $k=2$, $T_*=11$; the 91 singletons with coefficient 1; $W=\{x_{14}=0\}$, $W_0=W\cap\{x_{13}=0\}$; pieces $\varpi^{-4}\mathbf 1_W$, $\varpi^{-4}(-1)^{x_{13}}\mathbf 1_W$, $\varpi^{-2}i\,\mathbf 1_{W_0}$. Then $\mathcal K=\{l_1,l_2\}$, $e=4$, and $r_{\mathrm{deep}}(0)=2\varpi^{-4}=-\frac12\ne0$ with $0\in\Delta_3$.

Consequence: S3388(2), which eliminates every single-component core of size two with no depth condition, cannot rest on this card below depth $e_{\mathrm{sh}}+5$.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 6; counterexample in `attacks/round35-repair/referee-R18.md`, S3166.

## History

- 2026-10-30 created in round 35 by agent W2-J as corrected form of S3166(2c).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N91.md`): Correct. S3983 and S2880(1) put the two-term sum in $\varpi^{-(e_{\mathrm{sh}}+2)}R$; strict triangle forces equal depth; at $e\ge e_{\mathrm{sh}}+5$ the sum lies in $\varpi^3R$, so it vanishes; equal roots give $r_{\mathrm{deep}
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
