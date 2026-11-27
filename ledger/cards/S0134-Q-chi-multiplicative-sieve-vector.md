---
id: S0134
aliases: [S0134]
kind: question
title: Q: is chi multiplicative on tensor powers of the mod-4 sieve vector 1{|x| = 1 mod 4}?
status: stated
priority: parked
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0125]
related: [S0105, S0131, S0133]
proofs: []
referees: []
superseded_by:
tags: [exact, rigid, open, tensor]
statement_sha: 12bb4b71c5c6637a
---

## Statement

With $t_2=\mathbf 1_{\{|x|\equiv1\ (4)\}}$ on $n_0\ge4$ qubits ($\chi(t_2)=2$): is $\chi(t_2^{\otimes m})=2^m$ for all $m$, and more generally is every sub-sum of the product decomposition $t_2^{\otimes m}=2^{-m}\sum_{\epsilon}\bigotimes_j s_{\epsilon_j}$ ($s_0=\mathbf 1_{\mathrm{odd}}$, $s_1=(-1)^{e_2}\mathbf 1_{\mathrm{odd}}$) rank-attaining?

## Description

If yes, the rigid sieve tower [[S0125]] is a rank-attaining decomposition of depth $2\log_2M$ in which no exchange is possible and which termwise projections cannot see ([[S0133]]); its exchange-minimal depth over **other** optimal spans, $e^{\min}(t_2^{\otimes m})$, would still be open (round 25 route 01 Cor 5.2 shows the analogous drop at $M=2$ for a different vector). If no, minimality already excludes the simplest rigid deep span. The case $m=2$ is a finite computation for route 05 (ground truth); the general question is about multiplicativity of $\chi$ for a non-stabilizer vector with a rigid optimal span, where the usual failure of multiplicativity (QPG) comes from non-product optimal spans.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Prop 5.1, Question 5.2.

- 2026-10-06 round 28 route 03: the case $m=2$ is answered **yes** for every $n_0\ge4$: $\chi(t_2^{\otimes2})=4$ ([[S0581]], via $\chi(u'\otimes u)=4$, [[S0580]], slice lemma [[S0373]] plus the two rank-attaining spans of $u'\otimes u'$, [[S0583]]). So the sieve tower square is rank-attaining; its exchange-minimal depth over other optimal spans is $0$ for $n_0\le6$ and open for $n_0\ge7$ ([[S0588]]). The general $m$ and the sub-sum clause stay open. `attacks/round28-amax/03-target-relative.md` §3.

## History

- 2026-10-02 created in round 25 by agent 02.
- 2026-10-05 claimed by round 26 route 01 (`attacks/round26-towers/00-brief.md`).
- 2026-10-06 $m=2$ answered yes by S0581 (round 28 route 03); question kept open for $m\ge3$ and for the sub-sum clause.
- 2026-10-12 coordinator (ledger review): the round-26 claim lapsed (no route has worked on it since 2026-10-06); status reset to stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
