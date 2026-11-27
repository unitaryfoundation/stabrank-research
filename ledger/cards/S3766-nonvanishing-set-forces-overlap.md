---
id: S3766
aliases: [S3766]
kind: lemma
title: off-layer points of a nonvanishing set of a cell lie in low flats or the next overlap
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760]
related: [S2981]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N122.md]
superseded_by:
tags: [project-b, overlap, parity-sub-hull]
statement_sha: ca8ee975411c068a
---

## Statement

In the setting of [[S3760]], let $|T|=m$, let $\mathrm{Ov}_{r}(H):=\{x:\#\{l\in H:x\in A_l\}\ge r\}$, and let $Z\subseteq A_T$ be a set on which $g_T^H$ has no zero. Then $(Z\cap(C_T^H\setminus U_{\le T_*}))\setminus\Lambda_k=\emptyset$ and $Z\setminus(\Lambda_k\cup U_{\le T_*})\subseteq\mathrm{Ov}_{m+1}(H)$.

## Description

The single step behind every $\mathrm{Ov}$ inclusion in route 35 Theorem 2.1, parts (2), (3), (4)(a) and (4)(b). By [[S2621]](1), $g_T^H=0$ on $(C_T^H\setminus U_{\le T_*})\setminus\Lambda_k$, which gives the first claim. A point of $Z$ outside $\Lambda_k\cup U_{\le T_*}$ is therefore outside $C_T^H$, so it lies in $A_{l'}$ for some $l'\in H\setminus T$, as well as in the $m$ flats of $T$.

Apply with $Z=F_*(T,a)$ on [[S3765]], [[S3770]]; with $Z=F_*(T)$ on [[S3768]]; with $Z$ the set of [[S3772]].

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1, lines 136, 141, 151, 155.

## History

- 2026-10-30 created in round 35 by agent recard-35, factoring the Ov clauses out of route 35 Theorem 2.1.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Correct. Pointwise from S2621(1): cell points off the layer are zeros of $g_T^H$, so a non-zero point off $\Lambda_k\cup U_{\le T_*}$ leaves $C_T^H$ and lies in one more piece of $H$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
