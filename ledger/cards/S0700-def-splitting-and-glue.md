---
id: S0700
aliases: [S0700]
kind: definition
title: splittings of a stabilizer span, the glue module G(W',W'') and the glue gamma
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101]
assumes: []
concludes: []
related: [S0540, S0543, S0563]
proofs: []
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [definition, lattice, a-max, splitting, glue]
lean:
statement_sha: f2475cd131c249b2
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned. A *splitting* of $V$ is an internal direct sum $V=W'\oplus W''$ in which $W'$ and $W''$ are stabilizer-spanned. It is a *sub-basis splitting* if $W'=\mathrm{span}B'$ and $W''=\mathrm{span}B''$ for a partition $B=B'\sqcup B''$ of a lattice-maximal stabilizer basis $B$ of $V$ ([[S0101]]). The *glue module* is $G(W',W'')=L_V/(L_{W'}\oplus L_{W''})$ (a finite $R$-module) and the *glue* $\gamma(W',W'')$ is its exponent, the least $e\ge0$ with $\varpi^eL_V\subseteq L_{W'}\oplus L_{W''}$.

## Description

The glue measures how far the integral lattice of $V$ is from the direct sum of the integral lattices of the two halves. It unifies three bounds of round 28: adjoining a state ([[S0540]]: the glue against a line $\mathbb Q(i)s$ is the congruence depth $k_0$), the Pauli split ([[S0563]]: glue $\le2$) and disjoint supports ([[S0543]]: glue $0$). See [[S0701]] for the basic inequality $a_{\max}(V)\le\gamma+\max(a_{\max}(W'),a_{\max}(W''))$.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Definition 2.0.

## History

- 2026-10-10 created in round 29 by route 05.
- 2026-10-10 checked by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 2): well-formed ($G$ finite since $L_{W'}\oplus L_{W''}$ has full rank in $L_V$); no change.
