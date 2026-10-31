---
id: S0210
aliases: [S0210]
kind: proposition
title: Z_i dichotomy: a rank-attaining decomposition of the layer with Z_i-invariant span exists iff chi(D^n_5) = chi(D^(n-1)_5) + chi(D^(n-1)_4)
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0004, S0041, S0200, S0201, S4221]
related: [S0018, S0211]
proofs: [attacks/round25-exchange/06-projections.md]
referees: [attacks/round26-towers/06-referee-r25-06.md]
superseded_by: S4225
tags: [exact, Dicke, projection, exchange]
statement_sha: 770434680576bb55
---

## Statement

For every $i\le n$ exactly one holds: (1) $\chi(D^n_5)=\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$, and then rank-attaining decompositions of $\mathbf 1_{\Lambda_5}$ with $Z_i$-invariant span exist, and over such decompositions the minimal depth equals $\max(e^{\min}(D^{n-1}_5),e^{\min}(D^{n-1}_4))$; (2) $\chi(D^n_5)<\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$, and then no rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ has $Z_i$-invariant span, i.e. every one has $\dim(V\cap Z_iV)<M$. The same dichotomy holds for every Pauli $P$ with the targets $\Pi_{\pm P}\mathbf 1_{\Lambda_5}$.

## Description

[[S0203]] applied to the full web with $P=Z_i$ ($\Pi_{\pm Z_i}\mathbf 1_{\Lambda_5}$ are the two restricted layers). Subadditivity always holds; strictness ([[S0211]]) would say the simplest invariant structure is never available and exchange must be sought in proper sub-webs.

## Evidence

`attacks/round25-exchange/06-projections.md` Cor 3.5.

## History

- 2026-10-02 created in round 25 by agent 06.
- 2026-10-06 coordinator review (round 26 close): referee pointer corrected to the merged file `06-referee-r25-06.md` (the A/B/C parts were concatenated into it). Note: that referee report was produced with sub-agents, against the brief; treat as a lighter referee.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N58.md`): Overclaimed. $Z_i$ statement holds after a depth repair. For non-$Z$ Pauli the depth equality in "same dichotomy" is unproved: Cor 3.2 gives only $+2$, and the analogue fails for $t=\lvert0\rangle+2\lvert1\rangle$, $P=X$. |
- 2026-10-31 Overclaimed: depth equality unproved for $P$ with nonzero $X$-part (attacks/round36-referee/referee-N58.md). True part is S4225; see attacks/round36-referee/Y6-report.md.
