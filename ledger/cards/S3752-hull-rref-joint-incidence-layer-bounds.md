---
id: S3752
aliases: [S3752]
kind: lemma
title: Hull RREF information-set joint incidence law and two free-cone-free layer bounds
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S2821, S3751]
assumes: []
concludes: []
related: [S3482, S3141, S3142, S3242, S3751]
proofs: [attacks/round35-repair/succ-10-12-note.md, attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [dicke-state, layer-hull-compression, rref-information-set, incidence-bound, successor]
lean:
statement_sha: 7e1042c939788a66
---

## Statement

In the setting of `S3751`, let $d=\dim A^{(k)}$, let $P\subseteq V$ with $|P|=d$ be such that $\mathrm{proj}_P:\widetilde A\to\mathbb F_2^P$ is an affine bijection, let $D_j(d)=\sum_{i=0}^j\binom di$, and for $0\le w\le k'$ put $m_w:=|\{z\in\widetilde A\cap\Lambda_{k'}:|\mathrm{supp}(z)\cap P|=w\}|$. Then:

1. $m_w\le\binom dw$ for $0\le w\le k'-1$, and
$$m_{k'-1}+k'\,m_{k'}=\sum_{S\in\binom P{k'-1}}|\mathrm{Ext}(S)|\le s\binom d{k'-1}.$$
2. $|A\cap\Lambda_k|\le D_{k'-1}(d)-\mathbf 1_{0\in\widetilde A}+\dfrac{s-1}{k'}\dbinom d{k'-1}$.
3. $|A\cap\Lambda_k|\le D_{k-1}(d)+\dfrac{s-1}{k}\dbinom d{k-1}$.

## Description

Clause 1 and the two true outer bounds of S3141. S3141(2) sealed a chain with clause 2's right side at most clause 3's right side, which fails ($k=4$, $r_1=1$, $d=2$, $s=2$: $13/3>4$, R17). Clauses 2 and 3 are stated separately here. The substitutions at $k=3,5,7$ in S3141(3) are clause 3 at those values.

This also replaces S3482(3). That clause counted quotient words with the exponent $k'-r_1$ (subtracting the core twice) and needed a hypothesis on swap classes outside the information set. Working on $\widetilde A$ with an information set $P\subseteq V$, as S3141 does, needs neither.

Proof. Slice bounds from injectivity of $z\mapsto\mathrm{supp}(z)\cap P$. The identity in 1 is the double count of pairs $(S,z)$ with $S\subseteq P$, and S3751 bounds each term. Clause 2: add $(k'-1)m_{k'-1}\le(k'-1)\binom d{k'-1}$, divide by $k'$, add the lower slices, with $k'=1$ separately (then $0\notin\widetilde A$ by parity, S2820(2)). Clause 3: clause 2 if $r_1=0$; S2820(3) directly if $r_1\ge1$.

Use. Re-point target for S3142, S3144, S3145, S3146, S3542 in place of S3141. R17 checked that S3144, S3145 need only these outer bounds.

## Evidence

- Proof: `attacks/round35-repair/succ-10-12-note.md`, section 2.
- Route: `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md`, Theorem 2.1(1)-(2). Checked by `attacks/round35-repair/referee-R17.md`, notes on S3141.

## History

- 2026-10-30 created in round 35 by agent succ-10-12 as successor of S3482 (clause 3) and carrier of the true clauses of S3141.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Correct. Injectivity on $P$ gives the slices, the incidence count gives clause 1, the convex combination gives clause 2 ($k'=1$ by parity), clause 3 splits on $r_1$. |
