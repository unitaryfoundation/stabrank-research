---
id: S4413
aliases: [S4413]
kind: proposition
title: a 0/1 lift whose affine pullback is a rank-attaining loopy cluster hypergraph without mixed footprints has coefficient depth at most 2 log2 M
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S2508, S4412]
assumes: []
concludes: []
related: [S3538, S4411, S1322, S0925]
proofs: [attacks/round38-prove/P10-note.md]
referees: [attacks/round38-prove/referee-Q19.md]
superseded_by:
tags: [lossless-lifts, logarithmic-depth-bound, rank-attainment, round38]
lean:
statement_sha: 00cce727da40fd8b
---

## Statement

Let $\tilde t=\sum_{l=1}^M\gamma_l\tilde s_l\in\{0,1\}^{2^{n+k}}$ with stabilizer states $\tilde s_l$, let $y:\mathbb F_2^n\to\mathbb F_2^k$ be affine, $\iota(x)=(x,y(x))$, $s''_l=\tilde s_l\circ\iota$ and $t^{(0)}=\tilde t\circ\iota$. Suppose every $s''_l\ne0$, the states $s''_l$ form a loopy cluster bridge hypergraph (`S2508`) for which $t^{(0)}=\sum_l\gamma_ls''_l$ satisfies the hypothesis (NM) of `S4412`, and $\chi(t^{(0)})=M$. Then $\max_l(-v_\varpi(\gamma_l))\le2\log_2M$.

## Description

The part of [[S3538]] that can be proved now. The composition of a stabilizer state with an affine injection is a stabilizer state or $0$, $t^{(0)}$ is $0/1$, and [[S4412]](3) applies to it. In the setting of [[S3538]], $e_l=-v_\varpi(2^{d_0}\gamma_l)\le-v_\varpi(\gamma_l)$, so $E_{\max}\le2\log_2M$ under these hypotheses. Rank attainment of the pullback and the block structure replace [[S3538]](3); [[S3538]] stays open.

## Evidence

`attacks/round38-prove/P10-note.md`, section S4413. Needs a referee.

## History

- 2026-10-31 created in round 38 by agent P10.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q19.md`): Minor. Immediate from S4412(3) with coefficients $\gamma_l$. The sealed text cites S2508 without S4412's reading; repair in one line: cells inside $N_p$ have at most two pieces, as in S4412. |
- 2026-10-31 Created in round 38 as a partial result on S3538: log depth when the pullback is a rank-attaining hypergraph; see attacks/round38-prove/P10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
