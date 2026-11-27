---
id: S35506
aliases: [S35506]
kind: conjecture
title: RD3 - some near-optimal decomposition of D^n_3 has root-mean-square term dimension at most n^(1-theta)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33281, S35507, S35500, S35501, S35503, S35505, S33300]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, dimension, normal-form, open]
lean:
statement_sha: 99d2f24de48dc190
---

## Statement

There are $\theta\in(0,\frac12]$, $C\ge1$ and $n_0$ such that for every $n\ge n_0$ there is a finite set $T$ of stabilizer states with $\delta_{n,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$, $|T|\le C\chi(D^n_3)$ and
$$\sum_{s\in T}(\dim\mathrm{supp}\,s)^2\le C\,|T|\,n^{2-2\theta}.$$

## Description

The weakest clean hypothesis found in round 53 (line 09) that gives the superlinear third layer [[S33281]]: by [[S35507]] it implies $\chi(D^n_3)\ge n^{1+2\theta}/(30C^2)$. A sufficient form: at most a fraction $n^{-2\theta}$ of the terms of some near-optimal decomposition have dimension above $n^{1-\theta}$. Implied by its junk form (average junk $\le2^{n^{1-\theta}}$, through Lemma 1.0 of the route file, or directly by [[S35501]]), and much weaker than the low-dimension normal form LD of line 03 (polynomial junk, logarithmic dimension; [[S35300]]).

Its negation is the adversary of [[S35503]]: every near-optimal decomposition produces a constant fraction of the triples inside cancelling webs of $n^{1-o(1)}$ terms of dimension $n^{1-o(1)}$. [[S35505]] shows that no argument using only flats and junk counts can exclude that.

Not a layer-2 statement: the reduction uses only the W law; the slice of $T$ at $x_n=1$ is a decomposition of $\delta_{n-1,2}$ of size $C\chi(D^n_3)$, not near-optimal; and for $\theta\le\frac12$ the conclusion $n^{1+2\theta}\le n^2$ is consistent with $\chi(D^n_2)=O(n)$ (every bound above $n^2$ at layer 3 implies [[S1125]], [[S35511]]). The same statement for all weight-3 vectors would imply PG$_2$ and is therefore blocked; the Dicke form is not.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Sections 1.7 and 2.

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); cites cards not adopted: S35300.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
