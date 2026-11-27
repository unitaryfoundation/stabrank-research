---
id: S1542
aliases: [S1542]
kind: theorem
title: unit-scalar (graph) lifts with any number of ancillas of a depth at least 2L+1 vector of a two-strand chain force unit values, so none is lossless
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0662, S0663, S0921, S1320, S1321, S1327, S1540, S1541]
assumes: []
concludes: []
related: [S1330, S1322, S0925, S0627, S1543, S1544, S1060, S1546]
proofs: [attacks/round29-depth/47-lossless-lifts.md, attacks/round29-depth/50-referee-47.md]
referees: [attacks/round29-depth/50-referee-47.md]
superseded_by:
tags: [chain, contraction, lift, 0/1-target, rank-attaining, round29]
lean:
statement_sha: 442f7dffa61bbf2e
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with $L\ge1$ levels, $M=4L+2$, and let $c\in V$ with $e^{\min}(V,c)\ge2L+1$ be written as $c=\sum_{l=1}^M\beta_lr_l$ in a basis of rays of $V$. Let $\varphi$ be any unnormalised stabilizer state on any number $k$ of ancillas. If there are stabilizer states $\tilde r_l$ on $n+k$ qubits with $\Phi_\varphi\tilde r_l=r_l$ such that $\tilde t=\sum_l\beta_l\tilde r_l$ is a $0/1$ vector, then $c(x)\in\{0\}\cup\mu_4$ for every $x$, hence $\chi(c)\le2L+3<M$. In particular no unit-scalar lift ([[S1321]]) of a decomposition in $V$ of a vector with $\chi(c)=M$ and $e^{\min}(V,c)\ge2L+1$ is a $0/1$ vector.

## Description

Answers [[S1330]] negatively for unit-scalar lifts of the decompositions of $c$ in $V$, with no restriction on the number of ancillas. Reduction to graph form (referee, route 50, `attacks/round29-depth/50-referee-47.md` Lemma 0.1): restrict $\tilde t$ and the $\tilde r_l$ to $\mathbb F_2^n\times\mathrm{supp}\,\varphi$ (still $0/1$, still stabilizer states, same contraction); for full-support $\varphi$ a state with $\Phi\tilde r=r$ has $0$-dimensional fibres (a nonzero contraction value over an $f$-dimensional fibre has modulus $\ge2^{f/2}$), so it is a graph lift of [[S1327]]. In a graph lift $\tilde t(x,y)=\varphi(y)^{-1}\sum_{l\in G_y(x)}\beta_lr_l(x)$ ([[S1327]]): the pieces through $x$ are split into groups, each with sum in $\{0\}\cup\mu_4$. By [[S1541]](3) no single term $\beta_lr_l(x)$ is integral, so no group is a singleton. Through each point pass at most $3$ rays of the basis, except that a basis using $\{B^k_a,\sigma^k_a\}$ has $4$ at points of $H^{k+1}_a$ (if triple $k+1$ contains $u',B$) or $N^{k+1}_a$ (if it contains $u',\sigma$); there the terms have valuations $w-2,w-2,w,w+2$ with $w=v(x_{B^k_a})<0$, the two deepest sum to $\pm e\,x_{B^k_a}$ (valuation $w$), so every split into two pairs has a non-integral pair. Hence every point carries a single group, $c(x)$ is $0$ or a unit, and [[S0921]] bounds $\chi(c)\le2L+3$. Multiplicities are $\ge2$ at every point of the support, so no point with a single term occurs. By [[S1540]](2) losslessness of a unit-scalar lift is equivalent to $\chi(c)=M$, which is thus impossible. Not addressed: whether such a lift can have $\chi(\tilde t)=M$ while $\chi(c)<M$ (the [[S0925]]-relevant variant, route 46). The lever is the same as in [[S1060]] ($0/1$ values act through unit values of $c$), but here it is derived from the depth of $c$, not assumed.

## Evidence

- `attacks/round29-depth/47-lossless-lifts.md` Theorem 3.1.

## History

- 2026-10-10 created in round 29 by route 47.
- 2026-10-10 refereed Correct after fixes by round 29 route 50 (`attacks/round29-depth/50-referee-47.md` Section 4): group parity, multiplicity table of all ray bases, the multiplicity-$4$ valuations $w-2,w-2,w,w+2$ and the $2+2$ splits re-derived. Gap closed: the proof used the graph form of [[S1327]] while the hypothesis is the unit-scalar condition; Lemma 0.1 of route 50 bridges them (proof pointer added). Statement fixed before first build: old "In particular no graph lift of a decomposition in $V$", new "In particular no unit-scalar lift ([[S1321]]) of a decomposition in $V$"; title likewise. `uses` + S1321. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
