---
id: S3955
aliases: [S3955]
kind: lemma
title: A subset of the layer with matching number nu has size at most k nu D_{k-1} of its hull dimension
status: proved
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2420]
assumes: []
concludes: []
related: [S3123, S3124, S2844]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-41]
referees: []
superseded_by:
tags: [round35, dicke, matching-number, layer-drop]
lean:
statement_sha: d78388944e9d282c
---

## Statement

Let $E \subseteq \Lambda_k$ be non-empty, let $d := \dim \mathrm{aff}_{\mathbb{F}_2}(E)$, and let $\nu(E)$ be the maximum number of pairwise disjoint sets in $\{\mathrm{supp}(x) : x \in E\}$. Then
$$h_E(k) \le |E| \le k\, \nu(E)\, D_{k-1}(d).$$

## Description

S3123(1), which is correct on both branches; S3123 is deprecated because of the index set in its clause (2), see S3956. No cell is needed, so it is stated for any subset of the layer. The union of a maximum matching has $k\nu(E)$ coordinates and meets every support. Pinning one coordinate to 1 inside $\mathrm{aff}(E)$ and deleting it gives a flat section of $\Lambda_{k-1}$ of dimension at most $d$, and S2420(1) bounds it. S3124(1) rests on this card.

## Evidence

Route 42 Theorem 4.1(1). Referee: `attacks/round35-repair/referee-R16.md`, S3123.

## History

- 2026-10-30 created in round 35 by agent W2-I from clause (1) of S3123.
