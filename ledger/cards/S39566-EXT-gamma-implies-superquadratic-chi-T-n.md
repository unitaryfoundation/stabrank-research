---
id: S39566
aliases: [S39566]
kind: theorem
title: reduction - EXT_gamma (S39565) gives chi(T^(x)n) >= (n log2(4 - 2 sqrt 2) / C)^(1/gamma), hence the goal S0023
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2301]
assumes: [S39565]
concludes: [S0023]
related: [S2305, S4552, S39264, S41811]
proofs: [attacks/round60-skeleton-uncertainty/05-and-exponent.md]
referees: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
superseded_by:
tags: [reduction, extent, T-state, goal, round60]
lean:
statement_sha: f6db8c4689ffe21e
---

## Statement

If $\gamma$ and $C$ are as in [[S39565]], then for every $n\ge1$,
$$\chi(T^{\otimes n})\ \ge\ \Bigl(\frac{n\log_2(4-2\sqrt2)}{C}\Bigr)^{1/\gamma},$$
where $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$. In particular [[S0023]] holds with every exponent below $1/\gamma$.

## Description

Proof: $\xi(T)=1/\cos^2(\pi/8)=4-2\sqrt2$, and the stabilizer extent is multiplicative on tensor products of single-qubit states (Bravyi et al. 2019), so $n\log_2\xi(T)=\log_2\xi(T^{\otimes n})\le\log_2\mathcal S_{\rm opt}(\chi(T^{\otimes n}))\le C\chi(T^{\otimes n})^\gamma$.

$\log_2(4-2\sqrt2)\approx0.228$. With $\gamma=\frac12$ this is the quadratic bound of [[S2301]] and [[S4552]] (up to the logarithm). The projection argument from [[S2305]] gives the fixed-error version under the same hypothesis ([[S41811]]).

This is the only statement found in round 60 line 05 that leads from the full-support world to the goal without passing through a W-tower conversion, which [[S39562]] bars at polynomial loss.

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, section 1.9.

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/10-referee-05.md (fixes listed there).
- 2026-11-24 non-file entry removed from `proofs` (referee 10 fix): the literature input is Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Quantum 3 (2019) 181, multiplicativity of stabilizer extent for products of single-qubit states.
