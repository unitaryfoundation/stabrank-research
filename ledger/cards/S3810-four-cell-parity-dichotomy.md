---
id: S3810
aliases: [S3810]
kind: proposition
title: 4-cell parity dichotomy under top-pair collapse across a gap of at least 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2120, S2500, S2501]
assumes: []
concludes: []
related: [S2504, S2404, S2683]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round37-referee/referee-R19.md]
superseded_by:
tags: [four-way-cell, parity-cascade, pair-collapse, round35]
lean:
statement_sha: 9b71190bc469ac5e
---

## Statement

Let $t=\sum_{l=1}^Mc_ls_l\in R^{2^n}$ and let $T=\{i,j,k,m\}\in\mathcal T$ be a realised 4-cell with $e_i\ge e_j\ge e_k\ge e_m$ and $e_i\ge1$. Then either $e_i=e_j=e_k=e_m$, or $e_i=e_j>e_k\ge e_m$. In the second case, if $e_i\ge\max(e_k,0)+3$, then $\tau_i/\tau_j\equiv\zeta_{ij}\in\mu_4$ is constant on $\Omega_T$, and with $\tilde e_{ij}:=-v_\varpi(c_i\zeta_{ij}+c_j)$: whenever $\max(\tilde e_{ij},e_k)\ge1$, either $\tilde e_{ij}=e_k>e_m$ or $e_k=e_m>\tilde e_{ij}$.

## Description

Clause 1 of the refuted [[S2504]], true as sealed. Clause 2 of the root (the general layer cascade) is false and gets no successor: with five pieces of depths $7,7,4,4,1$, all $s_l=\mathbf 1$ on $\mathbb F_2$, $c=(\varpi^{-7},-\varpi^{-7}+\varpi^{-1},\varpi^{-4},-\varpi^{-4},-\varpi^{-1})$, $t=0$, the last layer has odd size $1$ because a residual of an earlier layer ties with it. Repairing it requires residuals below every later layer, which makes the clause a tautology, and no card uses it.

Proof. $|T_{\max}|\in\{2,4\}$ by [[S2500]]. If it is $2$ and $e_i\ge\max(e_k,0)+3$, multiply the cell equation by $\varpi^{e_i}$ and reduce mod $\varpi^3R$: $u_i\tau_i+u_j\tau_j\equiv0$ on $\Omega_T$ with units $u_i,u_j$, and $\mu_4$ injects into $R/\varpi^3R$, so the ratio is constant. Then [[S2501]](2) on the three effective terms $\{p_{ij},k,m\}$ gives an even number of top terms, hence exactly two, among depths $\tilde e_{ij},e_k,e_m$ with $e_k\ge e_m$.

The proof does not use [[S2502]], so this card is untouched by its refutation.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Section 2.3, Proposition 2.4(1) and proof.
- Counterexample to the root's clause 2: `attacks/round35-repair/referee-R04.md`, S2504.

## History

- 2026-10-30 created in round 35 by agent W2-B as the successor of S2504, clause 1.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R19.md`): Correct. S2500 gives $|T_{\max}|\in\{2,4\}$; reduction mod $\varpi^3$ gives constancy; S2501(2) on three terms gives exactly two tops, and $e_k\ge e_m$ rules out the third pairing. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
