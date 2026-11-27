---
id: S39407
aliases: [S39407]
kind: conjecture
title: Conj CMP_stall - at every stall step of the W tower some optimal decomposition of W_m^(j+1) has an affine domain of support deficit >= m on which its effective count is at most m^o(1) times its size
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39400]
assumes: []
concludes: []
related: [S38721, S38190, S38251, S38252, S38440, S39220, S39222, S39403, S39404, S39405, S39408, S38253, S38299, S38411, S39024, S38471, S39264]
proofs: []
referees: []
superseded_by:
tags: [W-tower, stall, compression, uncertainty-principle, open, round60]
lean:
statement_sha: fb50bb71c114ca5e
---

## Statement

There are $\delta\in(0,1]$ and $\epsilon_1\in(0,1]$ such that for every $\epsilon\in(0,\epsilon_1]$ there are a function $\zeta:\mathbb N\to[0,\infty)$ with $\zeta(m)\to0$ and $m_0$ with the following property. Whenever $m\ge m_0$, $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ and $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$, some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ has an affine subspace $D\subseteq\mathbb F_2^{m(j+1)}$ with $W_m^{\otimes(j+1)}|_D\ne0$, $\mathrm{def}_D(W_m^{\otimes(j+1)}|_D)\ge m$ and $K^D_{\rm eff}(T)\le m^{\zeta(m)}|T|$ (notation of [[S39400]]).

## Description

The relative (stall) form of skeleton uncertainty, W-specific half. With QUP ([[S39404]]) it gives TG$'$ ([[S39408]]). Hypotheses available at a stall step, for every block simultaneously by block symmetry: near-full, twisted, incoherent terms ([[S38251]]); entanglement ([[S38252]]); support code ([[S39220]]); common complete set of $\Theta(1/\delta)$ units ([[S39222]]); service count $\sum_t(m-|S_t|)<\delta m\chi(W_m^{\otimes j})$ per block.

What it asks at $D=O^{j+1}$: every term of total $Z$-support codimension $o(\log m)$, counting missing units per block and cross-block support correlation; every term, not most ([[S39403]](c)). Known: fewer than $\delta m$ missing units per block on average. Gap: from linear-average to logarithmic-uniform. Codimension $\le c\log_2m$ for every term would already finish with QUP$_\gamma$, $\gamma<\frac1{2+c}$ (SKETCH, same proof).

Restatement check.
- [[S38721]]: a stall-form statement with a structural conclusion. TG$'$ at $(\delta,\epsilon_1)$ implies it vacuously, since a stall at $\epsilon\le\epsilon_1$ is a stall at $\epsilon_1$. Under QUP it is equivalent to TG$'$. It is TG$'$ modulo direction 2, and not a restatement while QUP is open.
- Calibration: $(m,1)$ is never a stall step for large $m$ (S38721(iv)), so it is vacuous where [[S39403]](a),(b) bite.
- The threshold $\mathrm{def}_D\ge m$ needs at least two sparse blocks, so it is not base-uniform ([[S39264]] does not apply).
- [[S38253]](i): $t_\pi$-type support twisting is what it excludes.
- No implication either way with IR$'_m$ ([[S38411]]) or CG$_\theta$ ([[S39024]]); not a profile relation ([[S38471]]).
- The PG analogue (stall factor $1+cm^{-\theta}$) would give PG$_\theta$ ([[S38299]]); not carded.

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.7, §1.8, §1.11.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
