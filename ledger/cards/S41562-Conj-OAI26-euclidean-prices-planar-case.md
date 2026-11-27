---
id: S41562
aliases: [S41562]
kind: conjecture
title: OAI26 Euclidean prices, planar case - a spectral point whose spectral distances are the Euclidean distances divided by the half-perimeter of the hull
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561]
related: [S41563, S41564, S41565]
proofs: []
referees: []
superseded_by:
tags: [asymptotic-spectrum, tensor, literature, unverified, OAI26, round64]
lean:
statement_sha: 4f3c760b5d856edc
---

## Statement

For every finite noncollinear set $J\subset\mathbb R^2$ there is a spectral point $\phi$ on the party set $J$ ([[S41561]]) with $W(J)\,d_\phi(a,b)=\|a-b\|_2$ for all $a,b\in J$, where $W(J)$ is half the perimeter of the convex hull of $J$.

## Description

A claimed theorem, carded as open because nobody here has seen a proof. Source: "OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, preprint, November 24, 2026", Theorem 1.1(1),(2), as quoted in the box on page 4 of Liu and Zhou (`hexagon:2611.01073v1`). The manuscript is not in this repository, and a web search on 2026-11-26 did not find it. The Statement is a transcription of the quotation, not of the source.

Together with [[S41563]] and [[S41564]] it gives the strict-gap point [[S41565]] ([[S41566]]), hence $c_T>0$ ([[S41569]]) and the goal.

What can be said without the source. For three points the distances form a star metric with $d(A,B)+d(B,C)+d(C,A)=2$, and the quantum functionals of Christandl, Vrana and Zuiddam with weights on single parties realise every such metric ($d(a,b)=\theta_a+\theta_b$). So the case $|J|=3$ is known. For four points in general position the Euclidean metric is not a tree metric, and I know no construction.

## Evidence

Liu and Zhou, `hexagon:2611.01073v1` (file `2611.01073v1.pdf` in the repository root), page 4. Consistency checks: `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 4.

## History

- 2026-11-26 created from the quotation in Liu–Zhou. To settle: obtain the OpenAI manuscript and referee Theorem 1.1.
