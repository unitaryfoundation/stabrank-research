---
id: S35229
aliases: [S35229]
kind: lemma
title: layer-2 essential junk - an even covering term of dimension d has at least 2^(d-4) - 1 points of weight 2 mod 4 (>= 6) above each covered pair; without them d <= 4
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S34131]
assumes: []
concludes: []
related: [S35230, S34733]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: [attacks/round53-pg/05-referee-01.md]
superseded_by:
tags: [Dicke, second-layer, junk, structure]
lean:
statement_sha: 4adaa5f7a657050e
---

## Statement

Let $s$ be a stabilizer state whose support $A$ is an affine subspace of dimension $d$ contained in the even-weight strings. Let $\tau\subseteq[n]$ with $|\tau|=2$ and $\mathbf 1_\tau\in A$, and put $F_\tau=\{x:x_i=1\ \forall i\in\tau\}$. Then $\dim(A\cap F_\tau)\ge d-2$, and $A\cap F_\tau$ contains at least $2^{d-4}-1$ strings $x$ with $|x|\equiv2\pmod4$ and $|x|\ge6$. If it contains none, then $\dim(A\cap F_\tau)\le2$ and $d\le4$.

## Description

The layer-2 analogue of [[S34131]]. $A\cap F_\tau=\mathbf 1_\tau+V_\tau$ with $V_\tau$ an even code, and the junk points are the nonzero doubly-even words of $V_\tau$: the nonzero zeros of the quadratic form $\frac{|v|}2\bmod2$. That form has at least $2^{\dim V_\tau-2}$ zeros, and it has a nonzero zero once $\dim V_\tau\ge3$ (Chevalley–Warning). Used for the layer-2 junk budget [[S35230]]. A junk-free covering term covers at most $1+4+\binom42=11$ pairs.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.1, Lemma 1.1.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
