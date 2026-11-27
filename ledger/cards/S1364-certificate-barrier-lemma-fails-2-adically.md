---
id: S1364
aliases: [S1364]
kind: proposition
title: the counting lemma of the certificate barrier fails 2-adically - the all-ones state is (1+i)^m-orthogonal to all but a 2^(-Omega(n^2)) fraction of stabilizer states
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100]
assumes: []
concludes: []
related: [S0023, S0052, S0340, S0620, S1120]
proofs: [attacks/round29-depth/38-hybrid-archimedean.md]
referees: [attacks/round29-depth/39-referee-38.md]
superseded_by:
tags: [barrier, 2-adic, certificate, round29]
lean:
statement_sha: 1e65b744ed3ce359
---

## Statement

Let $\mathrm{Stab}_n$ be the set of unnormalised stabilizer vectors $\tau\mathbf 1_A$ (one per ray), $W=\mathbf 1_{\mathbb F_2^n}$, $\varpi=1+i$. For every stabilizer vector $s=\tau\mathbf 1_A$, $\langle W,s\rangle$ is $0$ or a unit times $\varpi^j$ with $j\ge\dim A$. Hence for every integer $m\ge1$
$$\frac{\#\{s\in\mathrm{Stab}_n:\langle W,s\rangle\notin\varpi^m\mathbb Z[i]\}}{|\mathrm{Stab}_n|}\ \le\ m\,2^{\,nm+2m+m^2/2-n-n(n+1)/2},$$
which is $2^{-\Omega(n^2)}$ for $m\le(\sqrt2-1-\epsilon)n$.

## Description

Lemma 1 of `attacks/round2/18-certificate-barrier.md` (no nonzero vector is orthogonal to more than half of the stabilizer states) drives the union bound that caps exact dual certificates of stabilizer rank $r$ at $\frac r2n^2$ (the barrier recorded in [[S0023]]). Its $2$-adic analogue is false in the strongest way: a single rank-$1$ functional is $\varpi^m$-orthogonal to almost all stabilizer states. Proof: $|\sum_A\tau|^2=2^{\dim A}\sum_{h\in\mathrm{rad}}(\cdots)\in\{0,2^{\dim A+\rho}\}$, a Gaussian integer of norm $2^j$ is a unit times $\varpi^j$; count states with support dimension $<m$ ($\le2^{n(d+1)}$ flats of dimension $d$, $\le4^d2^{d(d-1)/2}$ phases each) against $|\mathrm{Stab}_n|=2^n\prod_{j\le n}(2^j+1)$. Consequence for proofs: the exact $2$-adic engine ([[S0620]], [[S1120]]: pairing with $p=p_1p_2$, exactly orthogonal to the exempt pieces and $\varpi$-adically small on the rest; at $k=2$, $p$ has stabilizer rank $\le2$) is a mod-$\varpi^m$ certificate argument to which the round-7 union bound does not apply. Its cap is depth (the $A(M)$ problem), not counting. This does not exclude some other $2$-adic counting barrier.

Precise meaning (referee, route 39). A mod-$\varpi^m$ analogue of Lemma 1 must be stated for primitive $W$ (not all entries in $\varpi\mathbb Z[i]$), since $\varpi^mW$ is trivially $\varpi^m$-orthogonal to everything; $W=\mathbf 1$ is primitive, and already at $m=1$ it is $\varpi$-orthogonal to every state except the $2^n$ point states. So for any $2^{o(n^2)}$ i.i.d. uniform stabilizer states, $W=\mathbf 1$ is with high probability a rank-$1$ mod-$\varpi^m$ certificate: the union-bound proof of Theorem 2 yields nothing for such certificates. This is a statement about that proof. The engine's actual condition, $v(b_l\langle p,s_l\rangle)\ge1$, depends on the depth of $b_l$. The bound of the Statement is crude. The exact number of rays with support dimension $d$ is $2^{n-d}\binom nd_2\,4^d2^{d(d-1)/2}$, so the bad fraction is at most $7\cdot2^{-(n-m+1)(n-m+2)/2}$, which is $2^{-\Omega(n^2)}$ for every $m\le(1-\epsilon)n$, not only for $m<(\sqrt2-1)n$ (`scripts/r29_39_gauss.py count`).

## Evidence

`attacks/round29-depth/38-hybrid-archimedean.md` Proposition 4.1, 4.2. Exact check of the valuation clause on all $1080$ three-qubit states: `uv run --with numpy python scripts/r29_38_gram.py ones 3` (valuations $j\in[\dim A,2\dim A]$ observed, $j=6$ only for $W$ itself).

## History

- 2026-10-10 created in round 29 by route 38.
- 2026-10-10 refereed Correct by round 29 route 39 (`attacks/round29-depth/39-referee-38.md` §S1364: Gauss sum $|\Sigma|^2\in\{0,2^{d+\rho}\}$ re-derived, and checked exactly for every $\mathbb Z_4$ quadratic form on $\mathbb F_2^d$, $d\le4$, by `scripts/r29_39_gauss.py sums 4`; the count and the constant $\sqrt2-1$ re-derived; exact fractions computed). Description: paragraph on the precise meaning and the sharp count added. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
