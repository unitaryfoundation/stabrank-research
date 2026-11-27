---
id: S0586
aliases: [S0586]
kind: lemma
title: lossless restriction never raises exchange-minimal depth - chi(t|F) = chi(t) implies e_min(t|F) <= e_min(t)
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0001, S0100, S0101]
related: [S0378, S0373, S0314, S0185, S0585]
proofs: [attacks/round28-amax/03-target-relative.md]
referees: [attacks/round28-amax/06-referee-r28.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [exchange, lattice, restriction, slice-and-lift]
statement_sha: 664fadccb0f223fb
---

## Statement

Let $t\in\mathbb Z[i]^{2^n}$, let $F\subseteq\mathbb F_2^n$ be an affine flat, and let $t|_F$ be the restriction of $t$ to $F$, read on $\dim F$ qubits through an affine bijection $F\cong\mathbb F_2^{\dim F}$. If $\chi(t|_F)=\chi(t)$, then $e^{\min}(t|_F)\le e^{\min}(t)$; more precisely, the restriction $\rho$ maps every rank-attaining span $V$ of $t$ injectively onto a rank-attaining span $\rho(V)$ of $t|_F$ with $e^{\min}(\rho(V),t|_F)\le e^{\min}(V,t)$. In particular, if $t=|0\rangle a+|1\rangle b$ with $\chi(a)=\chi(t)$, then $e^{\min}(a)\le e^{\min}(t)$.

## Description

Each stabilizer state of $V$ restricts to a stabilizer state on $F$ or to $0$, so $\rho(V)$ is stabilizer-spanned, contains $t|_F$ and has dimension $\ge\chi(t|_F)=\dim V$; hence $\rho$ is injective, $\rho(V)$ is rank-attaining for $t|_F$, and $\rho(L_S(V))\subseteq L_S(\rho(V))$, so $\varpi^et\in L_S(V)$ forces $\varpi^et|_F\in L_S(\rho(V))$ (Nakayama's formula [[S0101]]). Restrictions of $0/1$ targets are $0/1$ targets, so the lemma propagates lower bounds on $e^{\min}$ from small lossless restrictions upward (e.g. along the layers $\mathbf 1_{\Lambda_k}$ whenever $\chi(D^n_k)=\chi(D^{n-1}_k)$, compare [[S0314]]), and it is the depth companion of the rank inequality $\chi(t|_F)\le\chi(t)$ used in [[S0378]] and of the slice lemma [[S0373]]. It gives no upper bounds, which is what S0112 needs, and it is silent on $t_2^{(7)\otimes2}$, whose lossless restriction $u'\otimes u$ has $e^{\min}=0$.

## Evidence

`attacks/round28-amax/03-target-relative.md` Lemma 4.2.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Correct. Lemma 4.2 proves every clause: $\rho$ is injective by rank count, $\rho(L_S(V))\subseteq L_S(\rho(V))$, Nakayama both sides; slice is $F=\{x_n=0\}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
