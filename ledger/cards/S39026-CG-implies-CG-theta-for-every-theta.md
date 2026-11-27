---
id: S39026
aliases: [S39026]
kind: theorem
title: CG implies CG-theta - fixed-cutoff relaxed growth S38646 implies the polynomial-cutoff form S39024 for every theta in (0,1)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38646]
concludes: [S39024]
related: [S39025, S38647, S38850]
proofs: [attacks/round59-bk-star/11-weight-five.md]
referees: [attacks/round59-bk-star/14-referee-11.md]
superseded_by:
tags: [W-tower, reduction, relaxed-rank, weight]
lean:
statement_sha: 35cae65019e7a397
---

## Statement

If Conjecture S38646 holds with constants $(\delta,\epsilon,m_0,r_0)$, then for every $\theta\in(0,1)$ Conjecture S39024 holds with constants $(\theta,\delta,\epsilon,\max\{m_0,\lceil r_0^{1/\theta}\rceil\})$.

## Description

Proof: $\rho_r(m;\Psi)$ is nondecreasing in $r$ (more constraints), and $\lceil m^\theta\rceil\ge r_0$ once $m\ge r_0^{1/\theta}$. Together with S39025 and S38647 this places S39024 in the chain CG $\Rightarrow$ CG$_\theta\Rightarrow$ TG$'$; by referee 08 of round 59 (R1, $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$) capped growth under $W_{\lceil m^\theta\rceil}$ also implies S39024, so capped TG$_3\Rightarrow$ S39024. No converse of any arrow is known.

## Evidence

`attacks/round59-bk-star/11-weight-five.md` §2 (Reduction, (i), (iii)).

## History

- 2026-11-23 created in round 59 by line 11.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/14-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
