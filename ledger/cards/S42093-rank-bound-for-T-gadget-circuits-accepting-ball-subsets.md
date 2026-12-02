---
id: S42093
aliases: [S42093]
kind: theorem
title: rank bound for gadget circuits - circuits of products and constraints by images of at most five T states that accept a layer-dense subset of B(K,t) use at least 2(K - t) - O(eps K) T states, so in that model S42084 needs eps < 0.00055655
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42084-gadget-cost
uses: [S42091, S42092, S42088, S42163]
related: [S42084, S42086, S42262, S42263, S42089, S42087, S42260]
proofs: [attacks/auto-S42084-gadget-cost/README.md#01-gadget-cost]
referees: [attacks/auto-S42084-gadget-cost/referees.md#03-referee-s42093]
tags: [T-count, barrier, combinatorics]
statement_sha: 244dbaa503f9ec9e
---

## Statement

A gadget circuit is a nondeterministic XOR-AND circuit as in [[S42086]] (inputs $x\in\mathbb F_2^K$, any number of guessed bits, $m$ product gates, affine acceptance conditions) together with constraints $i=1,\dots,N$, each given by a postselected-Clifford image $\psi_i$ of $|T\rangle^{\otimes k_i}$ on $s_i$ qubits and an affine map $L_i$ from the wires to $\mathbb F_2^{s_i}$, acceptance also requiring $L_i(\text{wires})\in\mathrm{supp}\,\psi_i$; its $T$-count is $4m+\sum_ik_i$. If a gadget circuit with every $k_i\le5$ accepts $S\subseteq\{x:|x|\le t\}$, $1\le t\le K/2$, then for every $0<\lambda\le\frac12$
$$4m+\sum_ik_i\ \ge\ 2\Big(K-t-\frac{\log_2(1/\mu_\lambda(S))}{\log_2(1/(1-\lambda))}\Big).$$
Consequently, with $\rho=\alpha\theta$ as in [[S42163]], gadget circuits with all $k_i\le5$ accepting sets $S\subseteq B(K,t_K)$ with $|S\cap\{|x|=t_K\}|\ge2^{-\varepsilon K-o(K)}\binom K{t_K}$ use at least $\tau K-o(K)$ $T$ states with $\tau\ge2(1-\rho)-2\varepsilon/\log_2(1/(1-\rho))\ge1.60528021-6.3056702\,\varepsilon$, and $0.014\tau<0.02298134-\varepsilon$ (the inequality of [[S42084]]) then forces $\varepsilon<0.00055655$.

## Description

Lemma B of [[S42091]] plus one step: at an accepted point, after the products are linearised and the conditions row-reduced, each gadget constraint is replaced by an affine subspace through the current value inside $\mathrm{supp}\,\psi_i$, of codimension at most $c^*(k_i)\le\lfloor k_i/2\rfloor$ in the affine hull ([[S42092]]); the guessed bits cancel as before, and the projection is an affine subspace inside the ball. Products cost $4$ $T$ for at most two dimensions, gadgets of at most five $T$ at most one dimension per two $T$.

Two-way checks are gadgets with $k=2$, so this contains the check bound of [[S42091]]. Positive-weight gadgets glue as in [[S42263]] (copy $L_i$ onto the gadget register, postselect $\langle0|$), so the theorem is a barrier for the positive-model route to [[S42084]] built from gadgets of at most five $T$ states: it is confined to the window $\tau\in[1.6053,1.6415)$ with $\varepsilon<0.00056$. Not covered: gadgets of six or more $T$ states, and syntheses whose branches interfere; for those only the nullity bound $\tau\ge0.8026-3.153\varepsilon$ of [[S42089]] is known.

Conventions: "postselected-Clifford image" is as in [[S42260]]; a gadget with $k_i=0$ is a stabilizer support, affine, of cost $0$; for empty $S$ the right side is $-\infty$.

## Evidence

`attacks/auto-S42084-gadget-cost/README.md#01-gadget-cost`, sections Gadget circuits, Theorem and Corollary.

## History

- 2026-12-02 Proved by agent B (pull request 79); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42084-gadget-cost/referees.md#03-referee-s42093`), fresh-context subagent given the Statement, the proof and the cards used: Correct. The gadget-domain conditions fit Lemma B of [[S42091]] with $r\le m$, the gadget step and the kernel count hold, and the constants were recomputed ($6.30567019$ rounded up, threshold $0.000556548\ldots$); five attempted counterexamples failed. Minor remarks (the $k_i=0$ case, the citation of [[S42260]], empty $S$) applied outside the Statement. Status set to refereed; the card rests on [[S42092]].
