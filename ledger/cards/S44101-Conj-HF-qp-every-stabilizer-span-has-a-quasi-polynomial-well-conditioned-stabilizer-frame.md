---
id: S44101
aliases: [S44101]
kind: conjecture
title: Conj HF_qp - every span of t stabilizer states lies in the span of at most 2^(A log2^a(2t)) unit stabilizer states whose Gram matrix has smallest eigenvalue at least 2^(-A log2^a(2t)), constants independent of n
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-product-frames
uses: [S0001]
assumes: []
concludes: []
related: [S43742, S44100, S44102, S39565, S43822, S43460]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, gram, open]
lean:
statement_sha: 40abb922a34cc93c
---

## Statement

There are constants $A\ge1$ and $a\ge1$ such that for every $n\ge1$ and every list of $t\ge1$ stabilizer states $s_1,\dots,s_t$ on $n$ qubits there is a list $U$ of unit stabilizer states on $n$ qubits with $\mathrm{span}\{s_1,\dots,s_t\}\subseteq\mathrm{span}\,U$, $|U|\le2^{A\log_2^a(2t)}$ and $\lambda_{\min}(G(U))\ge2^{-A\log_2^a(2t)}$.

## Description

This is the quasi-polynomial form of HF ([[S43742]]). HF implies it with $a=1$. It reaches [[S39565]] by [[S44102]], hence the goal [[S41800]] through [[S41811]].

Evidence: [[S44100]] proves it with $a=2$ for lists of block-product stabilizer states with blocks of bounded size, uniformly in $n$. That includes every list of product stabilizer states. The splitting method loses a factor $\log t$ in the exponent from its depth, which is why the quasi-polynomial form is the natural target for it.

A counterexample is a family of lists, with $t\to\infty$, in which for every $A,a$ some list has no frame within the bounds. All pairwise overlaps of such a list that is also closed are $0$ or at most $2^{-3/2}$ ([[S43821]]).

## Evidence

`attacks/auto-S43742-product-frames/README.md#02-hf-qp`.

## History

- 2026-12-03 stated by agent E (claim S43742, pull request 130). Searched the cards around [[S43742]], [[S43822]], [[S43460]] and [[S40887]] and the `conditioning` and `superspace` tags: no quasi-polynomial frame conjecture was found.
