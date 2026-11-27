---
id: S37380
aliases: [S37380]
kind: lemma
title: steep terms near a larger term are near-cut pieces of it - if d_t - d_v = Delta and delta(t,v) = Delta + kappa then sigma_t(v) <= kappa+1, e_t(v) >= Delta, sigma_v(t) >= Delta + kappa/2, e_v(t) <= kappa/2 + 1
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S36780]
assumes: []
concludes: []
related: [S37140, S37024, S37300, S37020]
proofs: [attacks/round56-milestone/04-many-centres.md]
referees: [attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md]
superseded_by:
tags: [Lagrangian-distance, aligned-ancestor, cut-piece, second-layer]
lean:
statement_sha: 4a4b028680ba8356
---

## Statement

Notation of S36780. Let $t,v$ be stabilizer states on the same qubits with $A_t\cap A_v\ne\emptyset$ and $d_v\le d_t$; put $\delta=\delta(t,v)$, $\Delta=d_t-d_v$ and $\kappa=\delta-\Delta$ (so $\kappa\ge0$). Then (a) $\sigma_t(v)\le\kappa+1$, $e_t(v)\ge\Delta$ and $\dim(A_t\cap A_v)\ge d_v-\kappa-1$; (b) $\sigma_v(t)\ge\Delta+\kappa/2$, $e_v(t)\le\kappa/2+1$ and $\dim(V_t\cap V_v)\ge d_v-\kappa/2-1$.

## Description

A term whose deficit relative to a larger overlapping term is almost its Lagrangian distance from it ("maximally steep", $\kappa=O(1)$) is, up to $O(\kappa)$ directions, a cut piece of the larger term: its direction space lies in the larger one and the ratio is invariant on the overlap. Proof: S36780(c) at both centres ($\delta\ge\sigma_t(v)+e_t(v)-1$ with $e_t(v)\ge d_t-d_v$; $\delta\le2\sigma_v(t)-\Delta$ from $e_v(t)\le\sigma_v(t)+d_v-d_t$). Reading in the original frame: a top term is an aligned ancestor (S37140) of every nearly maximally steep neighbour, so one ancestor serves a whole geometric chain and steep centres do not crowd ancestors. Line 02's frame change (S37300) makes this reading moot for the milestone, since in the frame of a full-dimensional centre no term is larger; the lemma remains a correct description of steepness in a fixed frame.

## Evidence

`attacks/round56-milestone/04-many-centres.md`, Section 1.2.

## History

- 2026-11-23 created in round 56 by line 04 (many centres).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
