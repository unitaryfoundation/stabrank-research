---
id: S3974
aliases: [S3974]
kind: lemma
title: Greedy decomposition of a cell into global phantom clusters and a globally phantom-free core
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3970, S3971]
assumes: []
concludes: []
related: [S3160]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-12]
referees: [attacks/round37-referee/referee-R30.md]
superseded_by:
tags: [round35, Dicke, phantom-cluster, greedy-core]
lean:
statement_sha: abd45ac58ef1cf7d
---

## Statement

In the setting of [[S3970]], $T$ is the disjoint union of global phantom clusters $P_1,\dots,P_r$ and a subset $T_{\mathrm{red}}$ no non-empty subset of which is a global phantom cluster.

## Description

Clause (3) of [[S3160]], which was true. Delete a global phantom cluster while one exists. Each lies in $T$, so its flat contains $A_T\ne\emptyset$, and each has size at least 2 by [[S3971]]. The decomposition need not be unique. Route 44 adds a further decomposition into local clusters; no card uses it.

The sealed texts of S3381-S3383, S3385, S3387 and S3388 speak of "the" phantom-reduced core. Any core of this card, or any family as in [[S3970]], serves them.

## Evidence

Route 44 Theorem 1.2(3) and its proof. Checked by referee R17.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of S3160(3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R30.md`): Correct. Greedy deletion terminates because $T$ is finite and each cluster is non-empty; every subset of $T$ has $A_P \supseteq A_T \ne \emptyset$. $r = 0$ and $T_{\mathrm{red}} = \emptyset$ are legal. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
