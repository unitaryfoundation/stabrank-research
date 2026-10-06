---
id: S0202
aliases: [S0202]
kind: lemma
title: killed-count bound: pieces fixed by a signed Pauli number at most chi(t) - chi(projection)
status: refereed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0200, S0201]
related: [S0003, S0031]
proofs: [attacks/round25-exchange/06-projections.md]
referees: [attacks/round26-towers/06-referee-r25-06.md]
superseded_by:
tags: [exact, projection, lower-bound, technique]
statement_sha: bbfc27f1ec82b0b4
---

## Statement

For any decomposition $t=\sum_{l\le M}b_ls_l$ into stabilizer pieces and any signed Pauli $\sigma Q$,
$$\#\{l:\ \sigma Q\in S_l\}\ \le\ M-\chi(\Pi_{-\sigma Q}t),$$
where $S_l$ is the signed stabilizer group of $s_l$. In particular for a rank-attaining decomposition the count is at most the projection deficit $\Delta(\sigma Q)=\chi(t)-\chi(\Pi_{-\sigma Q}t)$, and every $S_l$ lies in the cheap set $\{\sigma Q:\chi(\Pi_{-\sigma Q}t)\le\chi(t)-1\}$.

## Description

The stabilizer-piece form of the unit-projection lemma of round 13 ([[S0003]]): $\Pi_{-\sigma Q}$ kills every piece whose group contains $\sigma Q$ and maps the others to stabilizer states, giving a decomposition of the projected target with fewer terms. It is the basis of the fibre-lift searches and of [[S0031]]. Its consequence for the layer, the coordinate-forcing bound, is [[S0206]].

## Evidence

`attacks/round25-exchange/06-projections.md` Prop 2.1.

## History

- 2026-10-02 created in round 25 by agent 06.
- 2026-10-06 coordinator review (round 26 close): referee pointer corrected to the merged file `06-referee-r25-06.md` (the A/B/C parts were concatenated into it). Note: that referee report was produced with sub-agents, against the brief; treat as a lighter referee.
