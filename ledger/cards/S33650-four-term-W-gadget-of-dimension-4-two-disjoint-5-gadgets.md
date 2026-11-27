---
id: S33650
aliases: [S33650]
kind: proposition
title: two disjoint copies of the 5-gadget form a (10,2,4)-gadget, so the bound D <= 4 for four-term W-gadgets is attained
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33000, S33001, S33504]
assumes: []
concludes: []
related: [S33003, S33004, S33500, S33505, S33506]
proofs: [attacks/round52-first-rungs/34-referee-29.md]
referees: []
superseded_by:
tags: [W-state, structure, gadget]
lean:
statement_sha: d4dd238d7affa6d3
---

## Statement

On $\mathbb F_2^{10}$ let $F_1=\{1,\dots,5\}$, $F_2=\{6,\dots,10\}$, let $O^{(g)}$ be the set of $x$ with $x_k=0$ for $k\notin F_g$ and $\sum_{k\in F_g}x_k=1$, and let $e_2^{(g)}(x)=\sum_{k<l,\ k,l\in F_g}x_kx_l$. Then
$$\sum_{g=1,2}\tfrac12\,\mathbf 1_{O^{(g)}}\big(1+(-1)^{e_2^{(g)}}\big)=\mathbf 1_{E_{10}}+\delta_{\mathbf 1_{F_1}}+\delta_{\mathbf 1_{F_2}},$$
so the four states $\mathbf 1_{O^{(g)}}$, $(-1)^{e_2^{(g)}}\mathbf 1_{O^{(g)}}$ ($g=1,2$), each of support dimension $4$, with $P=\{\mathbf 1_{F_1},\mathbf 1_{F_2}\}$ and $\lambda\equiv1$, form a $(10,2,4)$-gadget in the sense of [[S33001]]. Consequently the largest support dimension of a gadget with exactly four terms is $4$.

## Description

Each block is the $5$-gadget of [[S33000]] tensored with $|0\rangle$ on the other block; gadgets on disjoint blocks add, with $a$, $b$, $s$ adding and $D$ the minimum. $P$ is linearly independent and misses $E_{10}$, and $s=\frac{10-2}2=4$. With [[S33504]] ($D\le F(3)+2=4$ at $s=4$) the value is exact at $s=4$, as it is at $s=2$ (S33000, [[S33003]]); at $s=3$ it is open whether $D=4$ occurs ([[S33505]](c)). The example shows where the proof of S33504 is sharp: at $D=4=F(3)+2$ its first step fails, since for $i\in F_2$ the two $F_1$-terms miss $\{x_i=1\}$ and the line $\delta_{e_i}+\delta_{\mathbf 1_{F_2}}$ is spanned by the two remaining slices, of dimension $3$ (gap $2=F(2)$). It is consistent with [[S33500]]: disjoint exported supports of weight $5$, no free coordinate, and its restriction at $x_1=0$ is a $(9,1,3)$-gadget with four terms. More generally $k$ disjoint copies give $(5k,k,4)$-gadgets with $2k$ terms. Disjoint combinations never raise $D$, so they do not bear on [[S33506]].

## Evidence

`attacks/round52-first-rungs/34-referee-29.md`, Section 1 (Test 3). Check: on $O^{(g)}$ the weight $|x_{F_g}|\in\{1,3,5\}$ and $e_2^{(g)}\equiv\binom{|x_{F_g}|}2$ is $0,1,0$, so each block sum is $1$ at weights $1$ and $5$ and $0$ at weight $3$; the two blocks have disjoint supports.

## History

- 2026-11-22 created in round 52 (wave 3) by referee line 34.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
