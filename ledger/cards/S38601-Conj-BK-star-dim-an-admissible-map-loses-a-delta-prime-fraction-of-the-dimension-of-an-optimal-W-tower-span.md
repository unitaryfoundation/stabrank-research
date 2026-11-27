---
id: S38601
aliases: [S38601]
kind: conjecture
title: Conj BK*_dim - in the capped window some optimal span of W_m^(j+1) and some stabilizer-preserving linear map F with chi(F W_m^(j+1)) >= chi(W_m^j) have dim F(V) <= (1 - delta') dim V; linear form of BK*, implies TG'
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38501, S38502, S38600, S38602, S38603, S38610, S38612, S38190]
proofs: []
referees: []
superseded_by:
tags: [W-tower, admissible-map, kernel, conjecture]
lean:
statement_sha: ba7de85588fd5431
---

## Statement

There are $\delta'\in(0,1)$, $\epsilon\in(0,1]$ and $m_0$ such that, with $\delta=\frac{\delta'}{1-\delta'}$, for all integers $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, there exist a linear space $V$ spanned by stabilizer states with $W_m^{\otimes(j+1)}\in V$ and $\dim V=\chi(W_m^{\otimes(j+1)})$, a qubit set $R'$, and a linear map $F$ from vectors on the $(j+1)m$ qubits to vectors on $R'$ that sends every stabilizer state to a stabilizer state or to $0$, such that $\chi\big(F(W_m^{\otimes(j+1)})\big)\ge\chi(W_m^{\otimes j})$ and $\dim F(V)\le(1-\delta')\dim V$.

## Description

The coordinator's remark 1 of round 59, checked in `attacks/round59-bk-star/01-linear-merge-law.md` §1.1. $V$ is the span of an optimal decomposition (optimal decompositions are linearly independent), and $\dim F(V)=\dim V-\dim(V\cap\ker F)$: any linear dependence among the images $Ft$ counts, not only kills and merges. It depends on $V$ only. Implied by BK$^*$ (S38603), implies TG$'$ (S38602), implies BK$^*_\theta$ (S38612).

For $F=\langle\sigma|_C\otimes I$ ($\sigma$ a stabilizer state on one block $C$ with $\langle\sigma|W_m\rangle\ne0$) it says that the stabilizer hyperplane $\sigma^\perp$ of $\mathcal H_C$, not containing $W_m$, cuts $V$ (as $\sigma^\perp\otimes\mathcal H_{\rm rest}$) in dimension $\ge\delta'\dim V$.

Restatement checks. (1) Not TG$'$ in disguise: TG$'$ can hold through the waste factor $\dim F(V)/\chi(F\Phi)$ of every good map (S38600 gain factorization); BK$^*_{\dim}\Leftarrow$TG$'$ is not known. (2) Weaker than BK$^*$ (S38501): rays $\ge\dim F(V)$; strictly weaker in general (three non-parallel dependent images). (3) The $T$-analogue fails as it must: if $\chi(\phi\otimes\Psi)=\chi(\Psi)$ every good admissible map is injective on every optimal span (S38600, S38608). (4) Holds for product spans (any $\sigma$ with $\langle\sigma|W_m\rangle\ne0$), which are not known optimal. (5) A counterexample needs optimal spans nearly free of code skeletons across every block (S38607, S38609(c)) and, by RB, terms of entanglement $\to\infty$ with every block. (6) The uncapped version uniform over all $\Psi$ is too strong (S38190 check (5)).

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.1, §2.

## History

- 2026-11-23 created in round 59 by line 01 (coordinator's remark 1).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
