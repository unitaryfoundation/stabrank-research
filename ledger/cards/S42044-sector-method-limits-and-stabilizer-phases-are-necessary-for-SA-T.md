---
id: S42044
aliases: [S42044]
kind: theorem
title: barrier - one-qubit sector certificates exist only for five letter pairs, and SA fails for product dictionaries of non-stabilizer letters of fidelity F, so a proof of SA_T must use stabilizer phases
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-product-spans
uses: [S0001, S0040]
related: [S41673, S41670, S41819, S42043]
proofs: [attacks/auto-S41673-product-spans/01-product-spans.md]
referees: [attacks/auto-S41673-product-spans/03-referee-S42044.md]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification, product-states, barrier]
lean:
statement_sha: 0b16dfc37c0f5cd5
---

## Statement

Let $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $F=\cos^2(\pi/8)$, $\xi=1/F$, and for one-qubit states $a,b$ with $\langle T|a\rangle\langle T|b\rangle\ne0$ let $k(a,b)=\langle a|b\rangle/(\langle a|T\rangle\langle T|b\rangle)$.

1. For a set $L$ of one-qubit stabilizer states, there are $q\ge0$ and a diagonal $D\succeq0$ on $L$ with $k|_{L\times L}\succeq qJ+D$ and $q+\min_aD(a,a)\ge\xi$ ($J$ the all-ones matrix) if and only if $|L|=1$ or $L$ is one of $\{|+\rangle,|{+i}\rangle\}$, $\{|-\rangle,|{-i}\rangle\}$, $\{|0\rangle,|1\rangle\}$, $\{|+\rangle,|-\rangle\}$, $\{|{+i}\rangle,|{-i}\rangle\}$.
2. Let $u,u'$ be one-qubit states with $|\langle T|u\rangle|^2=|\langle T|u'\rangle|^2=F$ whose Bloch vectors differ by a rotation of angle $\varphi\notin\{0,\pi\}$ about the Bloch vector of $T$. Then there is $m$ with
$$\|P_{\mathrm{span}(u^{\otimes m},\,u'^{\otimes m})}|T\rangle^{\otimes m}\|^2\ >\ 2F^m .$$
For $\varphi=\pi/2$ this holds for every $8\le m\le27$, and at $m=13$ the left side is $1.1184\cdot2F^{13}$ (to four decimals). For $\varphi=\pi$ it fails for every $m$.

## Description

What it says. Part 1: the one-qubit inequality behind [[S41670]] and [[S42043]] (the "sector method", here even with unequal diagonal weights) is available exactly for a single letter and five two-letter sets. Every proof of subadditive capture SA_T ([[S41673]]) that minorises the kernel qubit by qubit stops at a qubit that carries three or more letters (rank: $k$ has rank 2 on the six stabilizer states) or one of the ten other pairs (a top letter forces its row of $k-qJ-D$ to vanish, which needs $k(a,b)$ real in $[0,\xi]$; middle with bottom fails a $2\times2$ determinant). This corrects the remark in [[S41670]] that the method "works for a local basis".

Part 2: the analogue of SA_T for product dictionaries is false as soon as the two letters of fidelity $F$ are not antipodal on the fidelity-$F$ circle around $T$. The only fidelity-$F$ stabilizer states are the antipodal top pair, and [[S41819]] proves SA_T for all 2-dimensional stabilizer spans. So any proof of SA_T must use the phases of stabilizer overlaps, not only the fidelity $F$ of each letter and product structure. Tensor powers of the $m=13$ span give capture $(1.118)^t\cdot2^tF^{13t}$ on $13t$ qubits: for the dictionary $\{u,u'\}^{\otimes n}$ the approximation exponent is strictly below $\log_2\xi$. This complements item 5 of [[S41673]], where the target changes; here the target is $T^{\otimes n}$ itself.

Proof of part 2 (pointer, Proposition 4). $k(u,u')=\gamma=1+\kappa e^{i\varphi}$ ($\kappa=3-2\sqrt2$), $k(u,u)=\xi=1+\kappa$, and the ratio of the capture to $2F^m$ is $(1-\mathrm{Re}\,g)/(1-|g|^2)$ with $g=(\gamma/\xi)^m$. This is $>1$ whenever $\mathrm{Re}\,g<0$, which happens for some $m$ because $\arg\gamma\in(-\frac\pi2,\frac\pi2)\setminus\{0\}$. At $\varphi=\pi/2$, $|\gamma/\xi|^2=\frac34$ and $\arg\gamma=\arctan\kappa$.

Does not move [[S41800]] or [[S41810]]. It is a barrier for methods on [[S41673]].

## Evidence

`attacks/auto-S41673-product-spans/01-product-spans.md`, Proposition 3 (part 1) and Proposition 4 (part 2). Numerical check of the case $D=(\xi-q)I$ of part 1 on all 15 stabilizer pairs, and of the ratio in part 2 for $m\le30$ (closed form against a direct Gram solve): `attacks/auto-S41673-product-spans/check_pairs.py`.

## History

- 2026-12-02 created by agent A (claim PR #29, ids S42043-S42079).
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S41673-product-spans/03-referee-S42044.md`), all values recomputed by hand; the referee confirms $8\le m\le27$ is the exact first run with ratio above $1$ at $\varphi=\pi/2$. Remarks fixed in the script: the two middle-letter labels in `check_pairs.py` were swapped (labels only), and its docstring promised an exact test it does not run.
