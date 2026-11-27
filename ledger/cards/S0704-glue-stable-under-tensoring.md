---
id: S0704
aliases: [S0704]
kind: lemma
title: glue is stable under tensoring - G(W' x U, W'' x U) = G(W',W'') tensor L_U
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0700]
assumes: []
concludes: []
related: [S0124, S0104]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [lattice, tensor, splitting, glue]
lean:
statement_sha: 53356da962a16590
---

## Statement

For any subspaces $X\subseteq\mathbb Q(i)^{N}$, $U\subseteq\mathbb Q(i)^{N'}$, $L_{X\otimes U}=L_X\otimes_RL_U$. Consequently, if $V=W'\oplus W''$ is a splitting and $U\ne0$ is stabilizer-spanned, then $V\otimes U=(W'\otimes U)\oplus(W''\otimes U)$ is a splitting with $G(W'\otimes U,W''\otimes U)\cong G(W',W'')\otimes_RL_U\cong G(W',W'')^{\dim U}$, so $\gamma(W'\otimes U,W''\otimes U)=\gamma(W',W'')$.

## Description

A saturated submodule of $R^N$ is a direct summand ($R$ is a DVR); extend bases of $L_X$, $L_U$ to bases of $R^N$, $R^{N'}$ and read coordinates in the product basis. $L_U$ is free, so tensoring is exact. So a good splitting of one factor is a good splitting of every product, with the same glue and dimensions multiplied by $\dim U$.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Lemma 2.3.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 3): $L_{X\otimes U}=L_X\otimes L_U$ via direct-summand bases, $G\otimes_RL_U\cong G^{\dim U}$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
