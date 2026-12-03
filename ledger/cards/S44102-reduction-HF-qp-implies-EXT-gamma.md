---
id: S44102
aliases: [S44102]
kind: theorem
title: reduction - Conjecture HF_qp (S44101, quasi-polynomial well-conditioned stabilizer frames) gives log2 S_opt(k) <= 2A log2^a(2k), hence EXT_gamma (S39565) for every gamma in (0, 1/2)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-product-frames
uses: [S0001, S2301]
assumes: [S44101]
concludes: [S39565]
related: [S43743, S43742, S41811, S44100]
proofs: [attacks/auto-S43742-product-frames/README.md#02-hf-qp]
referees: [attacks/auto-S43742-product-frames/referees.md#04-referee-s44102]
superseded_by:
tags: [reduction, extent, rank-extent, conditioning, NORM-BASED]
lean:
statement_sha: b76902470d5509f4
---

## Statement

If Conjecture HF_qp ([[S44101]]) holds with constants $A$ and $a$, then $\log_2\mathcal S_{\rm opt}(k)\le2A\log_2^a(2k)$ for every $k\ge1$, where $\mathcal S_{\rm opt}$ is the optimal rank-extent function of [[S39565]]. Hence for every $\gamma\in(0,\frac12)$ there is $C_\gamma$ with $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$ for all $k\ge1$, so S39565 holds.

## Description

Proof (`README.md#02-hf-qp`), as in [[S43743]]. A vector $v\ne0$ with $\chi(v)\le k$ lies in the span of $t\le k$ stabilizer states, and HF_qp gives a frame $U$ with $v=\sum_ub_uu$. Then $\|v\|^2\ge\lambda_{\min}(G(U))\|b\|_2^2$ and $\xi(v)\le\|b\|_1^2\le|U|\,\|b\|_2^2$ ([[S2301]] for $\xi$), so $\xi(v)\le2^{2A\log_2^a(2k)}\|v\|^2$. A power of $\log k$ is $O(k^\gamma)$ for every $\gamma>0$. NORM-BASED.

With [[S41811]] it gives the goal [[S41800]].

## Evidence

`attacks/auto-S43742-product-frames/README.md#02-hf-qp`.

## History

- 2026-12-03 created by agent E (claim S43742, pull request 130), status proved.
- 2026-12-03 refereed by a fresh-context referee (`referees.md#04-referee-s44102`): Correct, no required fixes. Both optional remarks applied to the proof: the extent property is now stated with its source (S2300), and $A'=\max(1,\log_2A+C)$ in the side remark. Status refereed.
