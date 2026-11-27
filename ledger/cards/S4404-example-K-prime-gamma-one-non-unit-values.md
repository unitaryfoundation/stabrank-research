---
id: S4404
aliases: [S4404]
kind: theorem
title: Example K-prime - a depth-8 chain vector with gamma = 1 and values in {0,1,2} has a lift in V through the all-ones functional on one ancilla
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0662, S1541, S1680, S4402]
assumes: []
concludes: []
related: [S3733, S3732, S2283, S1546]
proofs: [attacks/round38-prove/P09-note.md]
referees: [attacks/round38-prove/referee-Q17.md]
superseded_by:
tags: [chain, lossless-lifts, counterexample, round38]
lean:
statement_sha: b987b6bf27375036
---

## Statement

Let $V$ be the span of the chain of [[S4402]] with $L=3$, and let $c=\mathbf 1_{\ell=0}+\sum_{a=1,2}\big(2\cdot\mathbf 1_{H^2_a\times2}+\mathbf 1_{H^3_a\times3}+2\cdot\mathbf 1_{N^3_a\times3}\big)$. Then $c\in V$, $e^{\min}(V,c)=8$, $\gamma=1$, and $\tilde t=\mathbf 1_{\ell=0}\otimes\delta_0+\sum_a\big(\mathbf 1_{H^2_a\times2}\otimes(1,1)+\mathbf 1_{H^3_a\times3}\otimes\delta_1+\mathbf 1_{N^3_a\times3}\otimes(1,1)\big)$ is a lift of $c$ in $V$ ([[S1680]]) through $\varphi=(1,1)$. In particular $c(x)=2$ for some $x$.

## Description

The slices are those of [[S4402]]; only the coordinates change. It shows that $\gamma=1$ at $\varphi=\mathbf 1_k$ does not force unit values, so the clause $c(x)\in\{0\}\cup\mu_4$ of [[S3732]] fails even at the all-ones functional, and that the bound of [[S3733]] cannot come from [[S0921]]. The block $(h^3_a,n^3_a)=(1,2)$ is generic: a lift in $V$ can carry a non-degenerate block when (S) fails, which [[S4403]] excludes under (S) at $\delta=2$. Here $\chi(c)\le7$.

## Evidence

`attacks/round38-prove/P09-note.md`, section S4404.

## History

- 2026-10-31 created in round 38 by agent P09.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q17.md`): Correct. Slice 0, slice 1 and $\frac12(c\pm b_1)$ recomputed on every atom; values are $0/1$ and match the sealed $\tilde t$; valuations give depth $8$ by S1541(1). |
- 2026-10-31 Partial result on S3733, attacks/round38-prove/P09-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
