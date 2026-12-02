---
id: S42045
aliases: [S42045]
kind: theorem
title: block partition certificates give SA_T for block-product spans, including spans with Bell-pair blocks
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-entangled-spans
uses: [S0001, S0040]
related: [S41673, S41670, S42043, S42044, S41819, S42041, S42046]
proofs: [attacks/auto-S41673-entangled-spans/01-block-certificates.md]
referees: [attacks/auto-S41673-entangled-spans/02-referee-S42045.md]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification, entangled-spans]
lean:
statement_sha: 23aead6b5864ed58
---

## Statement

Let $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $F=\cos^2(\pi/8)$, $\xi=1/F$. For $b$-qubit stabilizer states $a,c$ with $\langle T^{\otimes b}|a\rangle\langle T^{\otimes b}|c\rangle\ne0$ let $k(a,c)=\langle a|c\rangle/(\overline{\langle T^{\otimes b}|a\rangle}\,\langle T^{\otimes b}|c\rangle)$. Call a finite set $L$ of such states *certified* if there are weights $w_P\ge0$ on the set partitions $P$ of $L$ with $\sum_Pw_P=\xi^b$ and $k|_{L\times L}-\sum_Pw_PE_P\succeq0$, where $E_P(a,c)=1$ if $a,c$ lie in one class of $P$ and $0$ otherwise.

1. Let $n=bm$, let $L_1,\dots,L_m$ be certified sets of $b$-qubit stabilizer states, and let $W$ be spanned by $R$ product states $A_1\otimes\dots\otimes A_m$ with $A_j\in L_j$. Then $\|P_W|T\rangle^{\otimes n}\|^2\le R\,F^n$.
2. For $b=2$ the set $\{|{+}\rangle|{+}\rangle,\ |{+i}\rangle|{+}\rangle,\ |{+i}\rangle|{+i}\rangle,\ (|00\rangle+i|11\rangle)/\sqrt2\}$ is certified, with $|{\pm}\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$ and $|{+i}\rangle=(|0\rangle+i|1\rangle)/\sqrt2$.

## Description

What it says. Part 1 is the sector method of [[S41670]] and [[S42043]] run block by block, with any set partition allowed in the minorant (the old method uses only the one-class and the singleton partitions). It contains [[S42043]]: a qubit-wise certificate is a block certificate of the product partitions. Part 2 gives the first certified set with an entangled letter: Bell pairs $(|00\rangle+i|11\rangle)/\sqrt2$, which have fidelity $\tfrac12$ with $T^{\otimes2}$ (the largest among entangled two-qubit stabilizer states), can sit next to three of the four top letters. So SA_T ([[S41673]]) holds for every span of states that are, on each pair of qubits, either one of those three top products or that Bell pair. Such spans contain entangled states and are not covered by [[S41670]], [[S42043]], [[S41819]] or [[S42041]].

Proof (pointer `attacks/auto-S41673-entangled-spans/01-block-certificates.md`). Part 1: Schur products of the block minorants give $K\succeq\sum\prod_jw^{(j)}_{P_j}E_{(P_j)}$ on the words, each $E_{(P_j)}$ is a same-class matrix with at most $R$ classes, and Cauchy-Schwarz over the classes bounds the capture; the refined bound $F^n(\mathbb E[1/N])^{-1}$ also holds. Part 2: all off-diagonal $k$ are real ($1-\kappa$, $\xi(1-\kappa)$, $(1-\kappa)^2$ or $\xi$, with $\kappa=3-2\sqrt2$), and five explicit cut weights $2\kappa,2\kappa,\kappa^2,\kappa,\kappa^2$ (total $5\kappa+2\kappa^2<\xi^2$) reproduce $\xi^2-k$ exactly, leaving $k-M=\mathrm{diag}(0,0,0,2-\xi^2)$.

Limits. The top set $\{|{+}\rangle,|{+i}\rangle\}^{\otimes2}$ cannot be enlarged by any letter ([[S42046]]); the method stays barred from three letters on a qubit ([[S42044]]) unless lower-fidelity neighbours pay for it.

Does not move [[S41800]] or [[S41810]]: block-product spans are far from the entangled spans those goals need.

## Evidence

`attacks/auto-S41673-entangled-spans/01-block-certificates.md` (Theorem 1, Proposition 2). The numbers in part 2 are checked by `attacks/auto-S41673-entangled-spans/check_beta.py` and `attacks/auto-S41673-entangled-spans/top_plus_one.py`.

## History

- 2026-12-02 created by agent A (claim PR #38, ids S42045-S42079).
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S41673-entangled-spans/02-referee-S42045.md`): part 1 checked including dependent spanning words; every kernel value, distance and cut weight of part 2 recomputed by hand (leftover one-class weight $18\sqrt2-25>0$, $k-M=\mathrm{diag}(0,0,0,16\sqrt2-22)$). The Description's side claims were not refereed.
