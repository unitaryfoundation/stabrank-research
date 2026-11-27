---
id: S39660
aliases: [S39660]
kind: conjecture
title: Conj SBP_a^cap - at every W-tower stall step below the cap (chi of the next height below min((1+delta) chi, m^(2+eps))) some optimal decomposition has, on some block, mean single-block price (sigma of S39443) at most m^a; corrects S39444
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850, S39443]
assumes: []
concludes: []
related: [S39444, S39445, S39661, S39662, S38190, S38019, S38721, S39407, S39524, S39447]
proofs: []
referees: []
superseded_by:
tags: [W-tower, stall, full-support, price, conjecture, round60]
lean:
statement_sha: b023cccce8a035ee
---

## Statement

There are $a\ge0$, $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $1\le j\le3\log_2m/\log_2(1+\delta)$ with
$$\chi\big(W_m^{\otimes(j+1)}\big)<\min\Big\{(1+\delta)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\},$$
some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ and some block $C_b$ satisfy, after the parity projection $\frac12(I-Z^{\otimes m}_{C_b})$ of S38850(a),
$$\frac1{|T|}\sum_{t\in T}\sigma_{t,b}\ \le\ m^a,$$
where $\sigma_{t,b}$ is the price $\sigma_t$ of S39443 with $C=C_b$ and $\Psi=W_m^{\otimes j}$ on the other blocks.

## Description

S39444 with the cap added to the stall hypothesis. The steps are exactly the stall steps of S38721 and of line 01's CMP$_{\rm stall}$ (S39407). By S38850(b) the hypothesis implies $\chi(W_m^{\otimes j})<m^{2+\epsilon}$.

Why the correction. S39444 has no cap, so it also covers *cap-crossing stalls*: steps with $\chi(W_m^{\otimes j})<m^{2+\epsilon}\le\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$. TG$'$ allows these. Under AND$_A$ (S39445, $A>2+a+\epsilon$) S39443 refutes the conclusion of S39444 at every cap-crossing stall with $m$ large, and S39444 ∧ S39445 gives TG (S38019) (S39662). So S39444 is TG-strength. S39660 is the TG$'$-strength target that the reduction actually uses (S39661).

Restatement checks.
1. TG$'$ (S38190) with constants $(\delta,\epsilon_1)$ implies S39660 vacuously at every $\epsilon\le\epsilon_1$, since a step of the displayed kind contradicts TG$'$. S39660 alone does not imply TG$'$: if $Q(N)=N^{2+o(1)}$, S39443 certifies only $m^{2-a+o(1)}$.
2. With S39445 at $A>2+a+\epsilon$ it implies TG$'$ (S39661). Hence, under S39445, S39660 is equivalent to TG$'$: it is "TG$'$ modulo AND", the same type as S39407 (CMP$_{\rm stall}$) and S39524 (SC), as every stall-form target must be (S38721). It is not a restatement while S39445 is open.
3. Not a witness or collapse form (S38721), and not a scalar law (S39063, S39064). $\sigma_{t,b}$ depends only on the block marginal $P_t$ of each term, so twists and entanglement are free.
4. Calibrations as in S39444. Complete terms, $Z$-twisted terms, the $GL_m$ family $t_\pi$ (S38253(i)) and $f_4$ (S39061) have $\sigma=1$. Pair and product decompositions are not stall steps. Nothing known refutes it.
5. Not derivable from the refereed stall facts (S39447, barrier reading SKETCH). In the exponential-$Q$ regime it asks that on one block every term of an optimal decomposition have block codimension $O(\log m)$ and that no spread term (S39447(d)) occur. In the polynomial regime $Q(N)=\Theta(N^A)$ it asks for a bound $m^{a}$ on the $Q$-moment of block codimension, against the first moment $<\delta m$ of S38251(a).

## Evidence

`attacks/round60-skeleton-uncertainty/08-referee-02.md`, §1 (S39444 verdict) and §2. Original form: `attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 5.

## History

- 2026-11-23 created in round 60 by referee 08 of line 02, correcting S39444 (cap missing from the stall hypothesis).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
