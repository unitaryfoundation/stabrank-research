---
id: S35345
aliases: [S35345]
kind: proposition
title: the layer ladder - S_k(K) <= S_(k+1)(K), S_k(K1 K2) >= S_j(K1) S_(k-j)(K2), binom(n,k) <= S_k(chi(D^n_k)), 1 = beta_1 <= beta_2 <= ... with beta_k <= k
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S35340, S35342, S33171]
assumes: []
concludes: []
related: [S34130, S34740, S35341]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, support-rank, ladder]
lean:
statement_sha: 92524b866497d8b1
---

## Statement

With the functions of [[S35340]], for all $k\ge1$, $0\le j\le k$, $K,K_1,K_2\ge1$ and $n\ge k$ (with $S_0\equiv1$):
(1) $S_k(K)\le S_{k+1}(K)$ and $T_k(K)\le T_{k+1}(K)$;
(2) $S_k(K_1K_2)\ge S_j(K_1)\,S_{k-j}(K_2)$;
(3) $\binom nk\le S_k(\chi(D^n_k))$, so $S_k(K)\le CK^\beta$ for all $K$ implies $\chi(D^n_k)\ge(\binom nk/C)^{1/\beta}$;
(4) $1=\beta_1\le\beta_2\le\beta_3\le\cdots$ and $\beta_k\le k$ for every $k$.

## Description

(1) tensor with $|1\rangle$; (2) tensor products on disjoint qubits ($\chi$ is submultiplicative, weights add); (3) $\delta_{n,k}$ is supported on $\Lambda_k$ with $\binom nk$ points; (4) from (1), $S_1(K)=2K$ ([[S35346]]) and [[S35342]]. Products never raise an exponent: they certify only $\beta_k\ge\max(\beta_j,\beta_{k-j})$, which (1) already gives; they serve as test vectors, e.g. $W_a\otimes W_b\otimes W_c$ (support $abc$, rank $\le\lceil\frac a2\rceil\lceil\frac b2\rceil\lceil\frac c2\rceil$), so PG$_3$ below $\frac32$ needs $\chi(W_m^{\otimes3})\ge cm^{2+\epsilon}$. A construction $\chi(D^n_k)\le Cn^a$ gives $\beta_k\ge k/a$ by (3). With (3), the layer analogue of [[S34740]]: $N_k(K)\le CK^\beta$ implies $\chi(D^n_k)\ge(\binom nk/C)^{1/\beta}$, since $S_k\le N_k$ ([[S35341]]).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.3 (Proposition 1.6) and Section 1.4 (Proposition 1.7).

## History

- 2026-11-22 created in round 53 by line 04 (the coordinator's ladder, verified).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
