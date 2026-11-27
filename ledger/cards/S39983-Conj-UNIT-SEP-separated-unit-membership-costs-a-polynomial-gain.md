---
id: S39983
aliases: [S39983]
kind: conjecture
title: Conj UNIT-SEP_eta - a phase span whose restriction to every isolating hyperplane H_i contains the point e_i needs m^eta Q(m-1) phases
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S39982, S39984, S39981, S39600, S39601, S4484]
proofs: []
referees: []
superseded_by:
tags: [conjecture, leverage, full-support, W-state, gain, direct-sum, open, round61]
lean:
statement_sha: a0f5289bc4a4828f
---

## Statement

For $m\ge2$ let $H_i=\{x\in\mathbb F_2^m:\sum_{j\ne i}x_j=0\}$, $Q(c)$ the least number of $\mathbb Z_4$-quadratic phases on $\mathbb F_2^c$ spanning $\delta_0$, and $u(m)$ the least $s$ such that some $s$ $\mathbb Z_4$-quadratic phases $\varphi_1,\dots,\varphi_s$ on $\mathbb F_2^m$ satisfy $\delta_{e_i}\in\mathrm{span}(\varphi_1|_{H_i},\dots,\varphi_s|_{H_i})$ for every $i\le m$. Conjecture: there are $\eta>0$ and $m_0$ with $u(m)\ge m^\eta Q(m-1)$ for all $m\ge m_0$.

## Description

The pinned, location-sensitive leverage form of the gain question (S39982(a)): full leverage at $e_i$ on $H_i$ is membership of $\delta_{e_i}$.

Restatement check.
- Implies GAIN$_\eta$ and FSW: $u(m)\le\mathrm{fs}(W_m)$ since $W_m|_{H_i}=\delta_{e_i}$ (S39982(c)); then S39601(e).
- Strictly a stronger target than GAIN in form: different functions of the span may serve different units. Not known to be equivalent.
- Not implied by QUP: QUP bounds $Q$, and $u\ge Q(m-1)$ is all restriction gives.
- Not refuted: $Q(m-1)\le u(m)\le\lceil m/2\rceil Q(m-1)$ (S39982(c)); so it is false for $\eta\ge1$, and the live range is $0<\eta<1$.
- Stabilizer-term constructions: a stabilizer state whose restriction to $H_i$ is $\delta_{e_i}$ has support flat $A$ with $A\cap H_i=\{e_i\}$, so $\dim A\le1$; such terms serve at most two units each. A cheap witness would need non-stabilizer functions, as for GAIN (S39601 Meaning).
- S4484 does not apply (no single target, no $\chi$ forced).
- S39063-type: the leverage input is pinned, so this is a count statement; a norm argument adds nothing here (S39982).
- Covering: $\bigcup_iH_i\supseteq\mathbb F_2^m\setminus\{1^m\}$, so one function serving all units agrees with $W_m$ off $1^m$; the content beyond GAIN is the freedom to use different functions.

## Evidence

`attacks/round61-gain/03-many-flats-norm.md` §1.3 and §2.

## History

- 2026-11-23 created in round 61 by line 03.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
