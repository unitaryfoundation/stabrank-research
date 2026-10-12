---
id: S0710
aliases: [S0710]
kind: definition
title: relative exponent r(V,V') of an enlargement and the relaxed halving property Rel(c,C,theta)
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0700]
assumes: []
concludes: []
related: [S0741, S0746, S0705]
proofs: []
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [definition, lattice, enlargement, relaxed, halving]
lean:
statement_sha: 623930df119641cd
---

## Statement

For stabilizer-spanned $V\subseteq V'$ let $r(V,V')=\min\{e\ge0:\varpi^eL_V\subseteq L_S(V')\}$ (so $r(V,V)=a_{\max}(V)$, and $r$ does not increase when $V'$ grows). For $0<c\le\frac12$, $C\ge1$, $\theta\ge0$, $\mathrm{Rel}(c,C,\theta)$ says: every stabilizer-spanned $V$ of dimension $M\ge2$ satisfies $V\subseteq W_1+W_2+E$ for stabilizer-spanned $W_1,W_2,E$ (not necessarily inside $V$) with $\dim W_i\le(1-c)M$, $\dim E\le CM^C$ and $\varpi^{\lfloor CM^\theta\rfloor}L_V\subseteq L_{W_1}+L_{W_2}+L_S(E)$.

## Description

The enlargement-tolerant version of the halving property [[S0705]], prompted by route 07 (relaxed depth [[S0741]], enlargement laws [[S0746]]): the two halves may be arbitrary spans and polynomially many extra stabilizer states may be thrown in at each step. With $W_1=W_2=0$ it is the one-shot statement "some $V'\supseteq V$ of dimension $\le CM^C$ has $r(V,V')\le CM^\theta$"; the local, genuinely recursive case is $\theta=0$ (constant glue per step). Iteration: [[S0711]].

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Section 9, Definition 9.2, and Remark 10.3.

## History

- 2026-10-10 created in round 29 by route 05.
- 2026-10-10 checked by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 6): well-formed; $r$ finite and non-increasing in $V'$; agrees with the relative exponent of S0741. No change.
