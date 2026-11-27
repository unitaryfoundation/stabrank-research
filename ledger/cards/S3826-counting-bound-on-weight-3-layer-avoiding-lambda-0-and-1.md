---
id: S3826
aliases: [S3826]
kind: lemma
title: Counting bound s_max (n - s_0)(n + 2 s_0 - 1) / 6 on the weight-3 layer of a flat avoiding Lambda_0 and Lambda_1
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2561, S2721, S3825]
assumes: []
concludes: []
related: [S2723, S3827, S3828]
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [Dicke, layer-3, affine-flats, successor]
lean:
statement_sha: 7fbcec1ab350ca61
---

## Statement

Let $A\subseteq\mathbb F_2^n$ be an affine flat with $A\cap(\Lambda_0\cup\Lambda_1)=\emptyset$. Then
$$|A\cap\Lambda_3|\ \le\ s_{\max}(A)\,\frac{(n-s_0(A))(n+2s_0(A)-1)}6.$$

## Description

The first link of the chain in clause 3 of the refuted [[S2723]]. The second link of that chain, from this bound to $\frac38s_{\max}(A)\binom n2$, is false: at $n=4$, $s_0=1$ the middle term is $\frac52$ and $\frac38\binom42=\frac94$. Do not chain the two. The outer bound is true by another argument: [[S3828]].

Proof: route 22 Theorem 4.1(3), the display. Use [[S3825]], $N_2^{\mathrm{odd}}(A)\le\frac{s_{\max}(A)}2(n-s_0(A))$ ([[S2721]](3)) and $N_3^{\mathrm{odd}}(A)\le\frac{s_{\max}(A)}3\binom{n-s_0(A)}2$ ([[S2561]](2) at $r=3$).

## Evidence

Route 22, Theorem 4.1(3), proof. Checked by `attacks/round35-repair/referee-R06.md`.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2723, clause 3.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Correct. S3825 with S2721(3) at $s_1=0$ and S2561(2) at $r=3$; the algebra sums exactly to $s_{\max}(n-s_0)(n+2s_0-1)/6$. |
