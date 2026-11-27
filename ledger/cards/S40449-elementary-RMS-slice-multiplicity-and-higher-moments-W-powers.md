---
id: S40449
aliases: [S40449]
kind: proposition
title: elementary RMS and (k-1)-moment slice multiplicity for W_m^(x k) - chi(W_m^(x 3)) <= m^(2+eps) forces RMS slice multiplicity >= m^((1-eps)/2) / sqrt(2) in at least two blocks (non-NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0373]
assumes: []
concludes: []
related: [S37973, S37976, S37977, S35500, S0622]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by:
tags: [W-state, third-layer, general-k, slice-count, structure, lower-bound]
lean:
statement_sha: 0837da8a2a070dbb
---

## Statement

Let $k\ge2$, $m\ge1$, and let $T$ be a finite set of stabilizer states on blocks $B_1,\dots,B_k$ of $m$ qubits each with $W_m^{\otimes k}\in\operatorname{span}T$ and $K=|T|$. For $t\in T$ and $j\in[k]$ let $J_t^{(j)}=\{i\in B_j:\langle e_i|_{B_j}t\ne0\}$.
(a) For every $j^*\in[k]$,
$$m^{k-1}\lceil m/2\rceil\ \le\ \sum_{t\in T}\prod_{j\ne j^*}|J_t^{(j)}|\ \le\ \prod_{j\ne j^*}\left(\sum_{t\in T}|J_t^{(j)}|^{k-1}\right)^{\frac1{k-1}}.$$
Consequently, in at least two blocks $j\in[k]$, $\big(\frac1K\sum_{t\in T}|J_t^{(j)}|^{k-1}\big)^{\frac1{k-1}}\ge\big(\frac{m^{k-1}\lceil m/2\rceil}{K}\big)^{\frac1{k-1}}$.
(b) At $k=3$: if $\chi(W_m^{\otimes3})\le m^{2+\epsilon}$, then every optimal decomposition of $W_m^{\otimes3}$ has root-mean-square slice multiplicity $\big(\frac1K\sum_{t\in T}|J_t^{(j)}|^2\big)^{1/2}\ge\frac1{\sqrt2}\,m^{\frac{1-\epsilon}{2}}$ in at least two of the three blocks. Conversely, if some decomposition $T$ of $W_m^{\otimes3}$ satisfies $\frac1{|T|}\sum_{t\in T}|J_t^{(j)}|^2\le m^{1-\eta}$ in at least two blocks, then $|T|\ge\frac12\,m^{2+\eta}$.

## Description

Elementary, non-NORM-BASED companion to [[S37973]](d) and [[S37977]] using $(k-1)$-block weight-one contractions and Hölder's inequality (Cauchy–Schwarz at $k=3$). Proof: contracting $\bigotimes_{j\ne j^*}\langle e_{i_j}|_{B_j}$ yields $W_m$ on $B_{j^*}$ of rank $\lceil m/2\rceil$ ([[S0030]]), and $t$ survives only if $i_j\in J_t^{(j)}$ for all $j\ne j^*$; summing over all $m^{k-1}$ tuples and applying Hölder gives (a). Since the inequality holds for every omitted block $j^*$, at most one block can fall below the geometric-mean threshold. At $k=3$ and $K\le m^{2+\epsilon}$, this forces RMS slice multiplicity $\ge m^{(1-\epsilon)/2}/\sqrt2$ (exponent $\frac12$, without [[S2303]] or [[S37385]], versus [[S37973]]'s NORM-BASED mean $m^{1/5-\epsilon-o(1)}$); however, it does not settle [[S37976]] (NS($\eta$)) because a sparse minority of wide terms can carry the second moment while keeping the first moment below $m^{1/5-\eta}$. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.8 (Proposition 1.11).

## History

- 2026-11-25 created in round 62 by line 02.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
