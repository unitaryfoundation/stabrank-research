---
id: S4542
aliases: [S4542]
kind: theorem
title: The E(6) gadget - exact Gram matrix, exactly seven phases and eleven stabilizer rays in its span, and rigidity of the six-dimensional spans V^(j)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S3505, S4460, S4532, S4540]
assumes: []
concludes: []
related: [S0120, S0137, S0039, S4541, S4471]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U01.md]
superseded_by:
tags: [gadget, gram, phase-basis, rigid, full-support, delta-0, round40]
lean:
statement_sha: 03813b8e1fa2ba41
---

## Statement

Let $\omega_1,\dots,\omega_7$ be the phases of S4532, $J=\{1,2,3,4,5,7\}$, $\chi_j=\omega_j\omega_6=(-1)^{f_j}$, $X=\{1,2,5\}$, $Y=\{3,4,7\}$. For $x\ne0$ let $P(x)=\{j\in J:f_j(x)=0\}$, and let $n_P=\#\{x\ne0:P(x)=P\}$.

1. $P(x)$ is a pair for all $x\ne0$, $n_P=9$ if $P\subset Y$, and $n_P=3$ for the other twelve pairs.
2. $\mathbb E\chi_j=-\frac12$ on $X$, $-\frac18$ on $Y$; $\mathbb E\chi_j\chi_l=\frac14$ for $j\ne l$ in $X$, and $-\frac18$ for all other $j\ne l$. The Gram matrix of the seven phases has eigenvalues $\frac34,\frac34,\frac98,\frac98$ and $t/8$ for the three roots of $t^3-26t^2+156t-108$, the least being $0.09928\ldots$
3. For $a\in X$, $D_a=\{f_a=0\}$ is a four-dimensional flat. The stabilizer rays in $\mathrm{span}(\omega_1,\dots,\omega_7)$ are exactly the seven phases, $\delta_0$, and the three $\omega_6\mathbf 1_{D_a}$, $a\in X$. In particular the span contains exactly seven phases, and $\lambda^*=0.09928\ldots$
4. Let $V^{(j)}=\mathrm{span}(\omega_l:l\ne j)$. Each contains exactly its six phases. $V^{(6)}$ has exactly six stabilizer rays, so it is rigid in the sense of S0120. $V^{(j)}$ has eight rays for $j\in X$ and nine for $j\in Y$, so it is not rigid. And $\lambda^*(V^{(6)})=(9-3\sqrt2)/8$; for $j\in X$, $8\lambda^*(V^{(j)})$ is the least root of $t^3-24t^2+147t-162$ (so $\lambda^*\approx0.176$); for $j\in Y$, it is the least root of $t^3-27t^2+180t-216$ (so $\lambda^*\approx0.192$).

## Description

Answers the rigidity half of S0137(a), by hand. The depth half, $a_{\max}$, is not addressed. For line M01: no tiny $\lambda^*$ comes from the gadget minus a phase. For line M04: the partition $X\sqcup Y$ is the structure of the gadget. On $X$ the $f_a$ have rank 2, on $Y$ rank 6, and on $\{x_0=x_2=0\}$ the map $x\mapsto P(x)$ is constant on the planes of a spread of $\mathbb F_2^4$.

Proof idea. All functions in the span are functions of $P(x)$ off $0$. A function $u+\sum v_j\chi_j$ takes the value $y_a+y_b$ on the fibre of $\{a,b\}$, for a vector $y\in\mathbb C^6$, and an independent value at $0$. Stabilizer means $y_a+y_b\in\{0,\pm1,\pm i\}$ after scaling. These $y$ are classified by reduction mod 2 in $\mathbb Z[i]$ into six types. Types with zeros off the origin are excluded by the size of the support, except $\delta_0$ and the $D_a$. Types without zeros are excluded by parity of weight, Warning's level-set bound, and the fact that the square of a phase is a character.

Checks: $Gc=\mathbf 1$ for $c=(16,8,\dots,8)$, which is $64\delta_0$ in S4460(c); the value $0.0993$ of S4532; the identity $e_2(\chi)=16\delta_0-1$.

Tensor powers: $K\le s/\lambda$ and S4532 give least eigenvalue at most $(7/64)^t$ for every phase basis of the $7^t$-dimensional span, against $0.09928^t$ for the product basis.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 3, with the table of $P(x)$ at all 63 points, Prop 3.1, Lemma 3.2, Theorem 3.3, Corollary 3.4.

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U01.md`): Correct. All five $f_j$ rederived from the sealed $q_j$, all 63 table entries recomputed, $n_P$ recounted, three cubics recomputed, Lemma 3.2 graph and every support size rechecked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
