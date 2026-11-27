---
id: S4113
aliases: [S4113]
kind: proposition
title: Outside-layer protrusion of free-cone and even-swap subcubes, exact counts and the degree floor
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2560]
assumes: []
concludes: []
related: [S2568, S2561, S2562, S2567, S4042]
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round36-referee/referee-N04.md]
referees: [attacks/round36-referee/referee-N43.md]
superseded_by:
tags: [Dicke, affine-flats, outside-layer-protrusion, free-subcube, parity-subcube, successor]
lean:
statement_sha: 9752736e20149f29
---

## Statement

Let $k\ge1$, let $A\subseteq\mathbb F_2^n$ be a non-empty affine flat, and let $C_0(A)$, $C_v(A)$ be its free cone and non-zero column classes ([[S2560]]), of sizes $s_0$, $s_v$.

1. **(Free-cone subcube.)** If $0\in A$, then $Q_0(A):=\mathbb F_2^{C_0(A)}\times\{0\}_{[n]\setminus C_0(A)}\subseteq A$. It has $\binom{s_0}w$ points of weight $w$ for $0\le w\le s_0$, hence $2^{s_0}-\binom{s_0}k$ points outside $\Lambda_k$.

2. **(Even-swap parity subcube.)** Let $s_v\ge2$, $x_0\in A\cap\Lambda_k$ and $r_0:=|x_0\cap C_v(A)|$. Then $Q_{v,\mathrm{even}}(x_0):=x_0+\mathrm{Even}(C_v(A))\subseteq A$ is an $(s_v-1)$-dimensional flat with $\binom{s_v}{r_0}$ points in $\Lambda_k$, $\binom{s_v}{r_0+2m}$ points of weight $k+2m$ for $1\le m\le\lfloor(s_v-r_0)/2\rfloor$, and $\binom{s_v}{r_0-2m}$ points of weight $k-2m$ for $1\le m\le\lfloor r_0/2\rfloor$, hence $2^{s_v-1}-\binom{s_v}{r_0}$ points outside $\Lambda_k$.

3. **(Degree floor.)** Let $\Phi=\sum_{l=1}^r\tilde\phi_l$ be supported in $\Lambda_k$, $\tilde\phi_l=c_l\tau_l\mathbf 1_{A_l}$ with $c_l\ne0$ and $\tau_l$ valued in $\mu_4$, let $A=A_T=\bigcap_{l\in T}A_l$ for a non-empty $T\subseteq[r]$, and let $\deg_{\mathcal A}(y):=|\{l:y\in A_l\}|$. Every $y\in A_T$ lies in every $A_l$, $l\in T$, so $\deg_{\mathcal A}(y)\ge|T|$. If moreover $y\notin\Lambda_k$ and $\sum_{l\in T}\tilde\phi_l(y)\ne0$, in particular if $y\notin\Lambda_k$ and $|T|=1$, then $\deg_{\mathcal A}(y)\ge|T|+1$.

## Description

Successor of S2568. The counts of its two parts stand; they need no decomposition, so the flat is now general. The hypothesis $s_0\ge k+1$ of Part 1 was never used and is dropped, which is what S4042 ($s_0\ge k$) needs.

What was wrong. The claim $\deg_{\mathcal A}(y)\ge|T|+1$ at every outside-layer point. Two-term decompositions refute it (`attacks/round36-referee/referee-N04.md`). Part 1: $n=2$, $k=1$, $\tilde\phi_1=\frac12\mathbf 1_{\mathbb F_2^2}$, $\tilde\phi_2=-\frac12(-1)^{x_1+x_2}\mathbf 1_{\mathbb F_2^2}$, $T=\{1,2\}$: the points $00$, $11$ have degree $2$. Part 2: $n=4$, $k=2$, $A=\{|x|\text{ even}\}$, $\tilde\phi_1=\frac12\mathbf 1_A$, $\tilde\phi_2=-\frac12i^{|x|}\mathbf 1_A$: the points $0000$, $1111$ have degree $2$. The sealed proof itself says only $\ge|T|$. S2141(3) was cited as an "outside-cancellation degree bound"; it is an $\mathbb F_2$-degree formula on subcubes. Every user needs a count, a containment, or nothing from this card.

Proof. Clause 1: $e_i\in\mathrm{dir}(A)$ for $i\in C_0(A)$ by [[S2560]](1), and on $Q_0(A)$ the weight is the weight on $C_0(A)$. Clause 2: $\mathrm{Even}(C_v(A))\subseteq V_{\mathrm{pair}}(A)\subseteq\mathrm{dir}(A)$ by [[S2560]](1). Every $y$ in the coset agrees with $x_0$ off $C_v(A)$, where it has weight $k-r_0$, and $y|_{C_v(A)}$ ranges over all subsets of size $\equiv r_0$ mod $2$. Clause 3: $\Phi(y)=0$ off the layer, so a non-zero $T$-sum needs another active piece; for $|T|=1$ the sum is $\tilde\phi_l(y)\ne0$.

## Evidence

- `attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md`, Proposition 5.4.
- `attacks/round36-referee/referee-N04.md`, sections 2 and 4, S2568.

## History

- 2026-10-30 created in round 36 by agent Z4 as successor of S2568.
- 2026-10-30 attacks/round36-referee/Z4-report.md: successor of S2568.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N43.md`): Correct. Counts follow from $e_i$, $e_i+e_j\in\mathrm{dir}(A)$; the degree floor is the one-line argument from $\Phi(y)=0$ off the layer. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
