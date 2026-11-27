---
id: S40023
aliases: [S40023]
kind: proposition
title: block-recursion barrier - splitting the units of W_m into k blocks priced as fs(W_b) Q(m-b) costs at least k Q(m-1)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0004, S4483, S39601]
assumes: []
concludes: []
related: [S4532, S40021, S39600]
proofs: [attacks/round61-gain/04-constructions.md]
referees: [attacks/round61-gain/08-referee-04.md]
superseded_by:
tags: [full-support, W-state, gain, barrier, recursion, round61]
lean:
statement_sha: b962b5933506e204
---

## Statement

Let $[m]=\beta_1\sqcup\dots\sqcup\beta_k$ with $|\beta_l|=b_l\ge1$, and $Q(n)=\mathrm{fs}(|0^n\rangle)$. Then
$$\sum_{l=1}^k\mathrm{fs}(W_{b_l})\,Q(m-b_l)\ \ge\ k\,Q(m-1),$$
and the same holds if a block of size 2 is priced as one stabilizer state of codimension $m-1$ ([[S4483]]), that is, at $Q(m-1)$. So the bound $\mathrm{fs}(W_m)\le\sum_l\mathrm{fs}(W_{b_l})Q(m-b_l)$, from $W_m=\sum_lW_{\beta_l}\otimes\delta_0^{[m]\setminus\beta_l}$, never certifies $G(m)<k$.

## Description

Proof. $\mathrm{fs}(W_b)\ge Q(b-1)$: for $b\ge2$ this is [[S39601]](a), and $\mathrm{fs}(W_1)=\mathrm{fs}(|1\rangle)=2>Q(0)$. Also $Q(m-1)\le Q(b-1)\,Q(m-b)$ (tensor product). So each block costs at least $Q(m-1)$.

Meaning. The tensor recursion behind [[S4532]] has no analogue for $W_m$ that beats linear gain. A block recursion pays at least one point price $Q(m-1)$ per block. To reach $G=m^{o(1)}$ it must use $m^{o(1)}$ blocks of size $m^{1-o(1)}$, so it cannot be iterated down to a fixed gadget. The pair decomposition, the upper bound of [[S39601]](a), sits exactly on this barrier with $k=\lfloor m/2\rfloor$.

Scope: only constructions that price block terms separately. A decomposition of $W_m$ whose terms serve several blocks at once is not covered; that is the content of GAIN.

## Evidence

`attacks/round61-gain/04-constructions.md` §1.4.

## History

- 2026-11-23 created in round 61 by line 04.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
