---
id: S39603
aliases: [S39603]
kind: theorem
title: reduction - FSW (S39600) and the Q-weighted stall compression CMP^Q_stall (S39602) imply TG-prime (S38190), hence the goal S0023 through S38191, with no AND or QUP hypothesis
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S4483, S39400, S39401, S39601]
assumes: [S39600, S39602]
concludes: [S38190]
related: [S38191, S39408, S39406, S39404, S38721, S38018]
proofs: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
referees: [attacks/round60-skeleton-uncertainty/11-referee-06-cards.md]
superseded_by:
tags: [reduction, W-tower, stall, full-support, round60]
lean:
statement_sha: dade6629d5b1491b
---

## Statement

If [[S39600]] holds with some $\epsilon'>0$ and [[S39602]] holds with constants $\delta,\epsilon_1$, then for every $\epsilon\in(0,\epsilon_1]$ with $\epsilon<\epsilon'$ there is $m_0'$ such that the inequality of [[S38190]] holds with constants $(\delta,\epsilon,m_0')$. In particular S38190 holds, and with it [[S0023]] (through [[S38191]]).

## Description

Proof.
1. Fix $\epsilon$ and take $\zeta,m_0$ from S39602. Choose $m_0'\ge m_0$ such that, for $m\ge m_0'$, $\mathrm{fs}(W_m)\ge m^{2+\epsilon'}$ and $\frac12m^{2+\epsilon'-\zeta(m)}\ge m^{2+\epsilon}$.
2. If $(m,j)$ with $m\ge m_0'$ and $j$ in range violates S38190, it is a stall step. Let $T$ be the optimal decomposition given by S39602, so $|T|=\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$.
3. Upper bound. In affine coordinates of $D=O^{j+1}$, each $t|_D$ is a stabilizer function on $D$ whose support $A_t\cap D$ has codimension $c_t$ (phases restrict to phases, [[S39401]]). Then [[S4483]], applied on $D$, gives $\mathrm{ph}_D(W_m^{\otimes(j+1)}|_D)\le\sum_tQ(c_t)\le m^{\zeta(m)}|T|$.
4. Lower bound. By [[S39601]](b), $\mathrm{ph}_D(W_m^{\otimes(j+1)}|_D)\ge\frac12\mathrm{fs}(W_m)\ge\frac12m^{2+\epsilon'}$.
5. Hence $|T|\ge\frac12m^{2+\epsilon'-\zeta(m)}\ge m^{2+\epsilon}$, a contradiction. So there are no stall steps for $m\ge m_0'$.

Remarks.
- Compared with [[S39408]] (QUP ∧ CMP$_{\rm stall}$ ⇒ TG$'$): no deficit threshold, no point reduction, and no exponent condition $\gamma<\frac1{2a}$. The uncertainty input is the single-block bound FSW, which QUP implies ([[S39601]](d)) and which a polynomial gain of $W_m$ over a point also implies ([[S39601]](e)).
- The cap S38253(ii) concerns S2303-type uncertainty with exponent $\frac12$ and does not apply to FSW proved by a gain.
- Absolute variant (same proof, not carded): FSW ∧ [every decomposition $T$ of $W_m^{\otimes J(m)}$ with $|T|<m^{2+\epsilon}$ has $\sum_tQ(c_t)\le m^{\zeta}|T|$ on $O^{J(m)}$, $J(m)\le m^\eta$, $\eta<\epsilon/2$] ⇒ S0023 via [[S38018]].
- Restatement: CMP$^Q_{\rm stall}$ is vacuous under TG$'$, as every stall form is ([[S38721]]). The reduction shows the stall form is TG$'$ modulo FSW rather than modulo AND.

## Evidence

`attacks/round60-skeleton-uncertainty/06-referee-01.md` §2.2.

## History

- 2026-11-23 created in round 60 by referee 06 (of line 01).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/11-referee-06-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
