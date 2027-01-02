---
id: S48137
aliases: [S48137]
kind: lemma
title: "Three nonzero coefficients at the last site admit a common saving"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47967, S47994, S48001, S48124]
assumes: []
concludes: []
related: [S48127]
proofs: [attacks/auto-S47962-cat-contraction/LAST.md, attacks/auto-S47962-cat-contraction/verify_last.py, attacks/auto-S47962-cat-contraction/README.md]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 42d91d9f0871fcb9
---

## Statement

Let $A=|0^6\rangle-i|1^6\rangle$, let $B$ be the indicator of even strings on six bits and let $K$ equal $(-1)^{|y|/2}$ on even strings and zero elsewhere. Put $\alpha=(-1+i)/2$ and apply $\pi=\langle0|+e^{-i\pi/4}\langle1|$ to one bit. If $a,b,c$ are nonzero real numbers and $p$ is an admissible price attaining $x=p(T)=2^{c_T}$, then for $s=\max(x,1.3145375)$
$$
 p(\pi(2aA+\alpha bB+\bar\alpha cK))/s < 3(1-300011/10^9).
$$

## Description

In 61 copies the two classes with counts $(21,20,20)$ and $(20,21,20)$ give independent points of a real plane. One correction cancels both. Fixed outputs on the projected sites share a single control across all 61 copies.

## Evidence

LAST.md, Section 1, and the first row checked by verify_last.py.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
