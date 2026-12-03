---
id: S43742
aliases: [S43742]
kind: conjecture
title: Conj HF - every span of t stabilizer states lies in the span of at most A t^C unit stabilizer states whose Gram matrix has smallest eigenvalue at least 1/(A t^C)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-ill-conditioned-cluster
uses: [S0001]
assumes: []
concludes: []
related: [S42120, S42216, S39565, S42820, S43740, S43741, S43743, S4580]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, conditioning, rebasis, gram, open]
lean:
statement_sha: 2b0446036149157c
---

## Statement

There are constants $A\ge1$ and $C>0$ such that for every $n\ge1$ and every list of $t\ge1$ stabilizer states $s_1,\dots,s_t$ on $n$ qubits there is a list $U$ of unit stabilizer states on $n$ qubits with $|U|\le At^C$, $\lambda_{\min}(G(U))\ge A^{-1}t^{-C}$ and $\mathrm{span}\{s_1,\dots,s_t\}\subseteq\mathrm{span}\,U$.

## Description

The frame form of the re-basis lemma that the [[S42216]] attempts ask for (`attacks/auto-S42216-n-aware-conditioning/README.md#04-rebasis`, Next). It implies a positive answer to [[S42120]] with $\mathcal S_{\rm opt}(k)\le A^2k^{2C}$ ([[S43743]]), hence the goal [[S41800]] through [[S42121]], and also [[S39565]] and [[S42216]].

Evidence. The ill-conditioned lists of [[S40641]] and [[S43740]] ($\lambda_{\min}<2^{-L}$) have frames of sizes $L+1$ and $2L+1$ with $\lambda_{\min}\ge\frac34$ and $\frac12$ ([[S42820]], [[S43740]]). Two non-parallel stabilizer states form their own frame ($\lambda_{\min}\ge1-2^{-1/2}$). Lists inside a small stabilizer code have the code's orthonormal stabilizer basis as a frame; this helps only when the code is small, since already $|0^n\rangle,|{+}^n\rangle$ lie in no proper code.

What a proof must do. By [[S43741]], the partner list of a tree through the list is no better conditioned than the list unless partners repeat. So the frame has to use stabilizer states outside the list, as the $u_k$ and $z_k$ of S42820 and S43740 do. A counterexample is a family of lists, with $t\to\infty$, such that for every $A,C$ some list of the family has no frame $U$ with $|U|\le At^C$ and $\lambda_{\min}(G(U))\ge A^{-1}t^{-C}$.

Relation to [[S42120]]. HF is the structural form: the polynomial certificates of span extent cited here ([[S2300]](1), [[S42820]], [[S43740]]) are frames. The converse ($\mathcal S_{\rm opt}$ polynomial implies HF) is not known.

## Evidence

`attacks/auto-S42216-ill-conditioned-cluster/README.md#03-frame-conjecture`.

## History

- 2026-12-02 stated by agent E (claim S42216, pull request 121).
- 2026-12-02 Description reworded after the referee of S43743 (`attacks/auto-S42216-ill-conditioned-cluster/referees.md#03-referee-s43743`, optional remarks 1-4): non-parallel pairs, small codes only, counterexample as a family, certificate claim restricted to the ones cited. Statement unchanged.
