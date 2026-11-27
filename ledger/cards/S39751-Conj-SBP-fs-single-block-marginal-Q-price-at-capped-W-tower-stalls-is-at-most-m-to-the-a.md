---
id: S39751
aliases: [S39751]
kind: conjecture
title: Conj SBP^fs_a - at every capped W-tower stall step some optimal decomposition has, on some block, mean Q-price of the block marginals at most m^a (S39660 without the survival discount)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850]
assumes: []
concludes: []
related: [S39660, S39661, S39602, S39603, S39750, S39752, S39753, S39600, S38190, S38721, S39447, S39443]
proofs: []
referees: []
superseded_by:
tags: [W-tower, stall, full-support, price, conjecture, round60]
lean:
statement_sha: 45723e54e409cdea
---

## Statement

Let $Q(c)=\mathrm{fs}(|0^c\rangle)$ and $O\subseteq\mathbb F_2^m$ the odd-weight coset. There are $a\ge0$, $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $1\le j\le3\log_2m/\log_2(1+\delta)$ with
$$\chi\big(W_m^{\otimes(j+1)}\big)<\min\Big\{(1+\delta)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\},$$
some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ and some block $C_b$ satisfy, after the parity projection $\frac12(I-Z^{\otimes m}_{C_b})$ of S38850(a),
$$\frac1{|T|}\sum_{t\in T}Q(c_{t,b})\ \le\ m^a,$$
where $c_{t,b}$ is the codimension in $O$ of the projection of $\mathrm{supp}\,t$ to the block $C_b$.

## Description

The compression partner of FSW ([[S39600]]). It is [[S39660]] with the survival-weighted price $\sigma_{t,b}$ replaced by the full marginal price $Q(c_{t,b})$; the steps are the capped stall steps of S38721, S39407, S39602, S39660.

Reduction: with FSW at $\epsilon'>a$ it gives TG$'$ ([[S39752]]), through the marginal pricing lemma [[S39750]].

Position among the stall compressions (from [[S39753]](a), termwise inequalities; implications between open cards, not carded as reductions):
- [[S39602]] implies S39751 at every $a>0$ (for optimal $T$ the block codimension is at most the codimension in $O^{j+1}$).
- S39751 at $a$ implies S39660 at $a$ ($\sigma_{t,b}\le Q(c_{t,b})$).
- S39660 at $a$ implies S39751 at every $a'>a+1$ ($Q(c_{t,b})\le2m\,\sigma_{t,b}$).

Restatement check.
1. TG$'$ ([[S38190]]) at $(\delta,\epsilon)$ implies it vacuously, also at every smaller $\epsilon$. With FSW$_{\epsilon'}$, $\epsilon'>a$, it implies TG$'$. So under FSW it is equivalent to TG$'$: "TG$'$ modulo FSW", the S38721 pattern. Not a restatement while FSW is open.
2. At a stall where it holds, S39750 gives $\mathrm{fs}(W_m)\le4m^{2+\epsilon+a}$: it can hold non-vacuously only where FSW fails at exponent above $a+\epsilon$.
3. Not a witness or collapse form, not a scalar law (S39063, S39064): $Q(c_{t,b})$ is a per-term support datum. Twists, entanglement and the other blocks are free.
4. Calibrations as for S39660: complete terms, $Z$-twisted terms, the $t_\pi$ family of S38253(i) and $f_4$ have price $1$; pair and product decompositions are not stall steps. Spread terms such as S39447(d) cost $Q(m-2)$ each here (no survival discount).
5. Not reachable from the refereed stall facts, by the barrier reading of S39447 (first moments of missing units only; SKETCH there).

## Evidence

`attacks/round60-skeleton-uncertainty/11-referee-06-cards.md` §2.1, §2.4.

## History

- 2026-11-23 created in round 60 by referee 11 (of referee 06's cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
