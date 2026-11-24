---
id: S39662
aliases: [S39662]
kind: theorem
title: under AND_A every decomposition of W_m (x) Psi below (1+delta) m^(2+eps) has mean single-block price above m^a; hence uncapped SBP_a (S39444) with AND_A gives TG (S38019), and S39444 fails at every cap-crossing stall
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850, S39443]
assumes: [S39660, S39404]
concludes: [S38019]
related: [S39446, S39660, S39661, S38190, S38191]
proofs: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [W-tower, stall, full-support, price, AND, scope, round60]
lean:
statement_sha: 5724ee41920cbbbf
---

## Statement

Assume S39445 holds with exponent $A$ and constants $c_0,N_0$. Let $a\ge0$, $\delta>0$ and $\epsilon\in(0,1]$ satisfy $A>2+a+\epsilon$. Then there is $m_1$ such that:
(a) for every $m\ge m_1$, every $\Psi\ne0$ on $R$, and every set $T$ of stabilizer states on $C\cup R$ ($|C|=m$) with $C$-marginals in $O$, $W_m\otimes\Psi\in\mathrm{span}\,T$ and $|T|<(1+\delta)m^{2+\epsilon}$: $\frac1{|T|}\sum_{t\in T}\sigma_t>m^a$, with $\sigma_t$ as in S39443. In particular, for every decomposition of $W_m^{\otimes(j+1)}$ of that size, the mean price exceeds $m^a$ on *every* block after the parity projection of that block;
(b) if moreover S39444 holds with constants $(a,\delta,\epsilon,m_0)$, then S38019 (TG) holds with $(\delta,\epsilon,\max(m_0,m_1))$;
(c) for $m\ge\max(m_0,m_1)$, at every step with $\chi(W_m^{\otimes j})<m^{2+\epsilon}\le\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$ (a *cap-crossing stall*, allowed by S38190), the conclusion of S39444 fails for every optimal decomposition and every block.

## Description

Proof.
- (a) S39443 gives $\sum_t\sigma_t\ge\frac12Q(m-2)\ge\frac{c_0}2(m-2)^A$ for $m-2\ge N_0$. Dividing by $|T|<(1+\delta)m^{2+\epsilon}$ gives more than $m^a$ once $m\ge m_1$, because $A-2-\epsilon>a$. For the tower, apply this to each block with $\Psi=W_m^{\otimes j}$ on the others. Parity projection does not increase $|T|$, and dropping zero vectors only raises the mean.
- (b) Take a step with $\chi(W_m^{\otimes j})<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$, which is S39444's hypothesis. An optimal $T$ has $|T|<(1+\delta)m^{2+\epsilon}$, so by (a) no block has mean price $\le m^a$, contradicting S39444. Hence $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)\chi(W_m^{\otimes j})$ whenever $\chi(W_m^{\otimes j})<m^{2+\epsilon}$, which is TG.
- (c) There $|T|=\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})<(1+\delta)m^{2+\epsilon}$, and (a) applies.

Meaning.
- S39444 has no cap in its stall hypothesis, so it is a TG-strength target. Its restatement check "TG$'$ implies it vacuously" is false. In any world where S39445 holds and TG fails, S39444 is false for every choice of constants that S39446 can use. The TG$'$-strength form is S39660, with reduction S39661.
- Part (a) is the contrapositive reading of S39443. Under AND, any hypothetical decomposition below the cap, optimal or not, has expensive block marginals on every block. A proof of S39660 must therefore exclude stall steps outright; it cannot exhibit cheap ones.

## Evidence

`attacks/round60-skeleton-uncertainty/08-referee-02.md`, §1 (S39444 and S39446 verdicts); proof above.

## History

- 2026-11-23 created in round 60 by referee 08 of line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).
