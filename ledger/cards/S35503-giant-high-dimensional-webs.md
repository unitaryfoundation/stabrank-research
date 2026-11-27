---
id: S35503
aliases: [S35503]
kind: theorem
title: giant high-dimensional webs - binom(n,3) <= sum over E-components G of |G| min(C_1 |G|^2, 9 D_G^2); near-linear decompositions of D^n_3 get half their triples from components of n^(1-o(1)) terms of RMS dimension n^(1-o(1))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S34132, S34732, S35343, S35500]
assumes: []
concludes: []
related: [S35224, S35262, S35501, S33281, S34739, S35506]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [Dicke, third-layer, junk, components, dimension, structure]
lean:
statement_sha: 4d73c4a16dcf8a6a
---

## Statement

Let $T$ be a finite set of stabilizer states with odd-weight supports and $\delta_{n,3}=\sum_{s\in T}c_ss$. Join $s,s'\in T$ when $\mathrm{supp}\,s\cap\mathrm{supp}\,s'$ contains a point of $E=\{|x|\equiv3\ (4),\ |x|\ge7\}$, and let $G$ run over the connected components. Put $D_G^2=\frac1{|G|}\sum_{s\in G}(\dim\mathrm{supp}\,s+2)^2$ and $C_1=\frac{2048}3$. Then
$$\binom n3\le\sum_G|G|\min\big(C_1|G|^2,\,9D_G^2\big).$$
Consequently, with $\tau=\binom n3/(2|T|)$, more than $\frac12\binom n3$ triples $y$ satisfy $\sum_{s\in G}c_ss(y)\ne0$ only for components with $|G|\ge(\tau/C_1)^{1/2}$ and $D_G\ge(\tau/9)^{1/2}$.

## Description

Each component is a cancelling group ([[S34732]]), so $f_G=\sum_{s\in G}c_ss$ vanishes on $E$ and is nonzero on at most $N(|G|)\le C_1|G|^3$ triples ([[S35223]]); and $f_G\mathbf 1_{\{|x|\equiv3\,(4)\}}$ is supported on the weight-3 layer with a decomposition of $2|G|$ states on the same flats ([[S34132]]), so block dimension reach [[S35500]] bounds the same set by $\frac92|G|D_G^2$. Every triple lies in some $f_G$'s support; poor components cover fewer than $\tau|T|$ triples.

Reading: with $|T|\le Cn$ the rich components have at least $\frac n{91\sqrt C}$ terms and RMS dimension at least $\frac n{11\sqrt C}$; with $|T|\le n^{1+\epsilon}$ both are $\ge cn^{1-\epsilon/2}$. It merges the component-size bound ([[S35224]], [[S35262]]) and the dimension bound ([[S35500]], [[S35501]]) in the same components: the adversary for [[S33281]] must build cancelling webs of $n^{1-o(1)}$ terms of dimension $n^{1-o(1)}$ (hence junk $2^{n^{1-o(1)}}$ per term on average) producing a constant fraction of the triples. The polynomial group lemma enters only here and changes no exponent.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.4 (Theorem 1.6).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
