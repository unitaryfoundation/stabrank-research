---
id: S0705
aliases: [S0705]
kind: definition
title: the splitting properties Split(c,g), Split_half(C) and the halving property H(c,g)
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0700]
assumes: []
concludes: []
related: [S0563, S0392]
proofs: []
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [definition, a-max, splitting, halving]
lean:
statement_sha: 34fc6e9ae62b6335
---

## Statement

Let $0<c\le\frac12$ and $g:\mathbb N\to\mathbb R_{\ge0}$ nondecreasing. $\mathrm{Split}(c,g)$: every stabilizer-spanned $V$ with $M=\dim V\ge2$ has a splitting $V=W'\oplus W''$ ([[S0700]]) with $\min(\dim W',\dim W'')\ge cM$ and $\gamma(W',W'')\le g(M)$. $\mathrm{Split}_{1/2}(C)$: every such $V$ has a splitting with $\max(\dim W',\dim W'')\le\lceil M/2\rceil$ and $\gamma\le C$. $\mathrm H(c,g)$ (halving): every such $V$ contains a stabilizer-spanned subspace $W\subseteq V$ with $\dim W\le(1-c)M$ and $a_{\max}(V)\le a_{\max}(W)+g(M)$. The superscript $\mathrm{sb}$ restricts to sub-basis splittings, resp. to $W$ spanned by part of a lattice-maximal basis.

## Description

By [[S0701]], $\mathrm{Split}(c,g)\Rightarrow\mathrm H(c,g)$ (take $W$ the deeper half). The content of $\mathrm H$ is that the deep half lies inside $V$: without that requirement the statement would only restate a growth bound on $A(M)$ ([[S0392]]). For $cM\le1$ every splitting qualifies. Iterating gives laws for $A$ ([[S0706]]).

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Definition 3.0.

## History

- 2026-10-10 created in round 29 by route 05.
- 2026-10-10 checked by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 4): well-formed; $\mathrm{Split}(c,g)\Rightarrow\mathrm H(c,g)$ confirmed. No change.
