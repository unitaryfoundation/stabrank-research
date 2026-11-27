---
id: S0749
aliases: [S0749]
kind: theorem
title: reduction - the sieve-pair pattern S0748 implies the goal S0023; with C chi pieces it gives chi(D^n_k) = Omega((n/log n)^k)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0740, S0303]
assumes: [S0748]
concludes: [S0023]
related: [S0744, S0745, S0111]
proofs: [attacks/round29-depth/07-target-lever.md]
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [reduction, Dicke, exchange, sieve]
statement_sha: 9b93efaaef7b0cb1
---

## Statement

If [[S0748]] holds with $(k,C)$, then $\chi(D^n_k)\ge n^{k/C-o(1)}$, so $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $\epsilon<k/C-2$ and all large $n$, and [[S0023]] follows. Also, unconditionally: any family of representations of $\mathbf 1_{\Lambda_k}$ with at most $C\chi(D^n_k)$ pieces, in which every piece of dimension $>C\log_2n$ has valuation $\ge-2$, forces $\chi(D^n_k)\ge c_{k,C}(n/\log n)^k$.

## Description

Route 07 of round 29, Theorem 5.1 and Corollary 5.3. Take $T=\max(\lceil5k/2\rceil+a_N,\lceil C\log_2n\rceil)=O(\log n)$. Then all pieces of dimension $>T$ have valuation $\ge-2\ge3-\frac2k(T+1-a_N)$. By [[S0740]], the number of pieces is $\ge(\binom nk-D_{k-1}(n))/D_k(T)\ge c(n/\log n)^k$. Then [[S0303]].

This is the precise statement that route 06's pattern ("depth only from sieve pairs") cannot persist at polynomial rank below $\tilde\Omega(n^k)$. Either the depth of near-optimal decompositions of the layer grows polynomially, or the rank is almost maximal.

## Evidence

`attacks/round29-depth/07-target-lever.md` §5.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): no change needed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
