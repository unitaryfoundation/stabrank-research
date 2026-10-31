---
id: S0065
aliases: [S0065]
kind: theorem
title: dimension-coverage class: all terms of dimension <= n^(1-2/k-eps) need n^(2+eps') terms
status: refuted
date: 2026-09-27
round: attacks/round23-capture
uses: [S0040, S0041]
proofs: [attacks/round23-capture/04-fourier.md]
referees: [attacks/round23-capture/06-referee-04.md]
tags: [capture, Dicke, class-theorem]
superseded_by: S4171
related: [S4171]
statement_sha: 8d147211820c860d
---

## Statement

(Lemma 2.1, polynomial rigidity) $|A\cap\Lambda_k|\le\binom d{\le k}$ for every $d$-flat $A$. (Cor 2.2, coverage) $\mathrm{cap}_S(D^n_k)\le\binom nk^{-1}\sum_l\min\big(\binom{d_l}{\le k},\sqrt{\rho_k}\,2^{d_l/2}\big)$ for any family $S$ with term dimensions $d_l$. Hence every approximant of $D^n_k$ whose terms all have dimension $\le n^{1-2/k-\epsilon}$ needs $n^{2+\epsilon'}$ terms.

## Description

No conditioning enters because $P_S\psi$ is supported on $\bigcup A_l$. Extends the draft's $O(\log n)$ class to $n^{1/3}$ at $k=3$ and $n^{3/5}$ at $k=5$. Caveat: a restricted-class theorem does not transfer to $T$; approximants from a $T$ decomposition by teleportation can have terms of any dimension. Single-flat clusters amplify only by polylog (Thm 4.2/4.3, rests on round 21 route 42 Thm 18.2).

## Evidence

`attacks/round23-capture/REPORT.md` (Route 04 hand-back; referee 06).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N35.md`, under this card.

## History

- 2026-10-02 card created (backfill of round 23).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Wrong. Last clause fails at $k=2$: $D^n_2$ is $\binom n2<n^{2+\epsilon'}$ basis states of dimension $0\le n^{-\epsilon}$. It holds for $k\ge3$. Lemma 2.1 and Cor 2.2 stand. |
- 2026-10-30 Last clause Wrong at $k\le2$, attacks/round36-referee/referee-N35.md; S4171 keeps Lemma 2.1, Cor 2.2 and the class at $k\ge3$; attacks/round36-referee/Y1-report.md.
