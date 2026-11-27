---
id: S41564
aliases: [S41564]
kind: theorem
title: OAI26 midpoint uniqueness - two parties that are both spectral midpoints of a and b are at spectral distance zero
status: proved
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561]
related: [S41562, S41563, S41565]
proofs: [attacks/round65-exponent/liu-zhou-source-check.md, "https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf"]
referees: []
superseded_by:
tags: [asymptotic-spectrum, tensor, literature, OAI26, round64]
lean:
statement_sha: e897a8ec07d3f24a
---

## Statement

Let $\phi$ be a spectral point on a finite party set containing $a,b,x,y$ ([[S41561]]). If $d_\phi(x,a)=d_\phi(x,b)=d_\phi(y,a)=d_\phi(y,b)=\frac12d_\phi(a,b)$, then $d_\phi(x,y)=0$.

## Description

Apply (3.4) to the same endpoints with the parameter $t=1/2$ and the two interval points $x,y$. The upper bound on their distance is zero. [OpenAI, Corollary 3.4, November 24 release](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

It is a rigidity statement: the pseudometric $d_\phi$ has unique midpoints. Check on known points: for a quantum functional with weights $\theta$ on single parties, $d(u,v)=\theta_u+\theta_v$, the hypotheses force $\theta_a=\theta_b$ and $\theta_x=\theta_y=0$, so $d(x,y)=0$. For gauge points (flattening ranks) distances are $0$ or $1$ and the hypothesis is void unless $d(a,b)=0$. Alman, Li and Pratt (arXiv:2604.01386) prove uniqueness results of a related kind for spectral points determined by matrix multiplication tensors; I have not compared them.

Used in [[S41566]] to identify the extension point $p$ with the Euclidean midpoint $M$.

## Evidence

Liu and Zhou, `hexagon:2611.01073v1`, page 4. Checks: `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 4.

## History

- 2026-11-26 created from the quotation in Liu–Zhou. To settle: obtain the OpenAI manuscript and referee Corollary 3.4.
- 2026-11-27 Settled from the cited preprint, Corollary 3.4. The source comparison is recorded in `attacks/round65-exponent/liu-zhou-source-check.md`.
