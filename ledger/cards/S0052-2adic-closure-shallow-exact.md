---
id: S0052
aliases: [S0052]
kind: theorem
title: 2-adic closure for shallow exact decompositions (04 Thm 4.2)
status: refuted
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041, S0047]
proofs: [attacks/round24-k5/04-slack.md]
referees: [attacks/round24-k5/07-referee-04.md]
tags: [exact, Dicke, class-theorem, 2-adic]
superseded_by: S4170
related: [S4170]
statement_sha: e17167798fb4f8e9
---

## Statement

Take an exact decomposition $\mathbf 1_{\Lambda_k}=\sum_lb_l\tau_l\mathbf 1_{A_l}$ with $b_l\in\mathbb Q(i)$ in which every piece of dimension above $T$ has $\varpi$-adic valuation $\ge-e$ ($\varpi=1+i$), and suppose $T\ge\log_2N+(k/2)(e+3)$. Then $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$, so $M\ge N/D_k(T)$. Ingredient (Lemma 4.1, Ax–McEliece in $(1+i)$-adic form): a twisted Gauss sum over a $d'$-flat has $\varpi$-valuation $\ge2d'/k$; sharp, including odd valuations.

## Description

An exact-rank class theorem: shallow decompositions (bounded depth) are expensive. The route-04 sentence "counts toward $\chi(T^{\otimes m})$ for its class" is Wrong: nothing in the transfer controls depth, and Cor 4.3(c) says cheap decompositions are deep. The factor $k/2$ in the valuation (Q 4.4) comes from XOR-type separators; no loss with product/quadric separators (Props 07.2–07.3). Minimal decompositions have a unique solution, so depth is well defined (Thm 4.2, Cor 4.3).

## Evidence

`attacks/round24-k5/REPORT.md` (REFEREED route 07 on 04).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N35.md`, under this card.

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-30 round 36 flag, not chased: referees N10, N14, N15 and N06 report the sealed threshold $T\ge\log_2N+\frac k2(e+3)$ is weaker than Theorem 4.2 of its proof, and it has no exceptional set. Cards using $T_*=a_N-1+\lceil\cdot\rceil$ rest on the proof, not the sealed text.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Wrong. Proof assumes $k\ge2$; card drops it. At $k=1$, $n=13$, $T=12$, $e=13$, full-cube phases give $U=\emptyset$ and $\mathrm{cl}_1(\emptyset)=\emptyset$. Everything stands for $k\ge2$. |
- 2026-10-30 Wrong at $k=1$, attacks/round36-referee/referee-N35.md; S4170 states the proof's theorem at $k\ge2$ with the exact threshold and an exceptional set; attacks/round36-referee/Y1-report.md.
