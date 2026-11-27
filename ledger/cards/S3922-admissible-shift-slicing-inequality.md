---
id: S3922
aliases: [S3922]
kind: theorem
title: Layer-slicing inequality for an admissible shift at the dimension cutoff T_flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3621, S3920, S3921]
assumes: []
concludes: []
related: [S3080, S2643, S2669, S3624]
proofs: [attacks/round35-repair/W2-H-note.md#sec-1]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [shifted-cutoff, layer-slicing, closure, successor]
lean:
statement_sha: c795e00c07deff67
---

## Statement

In the setting of S3920 with $T_*\ge T^\flat(k,e_{\mathrm{cut}})$, let $d$ be an admissible shift. Then $\Lambda_k\subseteq\mathrm{cl}_k\big(U_{\le T_*}\cup\mathcal E(d)\big)$ and
$$\binom nk\le|L|\,D_k(T_*)+h_{\mathcal E(d)}(k),$$
with $D_k$ as in S0041 and $h$ the Hilbert function of a subset of $\mathbb F_2^n$ (S0047).

## Description

Successor of S3080(3), the corrected form of route 40 Theorem 1.1(3). Admissible shifts exist by S3921(1).

What was wrong with S3080(3). Its $T_*(e_{\mathrm{cut}})$ is a hull parameter and $L$ is the whole index set. With pairwise disjoint pieces the hull parameter is $0$, and the inequality fails: CE-A of `attacks/round35-repair/referee-R15.md`, and $k=5$, $n=10$, $252\le221$ of `attacks/round35-repair/referee-R14.md`. Its $D_k$ sums to $k-1$, which is not what closure pays.

What changed. $L$ is the set of low pieces at the dimension cutoff $T_*$, and $D_k$ is that of S0041, with $h_F(k)=D_k(\dim F)$. For large $n$, $T^\flat$ is a constant. The carry-degree clauses are dropped: S2668(2) stops at depth 2, the display $2^{e_{\mathrm{cut}}}\cdot2+e_{\mathrm{cut}}+2=e_{\mathrm{cut}}+4$ is false at $e_{\mathrm{cut}}=1,2$, and closure does not use a carry degree.

Proof. The web $\sum_{l\in H}\tilde c_l\tau_l\mathbf 1_{A_l}$ has depth $\le e_{\mathrm{cut}}+2$ on flats of dimension $>T^\flat$, and equals $\mathbf 1_{\Lambda_k}$ off $U_{\le T_*}\cup\mathcal E(d)$. Apply S3621 with $a=a_\#$.

Caution. $\mathcal E(d)$ is a subset of $\mathbb F_2^n$ and includes off-layer points. A cover of it must too. S3931 is the sharper form.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 1.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3080(3).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. All S3621 hypotheses hold: $a_\#$ bound, per-piece dimension at depth $\le e_{\mathrm{cut}}+2$, equality off $E$. Case $\Lambda_k\subseteq E$ and the closure clause are one line each. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
