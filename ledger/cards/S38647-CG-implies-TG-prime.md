---
id: S38647
aliases: [S38647]
kind: theorem
title: Conj CG (cap growth, weight-local relaxed rank) implies TG-prime with the same constants, hence the goal S0023 through S38191
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38646]
concludes: [S38190]
related: [S38191, S0023, S38502]
proofs: [attacks/round59-bk-star/02-entangled-regime.md]
referees: [attacks/round59-bk-star/08-referee-02.md]
superseded_by:
tags: [reduction, W-tower, relaxed-rank]
lean:
statement_sha: 6cac2189525711cb
---

## Statement

If Conjecture S38646 holds with constants $\delta,\epsilon,m_0,r_0$, then TG$'$ (S38190) holds with $\delta,\epsilon$ and $\max(m_0,r_0)$: for all $m\ge\max(m_0,r_0)$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. Put $\Psi=W_m^{\otimes j}$ and let $C$ be the last block. An optimal decomposition $T$ of $W_m^{\otimes(j+1)}=W_m\otimes\Psi$ has $\Theta=W_m\otimes\Psi$ in its span, which satisfies the identities of S38646 at every weight, so $\chi(W_m^{\otimes(j+1)})\ge\rho_{r_0}(m;\Psi)$, and S38646 gives the bound. (For $m\ge r_0$, $\rho_{r_0}\le\rho_m=\chi$; the constant $\max(m_0,r_0)$ is only for definiteness, since $\rho_r$ is defined for all $r$ and the inequality $\chi\ge\rho_{r_0}$ holds for every $m$.) Then [[S38191]] (refereed in round 57) gives [[S0023]].

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §2.

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
