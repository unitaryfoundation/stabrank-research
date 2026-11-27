---
id: S39261
aliases: [S39261]
kind: conjecture
title: Conj UTG - uniform capped tower growth - chi(W_m (x) Psi) >= min((1+delta) chi(Psi), m^(2+eps)) for every base Psi with chi(Psi) < m^(2+eps)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38190, S39260, S39262, S39263, S39264, S39265, S39266, S39268, S39064, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-tower, uniformity, conjecture, open]
lean:
statement_sha: aa295a40673267df
---

## Statement

There are $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$, every finite qubit set $R$ and every $\Psi\ne0$ on $R$ with $\chi(\Psi)<m^{2+\epsilon}$,
$$\chi(W_m\otimes\Psi)\ \ge\ \min\big\{(1+\delta)\,\chi(\Psi),\ m^{2+\epsilon}\big\}.$$

## Description

TG$'$ ([[S38190]]) with the tower base $W_m^{\otimes j}$ replaced by an arbitrary base. Known parts:
- It holds for $\chi(\Psi)\le m^{4/3}2^{-C\sqrt{\log m}}$ ([[S39260]]).
- At single-block bases $W_M$ it holds for $\lceil M/2\rceil\le m^{2-o(1)}$ ([[S39265]]), and for all $M$ under [[S0338]] or $\lambda(3)>\frac12$ ([[S39266]]).
- Equivalent subspace form: $\mathcal S(W_m\otimes Q)\ge\min\{(1+\delta)\mathcal S(Q),m^{2+\epsilon}\}$ ([[S39262]]).

Consequences: UTG $\Rightarrow$ TG$'$ ([[S39263]]). UTG restricted to $T$-powers gives $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$ directly ([[S39264]]). So UTG is goal strength, with towers as a dispensable intermediate.

Restatement checks.
1. Not TG$'$ in disguise. It is strictly broader: it includes $T$-bases, generic bases and $W_M$. Its $T$-base part alone gives [[S0023]].
2. Not implied by S0023 or TG$'$. Neither constrains $\chi(W_m\otimes\Psi)$ for non-tower $\Psi$.
3. Not too strong. The consequence for $T$ is exactly $N^{2+\epsilon}$. The uncapped version (S38190 check (5)) would give $\chi(T^{\otimes4(m_0-1)i})\ge(1+\delta)^i$, which is exponential.
4. Consistent with everything known. The block is always $W_m$ with $m\ge m_0$, so $\chi(T^{\otimes2})=\chi(T)$ and $\chi(T^{\otimes6})=\chi(T^{\otimes5})$ do not apply. Known small exact ranks lie below the window.
5. The transfer barrier [[S39064]] varies the block, not the base, so it does not refute UTG. It does exclude proofs that use only the block's scalars.
6. A refutation needs $\chi(\Psi)$ to within $1+\delta$ in the window:
   - certified refutations at $T$-powers would refute S0023;
   - at $W_3$-towers they are $W_3$-tower stalls;
   - at $W_M$ they refute S0338;
   - otherwise they are linear absorptions (S39262).
   None is known (line 18 §1.6).

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.1, §2.

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
