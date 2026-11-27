---
id: S1626
aliases: [S1626]
kind: proposition
title: a size bound for deep rank-attaining spans of the second layer is a bound on chi itself - (every rank-attaining span with e_min >= e0 has dim >= f) implies chi(D^n_2) >= min(f, ceil(N / D_2(a_N + 1 + e0))) and follows from chi(D^n_2) >= f
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0100, S0620]
assumes: []
concludes: []
related: [S1122, S1125, S1143, S1142, S1181, S0727, S0624]
proofs: [attacks/round30-structure/01-bounded-depth.md]
referees: [attacks/round30-structure/10-referee-01.md, attacks/round36-referee/referee-N40.md]
superseded_by:
tags: [Dicke, second-layer, 2-adic, exchange, obstruction]
statement_sha: fd6c581a25978e01
---

## Statement

Fix $n\ge2$, $e_0\ge1$, $f\ge0$, and let $(\mathrm R_{f,e_0})$ be: every rank-attaining span $V\ni\mathbf 1_{\Lambda_2}$ on $n$ qubits with $e^{\min}(V,\mathbf 1_{\Lambda_2})\ge e_0$ has $\dim V\ge f$. Put $F_{e_0}=\lceil\binom n2/D_2(a_N+1+e_0)\rceil$. Then $(\mathrm R_{f,e_0})$ implies $\chi(D^n_2)\ge\min(f,F_{e_0})$, and $\chi(D^n_2)\ge f$ implies $(\mathrm R_{f,e_0})$. In particular, for $f\le F_3$, $(\mathrm R_{f,3})$ at $n$ holds iff $\chi(D^n_2)\ge f(n)$, and "$(\mathrm R_{f,3})$ for all large $n$ with $f(n)\ge n^{1+\epsilon}$ for some $\epsilon>0$" is equivalent to [[S1125]].

## Description

Proof: a rank-attaining span exists and has dimension $\chi$; either one has $e^{\min}\ge e_0$ and $(\mathrm R)$ applies, or one has $e^{\min}\le e_0-1$ and [[S0620]] at $k=2$ gives $\chi\,D_2(a_N+2+e^{\min})\ge\binom n2$. Conversely every rank-attaining span has dimension $\chi$. $F_3=\Theta(n^2/\log^2n)\ge n^{1+\epsilon}$ for $\epsilon<1$ and large $n$, so the equivalence with S1125 holds for any $f\ge n^{1+\epsilon}$ (replace $f$ by $\min(f,F_3)$); a merely superlinear $f$ such as $n\log n$ would give only $\chi\ge n\log n$, which is weaker than S1125.

Why it matters (round 30 brief, route 01 target): "a rank-attaining decomposition of $\mathbf 1_{\Lambda_2}$ of depth $\ge3$ has at least $f(n)$ pieces, $f$ superlinear" is not an intermediate step: it is the superlinear second-layer bound itself. Depth $\ge3$ is automatic for cheap spans ($n\ge466$, [[S1122]]), and at $\dim V\le n$ the forced depth is $\ge\sqrt n/2-2\log_2n-5$ by [[S0620]], so a proof through the depth-3 filtration must in effect control depth of order $\sqrt n$. Over all spans (not only rank-attaining) the analogous statement is equivalent to $c^*_2>0$ ([[S1143]]). At $(7,2)$ rank-attaining spans with $e^{\min}\ge3$ exist unconditionally ([[S1628]]).

## Evidence

`attacks/round30-structure/01-bounded-depth.md` Proposition 4.1.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct after fix by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): both directions and the use of S0620 at $k=2$ re-derived. Statement fix before the first build (S1125 is $n^{1+\epsilon}$, not "superlinear"): old "In particular "$(\mathrm R_{f,3})$ for all large $n$ with $f$ superlinear" is equivalent to [[S1125]].", new "In particular, for $f\le F_3$, $(\mathrm R_{f,3})$ at $n$ holds iff $\chi(D^n_2)\ge f(n)$, and "$(\mathrm R_{f,3})$ for all large $n$ with $f(n)\ge n^{1+\epsilon}$ for some $\epsilon>0$" is equivalent to [[S1125]]."; Description adjusted to match. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Minor. Both implications and the $F_3$ iff hold. The S1125 equivalence is proved only with $f$ existentially quantified, not for each fixed $f$. Repair: take $f=n^{1+\epsilon}$ for the converse. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
