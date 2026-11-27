---
id: S38252
aliases: [S38252]
kind: theorem
title: gain law in the Schmidt rank across the new cut - |T| - chi(Psi) >= (1/7) sum_t 2^(-r_t) - 3|T|/(7(m-1)) for every decomposition of W_m (x) Psi; product decompositions grow by 7/6 for every Psi, uncapped
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38250, S38251]
assumes: []
concludes: []
related: [S38190, S38019, S37700, S38016, S38255]
proofs: [attacks/round58-tower-growth/01-near-full-rigidity.md]
referees: [attacks/round58-tower-growth/05-referee-01.md]
superseded_by:
tags: [W-state, product, tower, increment-law, entanglement, dimension-free]
lean:
statement_sha: 3ea038e785e359eb
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $m\ge3$, and $T$ any finite set of stabilizer states on $C\cup R$ ($|C|=m$) whose span contains $W_m\otimes\Psi$ with $W_m\otimes\Psi=\sum_{t\in T}c_tt$. For $t\in T$ let $2^{r_t}$ be the Schmidt rank of $t$ across the cut $C|R$. Then
$$|T|-\chi(\Psi)\ \ge\ \frac17\sum_{t\in T}2^{-r_t}\ -\ \frac{3\,|T|}{7(m-1)}.$$
In particular, if every $t\in T$ is a product across $C|R$, then $|T|\ge\frac{7(m-1)}{6m-3}\,\chi(\Psi)$.

## Description

Proof: average S38250 over the distribution "probability $\frac37$: $\langle e_i|$ with $i$ uniform; probability $\frac47$: $F_{i,x,I,\alpha}$ with $x=e_i+e_j+e_k$, $(i,j,k)$ uniform distinct, $\alpha$ uniform". Term $t$ is killed with probability at least $\frac37(1-\nu_t)+\frac17\frac{(n_t-2)_+\kappa_t}{m(m-1)(m-2)}$ ($\nu_t=n_t/m$, notation of S38251); with $\kappa_t\ge n_t^22^{-r_t}-n_t$ this is $\ge\frac37(1-\nu_t)+\frac172^{-r_t}\nu_t^3-\frac{3}{7(m-1)}$, minimized at $\nu_t=1$. Sum: $\Delta\ge\sum_t\Pr[t\text{ killed}]$.

Meaning. TG holds uniformly in $\Psi$, at every size and with no cap, for decompositions of bounded entanglement across the new cut: $\chi_{\le2^r}(W_m\otimes\Psi)\ge\chi(\Psi)/(1-\frac{2^{-r}}7+\frac{3}{7(m-1)})$. Since a uniform-in-$\Psi$ TG for all decompositions would give $\chi(T^{\otimes N})\ge2^{\Omega(N)}$ (S38190 restatement check (5)), the whole difficulty of uniform growth lies in terms entangled with the new block. At a small gain ($\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$) every optimal decomposition has mean $2^{-r_t}$ below $7\delta+\frac{3}{m-1}$. Complements the brief's product-case remark (full-support product terms need $K\gtrsim m^2/\log m$, stronger below $m^2$, vacuous above). Novelty checked only against round-57 cards S38016-S38019, S37700.

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §1.3 (Theorem S).

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
