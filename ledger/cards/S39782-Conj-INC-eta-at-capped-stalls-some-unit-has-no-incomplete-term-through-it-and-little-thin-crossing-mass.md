---
id: S39782
aliases: [S39782]
kind: conjecture
title: Conj INC_eta - at every capped W-tower stall step some optimal decomposition has a block and a unit u through which no incomplete term passes and which at most (1 - 2 eta) m thin terms cross; the smallest statement excluding the S39720 obstruction, TG-prime modulo E-AND
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850, S39720]
assumes: []
concludes: []
related: [S39780, S39783, S39784, S39660, S39407, S39524, S38251, S38721, S38190]
proofs: []
referees: []
superseded_by:
tags: [W-tower, stall, incomplete-terms, slice, conjecture, round60]
lean:
statement_sha: c6a02abc31a0ddb6
---

## Statement

There are $\eta\in(0,\frac14]$, $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that the following holds for all integers $m\ge m_0$ and $1\le j\le3\log_2m/\log_2(1+\delta)$ with $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$. Some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$, some block $C_b$ and some $u\in C_b$ satisfy, after the parity projection $\frac12(I-Z^{\otimes m}_{C_b})$ of S38850(a) and in the notation of [[S39720]] with $C=C_b$:
(i) every $t\in T$ with $e_u\in P_t$ has $|\{i\in C_b:e_i\in P_t\}|\ge(1-\eta)m$;
(ii) at most $(1-2\eta)m$ terms $t\in T$ have $e_u\notin P_t$, $P_t\cap\Gamma_u\ne\emptyset$ and $\hat c_{t,u}>\eta m$.

## Description

[[S39720]] and its cut form [[S39780]] transfer AND to a tower step with no twist hypothesis. They are blocked at a unit $u$ only by two things:
- *through-terms*: incomplete terms whose block marginal contains $e_u$;
- *crossing mass*: linearly many thin terms crossing $\Gamma_u$ away from $e_u$.

INC$_\eta$ asks that, at a stall, one unit of one block is free of both. It is the smallest statement of this kind: one decomposition, one block, one unit.

Restatement checks.
1. **TG$'$ modulo E-AND.** TG$'$ implies INC$_\eta$ vacuously: there are no steps of the displayed kind for large $m$. INC$_\eta$ ∧ [[S39784]] with $A>2+\epsilon$ implies TG$'$ ([[S39783]]). Under S39784 the negation of (i)∨(ii) holds at every unit of every block of every decomposition below $(1+\delta)m^{2+\epsilon}$ (S39780). So INC$_\eta$ holds exactly when there are no capped stalls. This is the same type as S39407, S39524 and S39660, and of the S38721 pattern.
2. Not implied by refereed stall facts. S38251(e) allows up to $17\Delta/\eta$ incomplete terms, with $\Delta<\delta\chi$. Nothing places them away from a unit.
3. Never witnessed by pair or product decompositions: every unit lies in a pair factor ($n_t=2$). $j=0$ is excluded, consistent with $\chi(W_m)=\lceil m/2\rceil$.
4. Not a witness/collapse form ([[S38721]]): there is no admissible map. It is a property of one block's marginals, base-uniform in form; twists are free.
5. Without S39784 it certifies nothing beyond what $E_\infty$ gives. With $E_\infty(d)=\Theta(d^2/\log d)$ it yields only $m^{2-o(1)}$.

## Evidence

`attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md`, §2.2 (referee 12).

## History

- 2026-11-23 created in round 60 by referee 12 (second check of the wave-1 referee cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
