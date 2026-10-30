---
id: S3976
aliases: [S3976]
kind: lemma
title: Nested global phantom clusters differ by at least two pieces with even top shell
status: proved
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S3970, S3971]
assumes: []
concludes: []
related: [S3161, S2622]
proofs: [attacks/round35-repair/W2-J-note.md#sec-2]
referees: []
superseded_by:
tags: [round35, dicke, phantom-cluster, jump-law]
lean:
statement_sha: 555f7f14e94cce72
---

## Statement

In the setting of [[S3970]], let $P\subsetneq T''\subseteq H$ be global phantom clusters with $A_{T''}\ne\emptyset$, and put $S:=T''\setminus P$. Then $S$ is a local phantom subcluster on $A_{T''}$, $|S|\ge2$, and $\rho_S(A_{T''})\le|S|-1$. If all $c_l\in\mathbb Q(i)^\times$, then $|S_{\max}|$ is even.

## Description

The jump law of [[S3161]](2a), true as sealed. The route derives it with "Consequently" from the rank-one case and cites S2622(3) on $A_{T''}$, which is about a phantom cluster on its own flat, while $S$ need only vanish on the smaller flat $A_{T''}$. The note replaces this by [[S3971]](2) and parity at one point (referee R17). No dependent uses this card; it is kept because the statement is in the title of S3161.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 2.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of the second sentence of S3161(2a).
