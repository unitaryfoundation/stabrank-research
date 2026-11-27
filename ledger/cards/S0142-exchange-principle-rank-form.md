---
id: S0142
aliases: [S0142]
kind: lemma
title: exchange principle in rank form: a sub-web is at most the dimension of any stabilizer-spanned space containing its sum
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0140, S0141, S0204, S4221]
related: [S0101, S0057]
proofs: [attacks/round25-exchange/03-compression.md]
referees: [attacks/round26-towers/05-referee-r25-03.md, attacks/round36-referee/referee-N61.md]
superseded_by:
tags: [exact, 2-adic, exchange]
statement_sha: e6754ebdfa33e37b
---

## Statement

In a rank-attaining decomposition $t=\sum_{l\le M}b_ls_l$, for every sub-web $W$ and every space $V'$ spanned by stabilizer states with $w_W\in V'$: $|W|\le\dim V'$. In particular (a) $|W|\le|\mathrm{supp}\,w_W|$; (b) if $w_W$ is a $\mathbb Q(i)$-combination of $r$ stabilizer states (e.g. of $r$ flat indicators) then $|W|\le r$, so a sub-sum proportional to a stabilizer state is a single piece; (c) if $\mathrm{supp}\,w_W\subseteq F$ for a flat $F$ then the restrictions $\{s_l|_F\}_{l\in W}$ are linearly independent ([[S0204]]); (d) if $PV_W=V_W$ for a Pauli $P$ then $\chi(\Pi_{\pm P}w_W)=\dim\Pi_{\pm P}V_W$ ([[S0203]]).

## Description

Lemma 1.3 of route 03: every known exchange mechanism (lattice re-basing inside $V_W$, [[S0101]]; Pauli-invariant exchange, [[S0203]]; stabilizer sub-sums via the overlap lemma) is an instance of exhibiting a cheap stabilizer-spanned $V'\ni w_W$. Lattice re-basing has $V'=V_W$ and never compresses, only lowers depth to $e^{\min}(V_W,w_W)$. The content of any exchange lemma is in recognising a cheap $V'$ from the geometry of the pieces.

## Evidence

`attacks/round25-exchange/03-compression.md` §1, Lemma 1.3.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §6: Correct; item (d) is a citation of S0203 (route 06, unrefereed at the time).

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 refereed Correct by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N61.md`): Correct. A spanning set contains a basis, so $\chi(w_W)\le\dim V'$. Restrictions of stabilizer states to flats are stabilizer or 0. Item (d) re-derived from $V_W=\Pi_+V_W\oplus\Pi_-V_W$. |
- 2026-10-31 Edge S0203 re-pointed to S4221: item (d) is the rank equality, which stands; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
