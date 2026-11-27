---
id: S38685
aliases: [S38685]
kind: conjecture
title: Conj BK*_dim,ell - in the capped window some optimal decomposition of W_m^(j+ell), ell = ceil(m^theta), and some stabilizer-preserving linear map F with chi(F W_m^(j+ell)) >= chi(W_m^j) have dim span{F t} <= (1 - delta') |T|; weaker than BK*, implies TG''
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38501, S38502, S38686, S38687, S38297, S38298, S38680, S38681, S38683, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-tower, BK-star, kernel, multi-block, conjecture, choice-of-decomposition]
lean:
statement_sha: 5be73c17f3bcdc84
---

## Statement

There are $\delta'\in(0,1)$, $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$ and $m_0$ such that, with $\delta=\frac{\delta'}{1-\delta'}$, $\ell=\lceil m^\theta\rceil$ and $s=\lceil\frac{3\log_2m}{\log_2(1+\delta)}\rceil$, for all integers $m\ge m_0$ and $1\le j\le\ell s$ with $\chi(W_m^{\otimes(j+\ell)})<m^{2+\epsilon}$, there exist a set $T$ of $\chi(W_m^{\otimes(j+\ell)})$ stabilizer states whose span contains $W_m^{\otimes(j+\ell)}$, a qubit set $R'$, and a linear map $F$ from vectors on the $(j+\ell)m$ qubits to vectors on $R'$ that sends every stabilizer state to a stabilizer state or to $0$, such that $\chi\big(F(W_m^{\otimes(j+\ell)})\big)\ge\chi(W_m^{\otimes j})$ and $\dim\mathrm{span}\{Ft:t\in T\}\le(1-\delta')|T|$.

## Description

The weakest kernel form of BK$^*$ ([[S38501]]) isolated by line 03 of round 59. Two weakenings:
- linear dependence among the images replaces "few rays", as in remark 1 of the round-59 brief and [[S38680]];
- the contracted part may be $\ell$ blocks, so the image need only keep rank $\chi(W_m^{\otimes j})$, and the kernel may absorb $\ell$ steps of growth. TG$''$ ([[S38297]]) is exactly the growth statement this feeds.

At $\theta=0$ it is the kernel form BK$^*_{\dim}$ of BK$^*$ on the range $j\le s$. Natural witnesses are $\ell$-block product bras $\bigotimes_b\langle\sigma_b|_{B_b}$ with every $\langle\sigma_b|W_m\rangle\ne0$ (image a multiple of $W_m^{\otimes j}$), and swap-symmetric multi-block contractions ([[S38682]]).

Relations: implies TG$''$ hence [[S0023]] ([[S38686]] with [[S38298]]); implied by BK$^*$ ([[S38687]]), hence by BK ([[S38335]]).

Restatement checks.
1. Not TG$''$ in disguise: it asks for a witness map with a large kernel on an optimal span. TG$''$ $\Rightarrow$ this is unknown; it is the lossless-contraction question of `03-choice-of-decomposition.md` §1.6(3) across $\ell$ steps.
2. The $T$-analogue at $\ell=1$ fails as it must: $\chi(T^{\otimes2})=\chi(T)=2$, and no admissible $F$ with $\chi(F\,T^{\otimes2})\ge2$ loses dimension on a $2$-dimensional span. For $\ell\ge2$ a magic-block analogue would be circular (round-59 brief, risks), so nothing is claimed.
3. A version with an arbitrary base in place of $W_m^{\otimes j}$ and no cap would give uniform growth, too strong (S38190 check (5)).
4. Holds for product decompositions (not known to be optimal): an $\ell$-block bra merges all terms sharing their uncontracted factor.
5. A refutation needs decompositions proved optimal. One-block contractions are admissible witnesses here, since their image has rank $\chi(W_m^{\otimes(j+\ell-1)})\ge\chi(W_m^{\otimes j})$. So every optimal span of the tower in the window would then be collapse-free at level $\delta'K$ on every block: it would carry the full profile of [[S38683]] and be CZ-invariant on no block ([[S38684]]).

Concrete routes (sufficient on one optimal span, `03-choice-of-decomposition.md` §2.3): Pauli-pair content $\ge2\delta'K$; antisymmetric part of $V\cap AV$ $\ge\delta'K$ for an involutive symmetry $A$; product content in one Clifford frame of a block $\gtrsim3\delta'K$.

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §2.1–§2.3.

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
