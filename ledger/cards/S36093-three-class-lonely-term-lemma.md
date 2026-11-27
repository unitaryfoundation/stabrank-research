---
id: S36093
aliases: [S36093]
kind: theorem
title: three-class lonely-term lemma (NORM-BASED) - on a vanishing face, if no partner has alignment dimension in the middle range, the super-aligned partners alone cancel the term exactly
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S2303, S34250, S35820]
assumes: []
concludes: []
related: [S35822, S35824, S35970, S36090, S36092]
proofs: [attacks/round54-second-layer/10-bounded-multiplicity.md]
referees: [attacks/round54-second-layer/16-referee-10.md]
superseded_by:
tags: [uncertainty, NORM-BASED, Fourier, cancellation, alignment, second-layer]
lean:
statement_sha: ca6dee2f8754a685
---

## Statement

Let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$. Let $\phi=\sum_{u\in T}c_uu$ with $T$ a set of $K\ge2$ pairwise non-proportional stabilizer states and all $c_u\ne0$, $t\in T$ with support $A_t$, and $W\subseteq A_t$ a subflat of codimension $c$ in $A_t$ with $\phi|_W\equiv0$. For $u\ne t$ with $P_u=A_u\cap W\ne\emptyset$ let $\iota_u$ be the dimension of the space of $X$-parts of Hermitian Pauli operators fixing both $t$ and $u$, and $g_u=(u/t)\mathbf 1_{P_u}$ on $W$. Fix an integer $\rho\ge0$, put $s=2^{c+\rho+1}(K-1)$ and $\rho^*=c+2+\lceil\log_2K\rceil+\lceil12\sqrt{s\log_2(2s)}\rceil$. If no such $u$ has $\rho<\iota_u<\rho^*$ and $\dim W\ge\rho^*$, then
$$c_t+\sum_{u:\ \iota_u\ge\rho^*}c_ug_u\ \equiv\ 0\quad\text{on }W .$$

## Description

NORM-BASED (through [[S2303]](2)). The generalization of [[S35822]] from "no partner" to "partners": spread partners ($\iota_u\le\rho$) have Walsh transforms on $W$ that are combinations of $\le2^{\rho+c+1}$ full-support phases ([[S35820]](a)-(c) with the codimension-$c$ restriction); super-aligned partners ($\iota_u\ge\rho^*$) have transforms supported on $\le2^{\dim W-\rho^*+c}$ points; so the transform of $c_t+\sum_{\rm super}c_ug_u$ is a combination of $\le s$ full-support phases with support $<2^{\dim W}/\mathcal B(s)$, hence $0$. With $\rho=2$ and no aligned partner this is S35822's dichotomy. Sharp in form: the conclusion is attained with one super-aligned partner (the cut $t\mathbf 1_W$, [[S36090]]) and by the lifted triple [[S35970]], so the concentrated part can be $-c_t$ itself and its "complexity" cannot be bounded on one face. The real obstacle is the middle class $\rho<\iota_u<\rho^*$; with $\rho=(1-2\delta)\log_2K$ it is $(1-2\delta)\log_2K<\iota_u<O(K^{1-\delta}\sqrt{\log K})$, invisible both to [[S2303]] and to counting.

## Evidence

`attacks/round54-second-layer/10-bounded-multiplicity.md`, Section 1.3 (Theorem 3 and remarks).

## History

- 2026-11-22 created in round 54 by line 10.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/16-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
