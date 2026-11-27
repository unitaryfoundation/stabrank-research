---
id: S38501
aliases: [S38501]
kind: conjecture
title: Conj BK* (kill or merge) - in the capped window some optimal decomposition of W_m^(j+1) and some stabilizer-preserving linear map F with chi(F W_m^(j+1)) >= chi(W_m^j) leave at most (1 - delta') |T| distinct nonzero rays among the images of the terms; weaker than BK (S38335), implies TG'
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38335, S38502, S38503, S38190, S38332, S38500, S38252]
proofs: []
referees: []
superseded_by:
tags: [W-tower, kill, merge, admissible-map, conjecture]
lean:
statement_sha: e5d046aab12902b6
---

## Statement

There are $\delta'\in(0,1)$, $\epsilon\in(0,1]$ and $m_0$ such that, with $\delta=\frac{\delta'}{1-\delta'}$, for all integers $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, there exist a set $T$ of $\chi(W_m^{\otimes(j+1)})$ stabilizer states whose span contains $W_m^{\otimes(j+1)}$, a qubit set $R'$, and a linear map $F$ from vectors on the $(j+1)m$ qubits to vectors on $R'$ that sends every stabilizer state to a stabilizer state or to $0$, such that $\chi\big(F(W_m^{\otimes(j+1)})\big)\ge\chi(W_m^{\otimes j})$ and the nonzero vectors among $\{Ft:t\in T\}$ lie on at most $(1-\delta')|T|$ distinct one-dimensional subspaces.

## Description

The weakest "contraction" form of the round-58 line-03 obstruction found by its referee. A term counts as removed if $F$ kills it or makes it proportional to the image of another term (a merge). Examples of admissible $F$: $\langle\sigma|_C\otimes I$ for a stabilizer $\sigma$ on one block with $\langle\sigma|W_m\rangle\ne0$ (then $FW_m^{\otimes(j+1)}=\langle\sigma|W_m\rangle W_m^{\otimes j}$), line 01's two-point twisted contractions $\langle e_i|+\alpha\langle x|\otimes Q$, Clifford unitaries, Pauli projectors, and their compositions.

Why merges: in product decompositions $\{s_{a}\otimes s_{b}\otimes\cdots\}$ every $\langle\sigma|_C$ maps all terms that differ only in the $C$-factor to one ray, even when $\sigma$ has full support and kills nothing; this "sharing of factors" is the mechanism behind the factor $\frac m2$ per block, and BK ([[S38335]]) does not see it.

Relations: implied by BK (S38503), implies TG$'$ ([[S38190]]) by S38502, hence the goal [[S0023]] through S38191. Not known to follow from TG$'$: growth could come from wasteful contracted decompositions with no kill or merge.

Restatement checks. (1) Not TG$'$ in disguise: it asks for a witnessing map and a collapse of the given optimal $T$. (2) The uncapped version uniform over all $\Psi$ in place of $W_m^{\otimes j}$ would give uncapped uniform growth, flagged too strong (S38190 check (5)). (3) The analogue for $T^{\otimes2}$ (gain $1$) is false, as it must be: at most one ray would leave rank $\le1<\chi(T)$. (4) Holds for product decompositions of the tower (any $\sigma$ with $\langle\sigma|W_m\rangle\ne0$ merges a $1-\frac1{\lceil m/2\rceil}$ fraction), but those are not known to be optimal. (5) A refutation needs, for the optimal decompositions, every admissible $F$ of large image rank to be injective on rays on almost all of $T$; by [[S38332]] and [[S38500]] almost all terms must then be entangled with every block at level $\to\infty$. Calibration target: $j=1$ (or below $m^{4/3}$, where TG$'$ is known by S37700 but no kill or merge witness is).

## Evidence

`attacks/round58-tower-growth/08-referee-03.md` §1.6 (attempts to break BK, item (3)).

## History

- 2026-11-23 created in round 58 by the referee of line 03 (file 08).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
