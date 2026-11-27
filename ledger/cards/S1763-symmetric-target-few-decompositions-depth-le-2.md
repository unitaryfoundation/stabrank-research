---
id: S1763
aliases: [S1763]
kind: proposition
title: a symmetric target with fewer than n optimal decompositions and chi < n has every rank-attaining span of depth <= 2 (n >= 5)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0100, S0101, S1660, S1669, S1762]
related: [S0103, S0727, S0925, S0371, S0726, S1761, S1764, S1766, S1765]
proofs: [attacks/round30-structure/08-symmetric-01-targets.md, scripts/r30_08_symspan.py]
referees: [attacks/round30-structure/13-referee-08.md]
superseded_by:
tags: [exact, 2-adic, exchange, symmetric-target, Dicke]
statement_sha: 712f45445826b498
---

## Statement

Let $n\ge5$ and let $t\in\mathbb Z[i]^{2^n}$ be invariant under all qubit permutations. If $\chi(t)<n$ and $t$ has fewer than $n$ optimal decompositions, then $e^{\min}(V,t)\le2$ for every rank-attaining span $V$ of $t$; in particular $e^{\min}(t)\le2$.

## Description

By [[S1762]] every term of every optimal decomposition is an $S_n$-invariant stabilizer state, so every rank-attaining span consists of $S_n$-invariant functions, and [[S1669]] (route 03: every stabilizer span of fully symmetric functions has $a_{\max}\le2$ for $n\ge5$) gives $e^{\min}(V,t)\le a_{\max}(V)\le2$. Independent confirmation of [[S1669]] by a different enumeration: `scripts/r30_08_symspan.py N` runs over all linearly independent subsets of the 18 symmetric rays, identifies spans by the set of symmetric rays they contain, and computes $\Sigma(V)$ (all stabilizer rays of $V$) and the Smith exponents with `sigma_and_amax`/`smith_exponents` of `r26_04_amax.py`; for $N=5,6,7,8$ it finds the same 511 spans and the same $(\dim,a_{\max})$ histogram as S1669 (and 439 spans with $\max a_{\max}=2$ at $N=4$). This explains all deep complete cells of the union-of-layers tables at $n=5,6,7$ that have a unique optimal decomposition ([[S1761]], [[S1764]], [[S1766]]): uniqueness forces symmetric terms, and symmetric spans are at most $2$ deep. For $n\ge5$, a union of layers can have a rank-attaining span of depth $\ge3$ only if it has $\ge n$ optimal decompositions or $\chi\ge n$. The bound $e^{\min}(V,t)\le a_{\max}(V)$ uses that $t$ is integral ($t\in L_V$) and a lattice-maximal basis ([[S0101]]).

## Evidence

- Route file Theorem 4.11 (re-computation), Corollary 4.12.

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-10-10 refereed Correct by round 30 route 13 (`attacks/round30-structure/13-referee-08.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
