---
id: S0706
aliases: [S0706]
kind: theorem
title: halving gives a law - H(c,C) gives A(M) <= C(1 + log M), H(c,C M^theta) gives A(M) <= C' M^theta
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0392, S0701, S0705]
assumes: []
concludes: []
related: [S0132, S0426, S0627, S0422]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [a-max, halving, recursion, growth]
lean:
statement_sha: e4348682d39981fc
---

## Statement

Let $0<c\le\frac12$, $\lambda=1/(1-c)$, $C>0$. (1) $\mathrm H(c,C)$ implies $A(M)\le C(1+\log_\lambda M)$ for all $M\ge1$. (2) For $\theta>0$, $\mathrm H(c,CM^\theta)$ implies $A(M)\le\frac{C}{1-(1-c)^\theta}M^\theta$ for all $M\ge1$. (3) $\mathrm{Split}_{1/2}(C)$ implies $A(M)\le C\lceil\log_2M\rceil$. (Notation of [[S0705]], $A$ of [[S0392]].)

## Description

Induction on $M$ with $A(1)=0$, using that $A$ is nondecreasing ([[S0422]]): a sub-span of dimension $\le(1-c)M$ has $a_{\max}\le A(\lfloor(1-c)M\rfloor)$. (1) $C+C(1+\log_\lambda((1-c)M))=C(1+\log_\lambda M)$. (2) With $D=C/(1-(1-c)^\theta)$, $CM^\theta+D(1-c)^\theta M^\theta=DM^\theta$. (3) $A(M)\le C+A(\lceil M/2\rceil)$ by [[S0701]], and $\lceil\log_2\lceil M/2\rceil\rceil=\lceil\log_2M\rceil-1$ for $M\ge2$. Route 03's two-strand chains ($A(M)\ge M/2-1$, S0664) show that the hypotheses fail for every $g=o(M)$ ([[S0717]]); only (2) at $\theta=1$ (a linear law $A(M)=O(M)$) remains possible in this sub-span form. The relaxed form, where the halves may be any spans and polynomially many states may be added, is [[S0710]] to [[S0713]].

Referee note (route 13): the monotonicity of $A$ ([[S0422]]) is not needed. Run strong induction with the claimed bound $f(M)$, which is nondecreasing: a sub-span $W$ of dimension $m\le(1-c)M$ has $a_{\max}(W)\le A(m)\le f(m)\le f((1-c)M)$ (and $a_{\max}=0$ if $m=0$). So S0422 is listed under `related`, not `uses`.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Theorem 3.1.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 4): (1) to (3) re-derived, including $\lceil\log_2\lceil M/2\rceil\rceil=\lceil\log_2M\rceil-1$ for $M\ge2$; fix: strong induction on the nondecreasing bound replaces S0422 (moved to `related`). Status set to refereed.
- 2026-10-12 archived by the coordinator (ledger review): correct, but it serves the universal exchange law or the qubit-count bounds on $a_{\max}$, both closed by [[S0664]] and [[S0667]]; no open card depends on it.
