---
id: S4063
aliases: [S4063]
kind: conjecture
title: Conj - after modifying an optimal decomposition by O(n^2) states, the deep 3-overlap has Hilbert function at most (1 - delta) C(n,k)
status: stated
priority: parked
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S0047, S2880]
assumes: []
concludes: []
related: [S2149, S2346, S2424, S3221, S3621, S3743, S4062, S0622, S0023]
proofs: []
referees: []
superseded_by:
tags: [Dicke, conjecture, high-deep-web, hilbert-function, successor]
lean:
statement_sha: f0e039d54627d0e5
---

## Statement

There are an integer $k\ge3$ and constants $\delta\in(0,1]$, $C\ge0$ such that for all large $n$ the following holds, with $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $e_{\mathrm{sh}}=0$, $T_*=a_N-1+\lceil5k/2\rceil$, with $U_{\le T_*}$, $H_{\mathrm{deep}}$ as in [[S2880]], and $h$ the Hilbert function of [[S0047]]. Some exact stabilizer decomposition of $\mathbf 1_{\Lambda_k}$ of rank $\chi(D^n_k)$, with coefficients in $\mathbb Q(i)$, becomes after modification by at most $Cn^2$ stabilizer states an exact stabilizer decomposition with coefficients in $\mathbb Q(i)$ that satisfies
$$h_{\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)\ \le\ (1-\delta)\binom nk.$$

## Description

The hypothesis of [[S3221]] as a card of its own, which is what the old reductions from S2149 at $\mu_0=2$ actually assumed. By [[S3221]] it implies [[S0622]], and then [[S0023]] by [[S0623]].

Why a new card. S2149 as sealed bounds the multiplicity at $\delta N$ points of the layer, so it speaks only of the in-layer part of the overlap. Closure pays for the whole set in $\mathbb F_2^n$, and no proved step turns the first into the second. Example E of `attacks/round35-repair/referee-X4.md` has empty in-layer overlap and Hilbert function at least $N$. It is not rank-attaining, so it is no counterexample to S2149 implying this card; it only shows that the implication needs a new idea. Route 24 Conjecture 5.1, the source of S2149, bounded exceptional points in $\mathbb F_2^n$ by number, and in that form it would suffice; the sealed text weakened it.

A sufficient form closer to S2149: by [[S3621]](2), at threshold $a\ge k$ only the points above the layer are paid in Hilbert terms, so an in-layer bound plus a bound on $h$ of the part of weight $>k$ would serve.

At general $\mu_0$ with $k>2\mu_0$ the same reduction is [[S2424]](3), with a cover of $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}$. There the pair and higher flats cost powers of $M$. At $\mu_0=2$ with this card, [[S2880]] has no such cost, so every $k\ge3$ works.

The modification budget $Cn^2$ is kept from S2149, S3221. Taking it to be $0$ gives a stronger conjecture with the same conclusion.

## Evidence

`attacks/round35-repair/W3-D-note.md`, section 6. Reduction: [[S3221]].

## History

- 2026-10-30 created in round 35 by agent W3-D, from the hypothesis of S3221 and `attacks/round35-repair/referee-X4.md`.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
