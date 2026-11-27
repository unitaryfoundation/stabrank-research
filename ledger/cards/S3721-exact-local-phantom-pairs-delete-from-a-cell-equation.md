---
id: S3721
aliases: [S3721]
kind: lemma
title: disjoint exact local phantom subsets delete from the cell equation
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100]
assumes: []
concludes: []
related: [S3521, S3160]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N72.md]
superseded_by:
tags: [phantom-clusters, m-cells, local-cancellation, round35]
lean:
statement_sha: 11ecb4ad472b9a85
---

## Statement

Let $\Omega\subseteq\mathbb F_2^n$ be non-empty, $T$ a finite index set, $s_l$ stabilizer states and $c_l\in\mathbb Q(i)$ with $\sum_{l\in T}c_ls_l(x)=t(x)$ for all $x\in\Omega$. If $P_1,\dots,P_r\subseteq T$ are pairwise disjoint and $\sum_{l\in P_q}c_ls_l(x)=0$ for all $x\in\Omega$ and all $q$, then $\sum_{l\in T\setminus\bigsqcup_qP_q}c_ls_l(x)=t(x)$ for all $x\in\Omega$.

## Description

Successor of clause (2) of [[S3521]], which is true; it is restated without the restriction $|T|\ge4$ and without $W_T$, which it never used. A subtraction. It names the notion used by [[S3527]] and by the phantom-collapsible definition in [[S3525]]. The Dicke analogue on flats is [[S3160]](1).

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 2.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Correct. Subtraction on $\Omega$; disjointness is all that is used. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
