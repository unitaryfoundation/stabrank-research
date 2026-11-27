---
id: S0108
aliases: [S0108]
kind: proposition
title: all depth adversaries (deep chain, Hadamard, gadgets, doubling, double Haar, Z4 ladder, pairs) have exchange depth <= 2
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101, S0055, S0039, S4181]
related: [S0109, S0057]
proofs: [attacks/round25-exchange/01-basis-exchange.md, attacks/round23-capture/37-l1peel.md, attacks/round23-capture/47-hyperplanes.md]
referees: [attacks/round25-exchange/08-referee-01.md, attacks/round36-referee/referee-N85.md]
superseded_by:
tags: [exact, 2-adic, exchange, adversaries]
statement_sha: 2874d62a32787a7f
---

## Statement

For the spans $V$ of the following families and their integral targets: the deep chain of [[S0055]] has $L_S(V)=L_V$ and $e^{\min}(V,\mathbf 1_{H_0})=0$ (lattice-maximal basis: the block indicators $\mathbf 1_{H_0},\mathbf 1_{X_t},\mathbf 1_{Y_t}$); the Hadamard span of all functions on a flat has $L_S=L_V$; any span containing a stabilizer target (the $E(6)$ gadget and its tensor powers for $\delta_0$, [[S0039]]) has exchange depth $0$ for it; the doubling chain has depth $0$ without exchange; the double Haar chain (round 23 file 37, Prop 4.1) has $L_B=L_V$ in its own basis; the $\mathbb Z_4$ double prefix ladder (round 23 file 47, Prop 2.1) has $L_V/L_B\cong(R/\varpi)^{2m-1}$, so presented depth $\le1$; and every rank-$2$ span has $e^{\min}\le2$, with $0$ for distinct flats.

## Description

Checks goal (c) of the round-25 brief: every known adversary is shallow after exchange, because it either contains its target's natural flats as stabilizer states (chain, Hadamard, gadgets) or is 2-adically trivial from the start (Haar, ladder: archimedean ill-conditioning is balanced by powers of $2$ in the numerators, product formula). The exchange is explicit in each case (route file §4).

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Props 4.1, 4.2, 4.3, 4.4, 4.6.

Referee notes (08, §7): the lattice computations for the deep chain (block indicators, $V$ = block-constant functions), the double Haar chain ($L_Y/L_B\cong R$ torsion-free) and the $\mathbb Z_4$ ladder ($L_Y/N\cong R$, $L_B=\langle\psi_1,\varpi w\rangle$) were re-derived; the descriptions of the round-23 constructions (files 37 and 47: the two Haar chains meet only in the root; the ladder family is independent) are taken as given. Route Prop 4.6(c) ("ratio $\pm(-1)^q$, $q$ non-affine, admits no third ray") is false without the condition of [[S0110]](iii) (neither $q$ nor $q+1$ a product of two affine functions); that clause is not part of this card.

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 refereed by agent 08 (`attacks/round25-exchange/08-referee-01.md` §7): Correct. Status set to refereed.
- 2026-10-30 Edge S0110 re-pointed to S4181: only clause (i) and depth at most 2 at rank 2 are used; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N85.md`): Minor. Every family recomputed. Only slip: route Prop 4.1 writes $P_t=Q_t\sqcup X_{t+1}$ at $t=L$, where $P_L=Q_L$; dimension count ($2L+1$ independent pieces, $2L+1$ blocks) repairs it. |
- 2026-10-31 Routes 37 and 47 cited by the sealed text were pruned while named by number only; restored from git and named here, per `attacks/round36-referee/referee-N85.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
