---
id: S3647
aliases: [S3647]
kind: lemma
title: An origin-avoiding flat is disjoint from the coordinate subcube of any subset of its free cone
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2560]
assumes: []
concludes: []
related: [S3300, S3648, S2721]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round36-referee/referee-N104.md]
superseded_by:
tags: [free-cone, origin-avoiding, dicke-layer]
lean:
statement_sha: 2d847c4032b487dd
---

## Statement

Let $W\subseteq\mathbb F_2^n$ be a non-empty affine flat with $0\notin W$ and let $C\subseteq C_0(W)=\{i:e_i\in\mathrm{dir}(W)\}$. Then $W\cap(\mathbb F_2^C\times\{0\}^{[n]\setminus C})=\emptyset$.

## Description

The sound clause S3300(1), split off as the review proposes and stated for every subset of the free cone, which is the form its use needs. Proof: the subcube lies in $\mathrm{dir}(W)$, so a common point $x$ gives $0=x+x\in W$. Not a duplicate: S2721 classifies origin-avoiding flats by minimum weight and does not state this.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 5, Lemma 5.1. Sanity check at $k=3$ in `scripts/r31_48_wave4_synthesis_check.py`, Test 1, labelled with the stale id S3260; not re-run here.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Split from S3300(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N104.md`): Correct. Subcube lies in $\mathrm{dir}(W)$, so a common point $x$ gives $0=x+x\in W$. Also fine at $C=\emptyset$ and $\dim W=0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
