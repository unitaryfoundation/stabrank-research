---
id: S38610
aliases: [S38610]
kind: conjecture
title: Conj BK*_theta (polynomial kernel) - on the PG range some optimal span of W_m^(j+1) and some stabilizer-preserving map F with chi(F W_m^(j+1)) >= chi(W_m^j) have dim F(V) <= (1 - c m^-theta) dim V; weakest witness form, implies PG_theta and S0023
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38601, S38611, S38612, S38613, S38614, S38299, S38300, S38298, S38501]
proofs: []
referees: []
superseded_by:
tags: [W-tower, admissible-map, kernel, conjecture, polynomial-gain]
lean:
statement_sha: 6ccd298f94615b83
---

## Statement

There are $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$, $c\in(0,1)$ and $m_0$ such that for all integers $m\ge m_0$ and $1\le j\le\lceil m^\theta\rceil\log_2^2m$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, there exist a linear space $V$ spanned by stabilizer states with $W_m^{\otimes(j+1)}\in V$ and $\dim V=\chi(W_m^{\otimes(j+1)})$, a qubit set $R'$, and a linear map $F$ from vectors on the $(j+1)m$ qubits to vectors on $R'$ that sends every stabilizer state to a stabilizer state or to $0$, such that $\chi\big(F(W_m^{\otimes(j+1)})\big)\ge\chi(W_m^{\otimes j})$ and $\dim F(V)\le(1-c\,m^{-\theta})\dim V$.

## Description

The smallest open statement found by round 59 line 01 (`attacks/round59-bk-star/01-linear-merge-law.md` §2): BK$^*_{\dim}$ (S38601) with the kernel fraction $cm^{-\theta}$ instead of a constant, on the height range of PG$_\theta$ (S38299). Implies PG$_\theta$ (S38611), hence TG$''$ (S38300) and S0023 (S38298). Implied by BK$^*_{\dim}$ for every $\theta$ (S38612), hence by BK$^*$ and BK, and by its block-bra form SK$_\theta$ (S38614).

Restatement checks. (1) Not PG$_\theta$ in disguise: PG$_\theta$ can hold through the waste factor $\dim F(V)/\chi(F\Phi)$ of every good map (gain factorization, S38600); the converse is not known. (2) Genuinely weaker than BK$^*_{\dim}$: polynomially small kernel, any linear dependence counts; the longer height range costs nothing under BK$^*_{\dim}$ (S38612). (3) False for the $T$-analogue, as it must be: if $\chi(\phi\otimes\Psi)=\chi(\Psi)$, every good admissible map is injective on every optimal span (S38600). (4) Already true at $(m,j)$ whenever, across some block, an optimal span carries a code skeleton of mass $\ge(cm^{-\theta}+\frac{40}m)\dim V$ (S38607 with S38604(iv)): low-entanglement terms (a $12\cdot2^\rho(cm^{-\theta}+\frac{40}m)$ fraction of entanglement $\le\rho$), products, closed Pauli-partner classes. A counterexample needs, across every block, terms of entanglement $\ge\theta\log_2m-O(1)$ and a span nearly free of code skeletons (the $T\otimes T$ picture, S38608). (5) The uncapped version uniform over all $\Psi$ would give growth $1+cm_0^{-\theta}$ per block at fixed $m_0$, hence exponential lower bounds for $\chi(T^{\otimes N})$ through the round-57 transfers; flagged too strong (S38190 check (5)). (6) Not vacuous: $j=1$ is in range for large $m$; there TG$'$ holds (S37700) but no witness map is known. (7) A refutation needs spans proved optimal.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.6, §2.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
