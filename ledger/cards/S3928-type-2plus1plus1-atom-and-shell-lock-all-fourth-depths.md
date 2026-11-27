---
id: S3928
aliases: [S3928]
kind: proposition
title: Atom and shell lock of Type 2+1+1 deep 4-cells for every fourth depth, with extinction at gap at least 3 on linked leaders
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342]
assumes: []
concludes: []
related: [S3089, S3660, S3661, S3664, S3667, S2683]
proofs: [attacks/round35-repair/W2-H-note.md#sec-3, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-101]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [2-adic, 4-cell, type-2plus1plus1, shell-lock, successor]
lean:
statement_sha: dd1a96647473b8b1
---

## Statement

In the setting of S2240, let $Q=\{l_1,l_2,l_3,l_4\}\subseteq H_{\mathrm{deep}}$ with $c_{l_j}=\varpi^{-e_{l_j}}(1+\varpi^3r_{l_j})$, $r_{l_j}\in R$, $e_{l_1}=e_{l_2}=:e_1\ge e_{\mathrm{sh}}+3$ and $e_1>e_{l_3}>e_{l_4}$. Let $x\in C_Q^{\mathrm{deep}}\setminus U_{\le T_*}$, $\zeta:=\tau_{l_2}(x)\overline{\tau_{l_1}(x)}$, $\delta_{13}:=e_1-e_{l_3}$. Then $\zeta=-1$ if $\delta_{13}\ge3$, $\zeta=+1$ if $\delta_{13}=2$, $\zeta\in\{+i,-i\}$ if $\delta_{13}=1$, and $v_\varpi(c_{l_1}+\zeta c_{l_2})=-e_{l_3}$. In particular, if $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$ then $\delta_{13}\in\{1,2\}$.

## Description

Successor of S3089 clause 2, stating route 40 Theorem 10.1(2). S3660, S3661 give the stronger lock of $\tau_{l_4}$, but need $e_{l_4}\ge e_{\mathrm{sh}}+3$. This card covers every $e_{l_4}\ge e_{\mathrm{sh}}+1$.

What was wrong with S3089. Clause 2 says $\Omega_Q^\circ\subset\Lambda_k$ whenever $e_1-e_3\ge2$ and $e_{\mathrm{diff}}\ne e_3$, forgetting the atom $\zeta=+1$ of gap 2. Counterexample in `attacks/round35-repair/referee-R15.md`: depths $(6,6,4,1)$, a pure off-layer point, $\zeta=+1$. Clause 3 fails at $\varpi^{-e}(-3,1,1,1)$ with equal phases: no cancelling pairs, no quartet. Clause 1(b) requires $e_{\mathrm{diff}}=e_3$ and $e_3-1=e_{\mathrm{diff}}$ together. The ranges of clauses 2, 3 are below the route's.

The other parts of route Theorem 10.1 are carded, so S3089 has no further successor. Part (1), linked Type $(2+2)$ cells: S2683(3b), S3664(2)-(3), and $\Delta=0$ by S3667. Part (3), Type $(4)$: dual parity is S2683(2), pair cancellation is S3667. The route's "connecting $\{l_3,l_4\}$" enlarges the graph; S3667 has it as a hypothesis on $d$.

Proof. S2240(1) gives $t\in\varpi^{-e_{\mathrm{sh}}}R$ for the sum over $Q$. Scaling by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$, mod $\varpi^3$ one gets $1+\zeta+\varpi^{\delta_{13}}w_3+y\equiv0$ with $w_3\in\mu_4$, $y\in\varpi^{\delta_{13}+1}R$; this fixes $\zeta$ as in S3927. Then $(c_{l_1}+\zeta c_{l_2})\tau_{l_1}(x)=t-c_{l_3}\tau_{l_3}(x)-c_{l_4}\tau_{l_4}(x)$ has valuation exactly $-e_{l_3}$. If $\delta_{13}\ge3$ this gives $-v_\varpi(c_{l_1}-c_{l_2})=e_{l_3}>e_{\mathrm{sh}}$.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 3.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3089 clause 2.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. Same reduction with a fourth term of valuation $>\delta_{13}$; $e_{l_3}>e_{l_4}$ and $e_{l_3}>e_{\mathrm{sh}}$ give the valuation; the "in particular" follows. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
