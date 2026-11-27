---
id: S36132
aliases: [S36132]
kind: theorem
title: W products at slope one except the largest block (NORM-BASED) - chi(W_a1 (x) ... (x) W_ak) >= sum a_j - max a_j / 2 - E_k(m), E_k(m) <= 12(k-1) + 144 sqrt(8km log2(16km))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S36130, S36131]
assumes: []
concludes: []
related: [S35823, S35500, S34130, S0363, S35824, S34138, S36133]
proofs: [attacks/round54-second-layer/11-higher-layers.md]
referees: [attacks/round54-second-layer/13-referee-11.md]
superseded_by:
tags: [W-state, product, lower-bound, NORM-BASED, second-layer, third-layer]
lean:
statement_sha: 5813f7b952ce3ec5
---

## Statement

Let $D(x)=2+12\sqrt{8x\log_2(16x)}$, $\theta_j(m)=(2j-1)^{1/(j-1)}\big(2+D((j-\frac12)m)/(j-1)\big)$ for $j\ge2$, and $E_k(m)=\sum_{j=2}^k\theta_j(m)$ ($E_1=0$). For all integers $k,m\ge1$ and all $a\in\{1,\dots,m\}^k$,
$$\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})\ \ge\ \sum_ja_j-\tfrac12\max_ja_j-E_k(m),$$
and $E_2(m)=12+36\sqrt{12m\log_2(24m)}$, $E_k(m)\le12(k-1)+144\sqrt{8km\log_2(16km)}$.

## Description

NORM-BASED (through [[S36131]], i.e. [[S2303]](2)). Induction on $k$ and, for fixed $k$, on $\sum a_j$, with an optimal decomposition $T$ at each level. If the smallest block other than a largest one has size $\le\theta_k(m)$, restrict it to a weight-one string and use the $(k-1)$-block bound. Otherwise, fixing all blocks but a largest one to weight-one strings and counting realised patterns (at most $(\frac{d+k-1}{k-1})^{k-1}$ per term of dimension $d$, the AM-GM count of [[S35500]](a), reproved) forces a term of dimension $>\max(k,D(K))$ when $|T|<(k-\frac12)\max a$; by [[S36131]](a) it shares a non-diagonal Pauli with another term, and [[S36130]](c) gives $|T|\ge2+\chi(\Psi_{a-2e_j})$, while the potential drops by at most $2$.

At $k=2$ this is [[S35823]] with a smaller error. For $W_m^{\otimes k}$: $\ge(k-\frac12)m-O(k+\sqrt{km\log(km)})$; at $k=3$, $\chi(W_m^{\otimes3})\ge\frac52m-O(\sqrt{m\log m})$ (cf. the open [[S34138]]). Method limit: the induction uses only the move, block deletion and the W law, and $h(a)=\sum a_j-\frac12\max a_j$ satisfies all three (the move with equality on a non-largest block), so the coefficients $\frac12$ and $1$ are the ceiling of this argument; the error cannot be dropped ($\chi(W_2^{\otimes k})=1$, $\chi(W_4^{\otimes3})\le8$). Vacuous at all computed cells; asymptotic only.

## Evidence

`attacks/round54-second-layer/11-higher-layers.md`, Sections 1.4 (Lemma D), 1.5 (Theorem E) and 1.8 (method limit, tests).

## History

- 2026-11-22 created in round 54 by line 11.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/13-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
