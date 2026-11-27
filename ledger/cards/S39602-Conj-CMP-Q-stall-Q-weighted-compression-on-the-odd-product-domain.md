---
id: S39602
aliases: [S39602]
kind: conjecture
title: Conj CMP^Q_stall - at every W-tower stall step some optimal decomposition has Q-weighted effective count on the odd product domain O^(j+1) at most m^o(1) times its size
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39400]
assumes: []
concludes: []
related: [S39407, S39600, S39601, S39603, S4483, S38190, S38721, S38251, S39220, S39222, S38253, S39403, S39264]
proofs: []
referees: []
superseded_by:
tags: [W-tower, stall, compression, full-support, open, round60]
lean:
statement_sha: bd9dfb279b903905
---

## Statement

Let $Q(c)=\mathrm{fs}(|0^c\rangle)$ and $O^{k}\subseteq\mathbb F_2^{mk}$ the product of the odd-weight cosets of $k$ blocks of $m$ qubits. There are $\delta\in(0,1]$ and $\epsilon_1\in(0,1]$ such that for every $\epsilon\in(0,\epsilon_1]$ there are a function $\zeta:\mathbb N\to[0,\infty)$ with $\zeta(m)\to0$ and $m_0$ with the following property. Whenever $m\ge m_0$, $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ and $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$, some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ into stabilizer states, with $A_t$ the (affine) support of $t$, satisfies
$$\sum_{t\in T,\ A_t\cap O^{j+1}\ne\emptyset}Q\big(\dim O^{j+1}-\dim(A_t\cap O^{j+1})\big)\ \le\ m^{\zeta(m)}\,|T|.$$

## Description

The stall compression of [[S39407]], with two changes:
- the domain is fixed to $D=O^{j+1}$ (no deficit threshold);
- each term is priced by $Q(\mathrm{codim})$, the cost of [[S4483]], instead of $2^{\mathrm{codim}}$.

With FSW ([[S39600]]) it gives TG$'$ without QUP ([[S39603]]); with QUP it also does, since QUP implies FSW ([[S39601]]).

What it asks. On average over terms, $Q(c_t)\le m^{o(1)}$. If $Q(c)=c^{B+o(1)}$, that means total codimension $m^{o(1)}$ in $O^{j+1}$, counting missing units in each block and cross-block support correlation. Polylogarithmic codimension is allowed, against the $o(\log m)$ that S39407 needs at $D=O^{j+1}$. It is a Kraft-type average: about $m^{\zeta}|T|/Q(c)$ terms of codimension $c$ are tolerated. Known at a stall: fewer than $\delta m$ missing units per block on average (service count, `01-formulation.md` §1.11). The twisted family $t_\pi$ of S38253(i) costs $Q(m)$ per term and is what it excludes.

Restatement check.
- TG$'$ ([[S38190]]) at $(\delta,\epsilon_1)$ implies it vacuously (no stall steps). FSW ∧ CMP$^Q_{\rm stall}$ implies TG$'$. So it is TG$'$ modulo FSW, as every stall-form statement is TG$'$ modulo its partner ([[S38721]]); the partner FSW is weaker than QUP.
- Neither implies [[S39407]] nor follows from it (different domain and price).
- Calibration: $(m,1)$ is never a stall step for large $m$ (S38721(iv)), so height 2 is vacuous. At heights $\ge3$ product decompositions exceed the cap.
- Not base-uniform: on $W_m\otimes T^{\otimes n}$ the same pricing gives only $\chi\ge m^{-\zeta}\mathrm{fs}(W_m)/2$, with no growth in $n$, so [[S39264]] does not apply.
- Not a profile relation (S38471).

## Evidence

`attacks/round60-skeleton-uncertainty/06-referee-01.md` §2.2, §2.3.

## History

- 2026-11-23 created in round 60 by referee 06 (of line 01).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
