---
id: S41563
aliases: [S41563]
kind: conjecture
title: OAI26 exact extension - a spectral point extends by one party whose weighted distances to the old parties equal the best exponent of the point on weighted formats
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561]
related: [S41562, S41564, S41565]
proofs: []
referees: []
superseded_by:
tags: [asymptotic-spectrum, tensor, literature, unverified, OAI26, round64]
lean:
statement_sha: 523ac39b31f0018f
---

## Statement

Let $\phi$ be a spectral point on a finite party set $J$ ([[S41561]]) and let $w_i\in\mathbb Z_{\ge0}$ for $i\in J$. Then there are a new party $p\notin J$ and a spectral point $\phi'$ on $J\cup\{p\}$ such that $\phi'(U)=\phi(U)$ for every tensor $U$ on $J$, read on $J\cup\{p\}$ with a one-dimensional factor at $p$, and
$$\sum_{i\in J}w_i\,d_{\phi'}(p,i)=\sup\Big\{\frac{\log_2\phi(U)}h:\ h\in\mathbb Z_{\ge1},\ 0\ne U\in\bigotimes_{i\in J}\mathbb C^{2^{hw_i}}\Big\}.$$

## Description

A claimed theorem, carded as open because nobody here has seen a proof. Source: "OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, preprint, November 24, 2026", Theorem 3.1(2), as quoted on page 4 of Liu and Zhou (`hexagon:2611.01073v1`). The Statement transcribes the quotation.

Sanity checks. With one nonzero weight the supremum is $0$ and $p$ is a copy of that party. With $w_a=w_b=1$ and the rest $0$ the supremum is $d_\phi(a,b)$ (a level-$2^h$ EPR pair is maximal among two-party tensors of that format), so $p$ lies on a geodesic from $a$ to $b$. With three unit weights and $\phi$ the uniform three-party quantum functional the supremum is $1$ and $p$ is the hub of the star metric. All three are consistent with known points.

Used in [[S41566]] with weights $(1,1,1,0)$ on $\{A,B,C,M\}$.

## Evidence

Liu and Zhou, `hexagon:2611.01073v1`, page 4. Checks: `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 4.

## History

- 2026-11-26 created from the quotation in Liu–Zhou. To settle: obtain the OpenAI manuscript and referee Theorem 3.1.
