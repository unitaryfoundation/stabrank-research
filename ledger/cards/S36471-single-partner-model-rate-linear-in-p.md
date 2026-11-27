---
id: S36471
aliases: [S36471]
kind: proposition
title: single-partner model at rate Theta(p) - if every pair-face of a maximal term in a block has a cut partner, one block-directed Pauli fixes the term and floor((p+2)/8) partners
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36470, S36091, S36092, S35821]
assumes: []
concludes: []
related: [S36331, S36371, S36472, S36173]
proofs: [attacks/round55-beyond-linear/01-unbounded-rate.md]
referees: [attacks/round55-beyond-linear/06-referee-01.md]
superseded_by:
tags: [W-state, product, multi-face, move, rate, second-layer]
lean:
statement_sha: 627d96c014a17af6
---

## Statement

Let $\sum_{u\in T}c_uu=W_a\otimes W_b$ with $T$ a finite set of pairwise non-proportional stabilizer states and all $c_u\ne0$, let $\gamma(a,b)=\chi(W_a\otimes W_b)$, let $t\in T$ satisfy $\dim A_u\le\dim A_t$ for all $u\in T$, let $B$ be one of the two blocks, $p=\dim\pi_B(A_t)\ge6$, and $I_B\subseteq B$ a set of $p$ coordinates affinely independent on $A_t$. If for every pair $k\ne l$ in $I_B$ some $u\in T\setminus\{t\}$ satisfies $A_t\cap\{x_k=x_l=1\}\subseteq A_u$ and $c_tt+c_uu\equiv0$ on $A_t\cap\{x_k=x_l=1\}$, then $|T|\ge\lfloor(p+2)/8\rfloor+1+\gamma(a-2,b)$ if $B$ is the first block and $|T|\ge\lfloor(p+2)/8\rfloor+1+\gamma(a,b-2)$ if $B$ is the second.

## Description

The model case of round 54 (S36092) at full strength: rate at least $(p+3)/16$, linear in $p$, instead of $\frac32$ (S36092) or $\log p/\log\log p$ (Ramsey, round-54 referee 16, Fix R). Proof: by S36470 the cut partners chosen for the pairs number at least $\lceil(p-1)/2\rceil$; each has $\sigma,e\le4$ (S36092(b)); the cokernel bound S36091 for $k$ of them gives a subspace of $X$-parts of codimension $\le8k-4\le p-2$, which contains a vector with two ones in $B$; the R5 move S35821 with $\lambda=1$. The hypothesis (every face cancelled by one term) is the G1-free model; G1 is the open part, see S36473.

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Section 1.2 (Proposition 2).

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
