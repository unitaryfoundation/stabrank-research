---
id: S0665
aliases: [S0665]
kind: theorem
title: for every L there are integral t with stabilizer rank 4L+2 and exchange-minimal depth 2L+2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0381, S0421, S0663]
assumes: []
concludes: []
related: [S0156, S0157, S0382, S0384, S0664, S0585]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md]
superseded_by:
tags: [exchange-depth, counterexample, round29]
statement_sha: 62e30f765860a3c5
---

## Statement

For every $L\ge0$ there are $n$ and $t\in\mathbb Z[i]^{2^n}$ with $\chi(t)=4L+2$ and $e^{\min}(t)=2L+2$. Hence there are no constants $C$, $\theta<1$ with $e^{\min}(t)\le C\chi(t)^\theta$ for all integral $t$, nor $C$ with $e^{\min}(t)\le C(1+\log_2\chi(t))$.

## Description

Apply [[S0381]] (refereed: every span $V$ and $t_0\in L_V$ give a $t$ with $V$ its unique rank-attaining span and $e^{\min}(t)=e^{\min}(V,t_0)$) to a two-strand chain and $t_0=t_L$ ([[S0663]], $L\ge1$); for $L=0$ apply it to a span of dimension $2$ with $a_{\max}=2$ ([[S0421]]). This refutes the universal exchange laws S0156 and S0157. The targets are generic perturbations, not $0/1$ vectors; the $0/1$ version $A_{01}$ ([[S0585]]) and every target-specific statement about $\mathbf 1_{\Lambda_k}$ are untouched.

## Evidence

- `attacks/round29-depth/03-catch-up.md` Corollary 3.4 (2).

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build): S0421 added to uses for $L=0$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
