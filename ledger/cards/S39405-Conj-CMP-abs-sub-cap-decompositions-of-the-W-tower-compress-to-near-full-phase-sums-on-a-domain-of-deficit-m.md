---
id: S39405
aliases: [S39405]
kind: conjecture
title: Conj CMP_abs - at some height J(m) <= m^eta, every decomposition of W_m^(J) below m^(2+eps) has an affine domain of support deficit >= m on which its effective count is at most m^o(1) times its size
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39400]
assumes: []
concludes: []
related: [S39403, S39404, S39406, S39407, S38018, S38253, S39264, S38190]
proofs: []
referees: []
superseded_by:
tags: [W-tower, compression, uncertainty-principle, open, round60]
lean:
statement_sha: 7e19eeccefed72a8
---

## Statement

There is $\epsilon_1\in(0,1]$ such that for every $\epsilon\in(0,\epsilon_1]$ there are $\eta\in[0,\frac\epsilon2)$, a function $J:\mathbb N\to\mathbb N$ with $1\le J(m)\le m^\eta$, a function $\zeta:\mathbb N\to[0,\infty)$ with $\zeta(m)\to0$, and $m_0$, such that for every $m\ge m_0$ and every decomposition $T$ of $W_m^{\otimes J(m)}$ into stabilizer states with $|T|<m^{2+\epsilon}$ there is an affine subspace $D\subseteq\mathbb F_2^{mJ(m)}$ with $W_m^{\otimes J(m)}|_D\ne0$, $\mathrm{def}_D(W_m^{\otimes J(m)}|_D)\ge m$ and $K^D_{\rm eff}(T)\le m^{\zeta(m)}|T|$ (notation of [[S39400]]).

## Description

The W-specific half of the absolute skeleton uncertainty principle: QUP ([[S39404]]) and CMP$_{\rm abs}$ together give the goal ([[S39406]]). It asks that hypothetical sub-cap decompositions of the tower be made of terms that are almost full on a domain where the tower is sparse. Natural domain: $D=O^{J}$ (product of odd cosets, deficit $J(m-1-\log_2m)$). There it asks that every term have total $Z$-support codimension $o(\log m)$, counting missing units and cross-block support correlation ([[S39403]](c): every term, not most).

Restatement check.
- Holds vacuously if $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$, e.g. under TG$'$ ([[S38190]], proof of S38191).
- Under QUP it is equivalent to that tower bound: it is the tower bound modulo direction 2, not a restatement while QUP is open.
- Calibration [[S39403]](b) forces $J(m)\ge3$; at $J\ge3$ products exceed the cap.
- The threshold $\mathrm{def}_D\ge m$ cannot be met over one $W$ block on a full-support base (deficit $\le m-1$), so it is tower-specific and [[S39264]] does not apply.
- [[S38253]](i): the twisted family $t_\pi$ costs $2^m$ per term; CMP says such support twisting is absent or cheap below the cap.
- Not a profile relation, so [[S38471]] does not obstruct.

General compression exponent: with $K_{\rm eff}\le|T|^a$ in place of $m^{\zeta}|T|$, the reduction needs $\gamma a<\frac12$.

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.6, §1.9.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
