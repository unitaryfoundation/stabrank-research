---
id: S40689
aliases: [S40689]
kind: theorem
title: empty-shell dimension-gap theorem for general entangled decompositions of W_a tensor Phi (NORM-BASED)
status: refereed
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S2306, S2321, S39561, S39720, S40484]
assumes: []
concludes: []
related: [S37385, S37700, S40680, S40685]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: [attacks/round62-dicke-beyond-32-25/11-referee-08.md]
superseded_by:
tags: [W-state, product, support-dimension, entangled-terms, slice, transfer, NORM-BASED, round62]
lean:
statement_sha: 01167368f5ecb8e6
---

## Statement

Let $W_a\otimes\Phi=\sum_{t\in T}c_t\,t$ ($a\ge 4$, $\Phi\ne 0$, $g=\chi(\Phi)$, $K=|T|$) be any (arbitrarily entangled) decomposition with all $A$-marginals $P_t=\pi_A(\mathrm{supp}\,t)\subseteq O_A$. Let $0\le D_0<D_1$ be integers such that
$$\sum_{t\in T:\,\dim P_t\le D_0}|I_t^A|\ <\ ag\qquad\text{and}\qquad\{t\in T:\ D_0<\dim P_t\le D_1\}=\emptyset.$$
Set $\Delta:=D_1-D_0$, $w:=a-2-D_0-\lceil\log_2(2K)\rceil$, and $d:=\Delta-\lceil\log_2(2K)\rceil-\lfloor\log_2 K\rfloor-1$. Whenever $w\ge 1$ and $d\ge 1$,
$$\big|\{t\in T:\dim P_t>D_1\}\big|\ \ge\ E'(w,w-d)\ \ge\ E_\infty(d)\ \ge\ \frac{d^2}{32\log_2(2d)}.$$
In particular, sorting $\{\dim P_t:t\in T\}$ as $0\le d_{(1)}\le\cdots\le d_{(K)}$ and letting $D^*$ be the largest integer with $\sum_{\dim P_t\le D^*}|I_t^A|<ag$ (with $D^*:=-1$ if $\sum_{\dim P_t=0}|I_t^A|\ge ag$; always $D^*\ge\lceil ag/K\rceil-2$), every consecutive gap with $d_{(r)}\le D^*$ satisfies $d_{(r+1)}-d_{(r)}\le\sqrt{32(K-r)\log_2(2a)}+2\log_2(2K)+2$, and $d_{(1)}\le\sqrt{32 K\log_2(2a)}+\log_2 K+2$.

## Description

General-entanglement counterpart of the Robust Shell-$E_\infty$ Theorem [[S40680]]. By averaging, some coordinate $u\in A$ has $|X_u|<g=\chi(\Phi)$ thin terms ($\dim P_t\le D_0$) containing $e_u$. A uniformly random $w$-flat $F=e_u+V_F\subseteq\Gamma_u$ collapses every thin term $t\in T_{\mathrm{thin}}$ to $P_t\cap F\subseteq\{e_u\}$, so thin terms missing $e_u$ vanish on $F$ while those in $X_u$ collapse to $\delta_{e_u}\otimes(\langle e_u|_A t)$ and move to the left-hand side, leaving $\delta_{e_u}\otimes\Psi=\sum_{t\in S_F}c_t(t|_{F\times\mathbb F_2^R})$ with $\Psi=\Phi-\sum_{t\in X_u}c_t\langle e_u|_A t\ne 0$ (since $|X_u|<\chi(\Phi)$!). Twist-free frame averaging (Steps 2–6 of [[S39720]]) and [[S40484]](b) then bound $|T_{\mathrm{fat}}|\ge E_\infty(d)$. Forces every general decomposition of $W_a\otimes\Phi$ to have a minimum-dimension term $\le O(\sqrt{K\log a})$ and a dense ladder of dimensions stepping up to $D^*$ with gaps $\le O(\sqrt{K\log a})$. NORM-BASED via [[S40484]](b).

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.3 (Theorem 1.10).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
