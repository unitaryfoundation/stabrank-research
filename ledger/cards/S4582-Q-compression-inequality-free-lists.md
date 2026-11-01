---
id: S4582
aliases: [S4582]
kind: question
title: Q - the compression inequality for the peak kernel of free lists
status: stated
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4460, S4464, S4564]
assumes: []
concludes: []
related: [S4453, S4543, S4545]
proofs: []
referees: []
superseded_by:
tags: [question, peak-kernel, free-lists]
lean:
statement_sha: 8933711c2c3a24d2
---

## Statement

Let $p_1,\dots,p_m$ be nonconstant phases on independent blocks, normalised at $x_0$, $S\subseteq\{0,1\}^m$, $\phi_t=\prod_ip_i^{t_i}$, and $K_S=K_{\mathrm{span}(\phi_t:t\in S)}(x_0)$ with $K_\emptyset=0$. For $b\in\{0,1\}$ let $S_b=\{t'\in\{0,1\}^{m-1}:(t',b)\in S\}$. Does $K_S\le K_{S_0\cup S_1}+3K_{S_0\cap S_1}$ hold for every such $S$?

## Description

A yes gives $K_S\le|S|^2$ by compression to a down-set and S4464, so free lists would be polynomial, against the quasipolynomial loss $s^{O(\log s)}$ of S4564. By S4453 density has exponent 2. There is no cost when $S_0\cap S_1=\emptyset$.

The natural map moves the part of the second component orthogonal to the span on $S_0\cap S_1$ into the first component, and it need not decrease the norm. The failure of $K_V\le s^2$ at S4532 does not touch this question: S4532 is a seven-letter alphabet on one block, and here every alphabet is binary.

## Evidence

`attacks/round40-conditioning/M03-report.md`, item 3 and Next step; `attacks/round40-conditioning/M03-note.md`, Section 7.5.

## History

- 2026-10-31 created in round 40 by the coordinator from the next step of line M03.
