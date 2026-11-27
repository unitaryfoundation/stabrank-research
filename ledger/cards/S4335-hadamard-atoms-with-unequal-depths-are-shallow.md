---
id: S4335
aliases: [S4335]
kind: lemma
title: A Hadamard atom of a 4-cell has equal depths or all depths at most e_sh+2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2343, S3622, S3623, S3624, S3626, S2940]
assumes: []
concludes: []
related: [S3265, S2943, S4331]
proofs: [attacks/round38-prove/P02-note.md#s4335]
referees: [attacks/round38-prove/referee-Q04.md]
superseded_by:
tags: [Dicke, 4-cells, hadamard, depth, successor, round38]
lean:
statement_sha: 6df96a21ad9d22a1
---

## Statement

In the setting of [[S3622]] with $m=4$ and all $c_l\in\mathbb Q(i)^\times$, let $(Q,a)$ be a Hadamard atom. Then either the four depths $-v_\varpi(c_l)$, $l\in Q$, are equal, or $-v_\varpi(c_l)\le e_{\mathrm{sh}}+2$ for all $l\in Q$. Consequently, in the setting of [[S3624]] with $\mu_0=4$, a 4-cell $Q$ whose four depths are not all equal and which has an active atom outside $\mathcal H_4$ satisfies $\dim A_Q\le T_*(e_{\mathrm{sh}}+2)+\Delta_4+3$.

## Description

The true content of the depth sentence of [[S3265]](1) when its Types are read as valuation Types. Depths $e_{\mathrm{sh}}+3$ and $e_{\mathrm{sh}}+4$ on a Hadamard atom occur only with four equal depths, that is in Type $(4)$ of [[S2943]]. [[S3626]] gives the cap at $T_*(e_{\mathrm{sh}}+4)$ for all Hadamard atoms; this card removes the cells with unequal depths from that case. With classes in place of valuations the sentence is false: Example D of the note is a Hadamard atom at depth $4$, four equal depths, $q_1\equiv q_2$, $q_3\equiv q_4$.

Proof idea: on a Hadamard atom the solution of [[S3622]] is unique, so it is $c|_Q$. Inverting the $4\times4$ Hadamard matrix writes $c_l$, up to units, as $\frac14\varpi^{-e_{\mathrm{sh}}}s_l$ with $s_l\in R$ all congruent mod $2$. If one $s_l$ has valuation at most $1$, all have the same valuation.

Unequal depths do occur: $e_{\mathrm{sh}}=0$, coefficients $(\frac12,\frac12,\varpi^{-1},\varpi^{-1})$ give the values $2-i,i,0,0$ on the Hadamard rows.

## Evidence

`attacks/round38-prove/P02-note.md`, section S4335.

## History

- 2026-10-31 created in round 38 by agent P02 for the depth clause of S3265.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q04.md`): Correct. Inversion gives $\varpi^{e_{\mathrm{sh}}}\eta_lc_l=\frac14s_l$, all $s_l$ congruent mod $\varpi^2$. On a Hadamard atom $f=c$, so $e(Q,a)\le e_{\mathrm{sh}}+2$ by S2343(2), S3623; non-Hadamard is S3626. |
- 2026-10-31 Created in round 38 for the depth clause of S3265: Hadamard atoms with unequal depths have depth at most $e_{\mathrm{sh}}+2$; see attacks/round38-prove/P02-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
