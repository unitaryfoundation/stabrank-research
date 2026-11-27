---
id: S3827
aliases: [S3827]
kind: lemma
title: Code-dimension bound on the weight-3 layer of a flat avoiding Lambda_0 and Lambda_1
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2561, S2721, S3825]
assumes: []
concludes: []
related: [S2723, S3826]
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round37-referee/referee-R28.md]
superseded_by:
tags: [Dicke, layer-3, affine-flats, successor]
lean:
statement_sha: f417ec968f16c021
---

## Statement

Let $A\subseteq\mathbb F_2^n$ be an affine flat with $A\cap(\Lambda_0\cup\Lambda_1)=\emptyset$. Then
$$|A\cap\Lambda_3|\ \le\ s_0(A)\,s_{\max}(A)^2\big(d_{\mathrm{code}}(A)+1\big)+s_{\max}(A)^3\left(\binom{d_{\mathrm{code}}(A)}{\le2}+\frac13\binom{d_{\mathrm{code}}(A)}2\right).$$

## Description

The code-dimension bound of clause 3 of the refuted [[S2723]], true as sealed. Proof: [[S3825]], $N_2^{\mathrm{odd}}(A)\le s_{\max}(A)^2(d_{\mathrm{code}}(A)+1)$ ([[S2721]](3) at $s_1(A)=0$), and [[S2561]](2) at $r=3$ for $N_3^{\mathrm{odd}}(A)$.

## Evidence

Route 22, Theorem 4.1(3), last sentence of the proof. Checked by `attacks/round35-repair/referee-R06.md`.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2723, clause 3.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R28.md`): Correct. S3825 identity, S2721(3) at $s_1=0$ and S2561(2) at $r=3$ sum to the bound; I rederived the $r=3$ bound by information set and packing. |
