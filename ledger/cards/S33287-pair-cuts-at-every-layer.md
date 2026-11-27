---
id: S33287
aliases: [S33287]
kind: theorem
title: pair cuts at layer k - sum over terms of pi(s) <= |T| - chi(D^(n-2)_(k-1)), pi(s) >= 2^(-dim-1) - 1/(n-1); low-dimensional terms rare at layer 3 relative to the layer-2 floor
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S32861]
related: [S32862, S32863, S33286, S33288]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, layer-k, averaging, cuts, structure]
lean:
statement_sha: beef716e4a1abe55
---

## Statement

Let $n\ge3$, $1\le k\le n-1$, and let $T$ be a set of stabilizer states with $\delta_{n,k}=\sum_{|x|=k}|x\rangle\in\operatorname{span}T$. For $s\in T$ with support $A_s$ of dimension $d_s$, let $\pi(s)$ be the fraction of the pairs $\{i,j\}\subseteq[n]$ with $x_i+x_j\equiv0$ on $A_s$. Then
$$\sum_{s\in T}\pi(s)\le|T|-\chi(D^{n-2}_{k-1})\qquad\text{and}\qquad\pi(s)\ge2^{-d_s-1}-\tfrac1{n-1}.$$
Hence, if $n-1\ge2^{t+2}$, at most $2^{t+2}\big(|T|-\chi(D^{n-2}_{k-1})\big)$ elements of $T$ have $d_s\le t$.

## Description

$\frac12(1-Z_iZ_j)$ maps $\delta_{n,k}$ to $(|10\rangle+|01\rangle)_{ij}\otimes\delta_{n-2,k-1}$, of rank exactly $\chi(D^{n-2}_{k-1})$ (contract with $\langle10|_{ij}$), and kills $s$ iff $x_i+x_j\equiv0$ on $A_s$. Then apply [[S32861]] with the uniform measure on pairs. The bound on $\pi(s)$ comes from sorting the coordinates by the affine function $x_i|_{A_s}$: there are at most $2^{d_s+1}$ classes, and Cauchy–Schwarz bounds the collision probability.

At $k=2$ the floor is $\lceil\frac{n-2}2\rceil$, a pair version of [[S32863]]. At $k=3$ the floor is the layer-2 rank $\chi(D^{n-2}_2)$, while the uniform cuts of [[S32862]] have floors only about $\frac n2$ at layer 3. This is what lets Theorem H of line 03 lift to every layer ([[S33288]]). The cuts also kill terms of small reach: $\pi(s)\ge\binom{n-|N(s)|}2/\binom n2$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.5 (Lemma 1.5).

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
