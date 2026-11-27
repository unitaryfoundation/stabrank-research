---
id: S1546
aliases: [S1546]
kind: question
title: Q - does a deep two-strand chain vector have a lossless 0/1 lift with two or more ancillas that is neither a unit-scalar nor a product lift?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0662, S0663, S1320, S1321, S1540]
assumes: []
concludes: []
related: [S1330, S1542, S1543, S1544, S1545, S1322, S0925, S0627, S1329, S2280, S2281, S2282, S2283]
proofs: []
referees: [attacks/round29-depth/50-referee-47.md]
superseded_by:
tags: [question, chain, contraction, lift, 0/1-target, round29]
lean:
statement_sha: ec8dde5eff1fc283
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with $L\ge1$ levels, $M=4L+2$, and $c\in L_V$ with $\chi(c)=M$ and $e^{\min}(V,c)=2L+2$. Is there, for some $k\ge2$ and some stabilizer state $\varphi$ on $k$ ancillas, a $0/1$ vector $\tilde t$ on $n+k$ qubits with $\Phi_\varphi\tilde t=c$ and $\chi(\tilde t)=M$? Smallest case: $L=1$, $k=2$ ($7$ qubits), $\varphi=(1,1,1,1)$.

## Description

What remains of [[S1330]] after route 47: one ancilla is excluded for every lift type ([[S1543]]), and for any $k$ unit-scalar (graph) lifts ([[S1542]]) and product lifts in the piece basis ([[S1544]]) are excluded. A yes for one $L\ge3$ gives $A_{01}(M)\ge2L+2>2\log_2M$ ([[S1321]]); yes for infinitely many $L$ refutes [[S0925]] and [[S0627]]. A weaker positive answer matters for [[S0925]] alone (route 46): a $0/1$ $\tilde t$ with $\chi(\tilde t)=M$ in an $M$-dimensional lifted span, even with $\chi(c)<M$, gives a rank-attaining span of depth $\ge e^{\min}(V,c)$ by [[S1320]](2); route 47's results exclude only $\chi(c)=M$. At $k=2$ the value reduction no longer helps: full-depth vectors with values in $\{0,\dots,4\}$ survive every explicit decomposition found ([[S1545]]). A lossless lift decomposes $\tilde t=\sum_l\gamma_l\tilde r_l$ with $\Phi\tilde r_l=\sigma_lr_l$ for a ray basis $(r_l)$ of a rank-attaining span of $c$; when that span is $V$ (for instance when $V$ is the unique rank-attaining span, as for the vectors of [[S0381]]) [[S1541]] gives $v(\gamma_l)<0$ for all $l$, so every point of $\bigcup_l\mathrm{supp}\,\tilde r_l$ is covered at least twice. Sketch of the local picture: at the two-piece points of levels $<L$ the coordinates have valuation $\le-3$, which (absent cancelling fibres) forces the two fibres to be proportional and $c(x)\in\{0\}\cup\mu_4\varpi^j$; at the leaves ($v\in\{-1,-2\}$) and at points with cancelling fibres nothing is forced, so a lossless mixed lift would have to be built there. A search would choose, for each of the $M$ rays, a lift with any $\sigma_l$ (menu of [[S1329]] extended to $k=2$) and backtrack on the pointwise constraint $\tilde t\in\{0,1\}$; any hit still needs $\chi(c)=M$, which no current tool certifies.

## Evidence

- `attacks/round29-depth/47-lossless-lifts.md` Sections 5, 6.

## History

- 2026-10-10 created in round 29 by route 47.
- 2026-10-10 refereed by round 29 route 50 (`attacks/round29-depth/50-referee-47.md` Section 7): well-posed, stays `stated`; the smallest test ($L=1$, $k=2$, $7$ qubits, $\varphi=\mathbf 1$) is meaningful (the value reduction leaves $1080$ and $188$ depth-$4$ vectors with edge bound $\ge6$ on the two $L=1$ chains). Title "graph" changed to "unit-scalar" (route 46 naming); Description: "for all $L$" to "for infinitely many $L$", the S0925 variant, and the covering claim restricted to decompositions in $V$. Statement unchanged.
- 2026-10-10 partly answered by round 30 route 04 (`attacks/round30-structure/04-mixed-lifts.md`, refereed by route 19): No at L=1 with two ancillas for every functional and every lift in V ([[S1681]], via [[S1680]]); No at L=1 with three ancillas through 1 ([[S1684]]); No for twist lifts with any k ([[S1683]]). Per-z solutions include block twists ([[S1682]]). Stays stated.
- 2026-10-14 progress in round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Sections 2-3, S2280-S2283): proved via the 2-adic mod-varpi indicator cascade and direction-space decoupling that k_0(z)=0 forces complete support preservation supp(o_l)=A_l across all M=4L+2 pieces, eliminating off-support Walsh shifts and proving unconditional lossiness whenever gamma or n^j_a lies outside {0} u mu_4 varpi^{{0,..,2k}}.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
