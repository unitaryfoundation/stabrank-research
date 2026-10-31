---
id: S4171
aliases: [S4171]
kind: theorem
title: polynomial rigidity of flats on a layer, sharpened coverage, and the dimension-coverage class at k >= 3
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S0040, S0041, S0044]
assumes: []
concludes: []
related: [S0065, S1640, S1643, S0621]
proofs: [attacks/round23-capture/04-fourier.md, attacks/round36-referee/referee-N35.md]
referees: [attacks/round36-referee/referee-N42.md]
superseded_by:
tags: [capture, Dicke, class-theorem, successor, round36]
lean:
statement_sha: a8d63aec13d6d82c
---

## Statement

Let $0\le k\le n$, let $D^n_k$, $\Lambda_k$, $D_k$ be as in [[S0041]], and let $\rho_k=\binom nkF(D^n_k)$ with $F$ as in [[S0040]] (compare [[S0044]]).

1. (Polynomial rigidity, Lemma 2.1.) $|A\cap\Lambda_k|\le D_k(d)=\binom d{\le k}$ for every affine flat $A\subseteq\mathbb F_2^n$ of dimension $d$.

2. (Coverage, Cor 2.2.) For any family $S$ of stabilizer states on flats $A_1,\dots,A_M$ of dimensions $d_l$,
$$\|P_SD^n_k\|^2\ \le\ \binom nk^{-1}\Big|\Lambda_k\cap\bigcup_lA_l\Big|\ \le\ \binom nk^{-1}\sum_l\min\Big(\binom{d_l}{\le k},\ \sqrt{\rho_k}\,2^{d_l/2}\Big).$$

3. (Dimension-coverage class.) Let $k\ge3$, $0\le\delta<1$, $\epsilon>0$ and $\epsilon'<\min(k\epsilon,k-2)$. Then for all large $n$, every linear combination of stabilizer states at distance at most $\delta$ from $D^n_k$ whose terms all have affine dimension $\le n^{1-2/k-\epsilon}$ has at least $n^{2+\epsilon'}$ terms.

## Description

Successor of S0065, which is Wrong in `attacks/round36-referee/referee-N35.md`.

What was wrong. The last clause of S0065 had no range for $k$. At $k=2$ the $\binom n2$ states $\delta_x$, $x\in\Lambda_2$, have dimension $0\le n^{-\epsilon}$ and span $D^n_2$ exactly, so $\binom n2<n^{2+\epsilon'}$ terms suffice. At $k=1$, $W_n$ takes $n$ terms. The break is that $D_k(d)\approx d^k$ fails for $d<1$, since $D_k\ge1$.

What changed. Clause 3 has $k\ge3$ and an explicit range for $\epsilon'$: any $\epsilon'<k\epsilon$ when $\epsilon<1-2/k$, and any $\epsilon'<k-2$ otherwise, which covers the $\epsilon'<1$ of N35. Clauses 1 and 2 are unchanged, at every $k$, with two additions. Clause 2 records the first inequality, which the route proves and S1643 uses, and $\rho_k$ is defined here, so S0044 is cited.

Proof. Clause 1: choose an information set $B$ of $A$; the projection to $\mathbb F_2^B$ is a bijection on $A$ and does not raise weight, so it injects $A\cap\Lambda_k$ into the radius-$k$ ball of $\mathbb F_2^d$. Clause 2: the span lies in $L^2(\bigcup_lA_l)$, which gives the first inequality; then clause 1 on each flat, and the uniform state on $A$ gives $|A\cap\Lambda_k|^2\le2^d\rho_k$. Clause 3: an approximant with $M$ terms has capture at least $1-\delta^2$, so with $b=n^{1-2/k-\epsilon}$ we get $M\ge(1-\delta^2)\binom nk/D_k(\lfloor b\rfloor)$ (Cor 2.3). If $\epsilon<1-2/k$ then $b\ge1$, $D_k(\lfloor b\rfloor)\le(2b)^k$ and $M\ge c\,n^{2+k\epsilon}$. Otherwise $b\le1$, $D_k(\lfloor b\rfloor)\le2$ and $M\ge c\,n^k$.

No conditioning enters, because the projection onto the span is supported on $\bigcup_lA_l$. Clause 3 extends the $O(\log n)$ class to $n^{1/3}$ at $k=3$ and $n^{3/5}$ at $k=5$. Caveat, as in S0065: a restricted-class theorem does not transfer to $T$, since approximants from a $T$ decomposition by teleportation can have terms of any dimension.

Users take clause 1 or clause 2. No live card takes clause 3.

## Evidence

- `attacks/round23-capture/04-fourier.md`, Lemma 2.1, Cor 2.2, Cor 2.3.
- `attacks/round36-referee/referee-N35.md`, "Clauses that stand" and the note on S0065.

## History

- 2026-10-30 created in round 36 by agent Y1, successor of S0065.
- 2026-10-30 Successor of S0065, attacks/round36-referee/Y1-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N42.md`): Correct. Information-set injection, support bound, uniform-state bound; clause 3 follows from capture $\ge1-\delta^2$ with both ranges of $\epsilon$ and $\lfloor b\rfloor$ checked. |
