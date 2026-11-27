---
id: S38336
aliases: [S38336]
kind: theorem
title: Conj BK implies TG-prime (and hence the goal S0023 through S38191)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: [S38335]
concludes: [S38190]
related: [S38332, S38191, S0023]
proofs: [attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md]
referees: [attacks/round58-tower-growth/08-referee-03.md]
superseded_by:
tags: [reduction, W-tower, kill]
lean:
statement_sha: 4531ffdf3f89257d
---

## Statement

If Conjecture S38335 holds with constants $\delta',\epsilon,m_0$, then TG$'$ (S38190) holds with $\delta=\frac{\delta'}{1-\delta'}$ and the same $\epsilon,m_0$: for $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. If $\chi(W_m^{\otimes(j+1)})\ge m^{2+\epsilon}$ there is nothing to prove. Otherwise take $T$, $C$, $\sigma$ from S38335. Apply $\langle\sigma|_C\otimes I$ to $\sum_{t\in T}c_tt=W_m^{\otimes(j+1)}$: the left side becomes $\langle\sigma|W_m\rangle W_m^{\otimes j}$ (on the other $j$ blocks), nonzero, and each surviving $\langle\sigma|_Ct$ is a stabilizer state, at most $(1-\delta')|T|$ of them. So $\chi(W_m^{\otimes j})\le(1-\delta')\chi(W_m^{\otimes(j+1)})$, i.e. $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)\chi(W_m^{\otimes j})$. TG$'$ implies [[S0023]] by S38191 (round 57, refereed in `attacks/round57-layer-three/16-referee-11.md`).

## Evidence

`attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md` §2 (Reduction).

## History

- 2026-11-23 created in round 58 by line 03.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/08-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
