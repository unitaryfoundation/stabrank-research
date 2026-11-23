---
id: S37385
aliases: [S37385]
kind: theorem
title: second layer at least n^(6/5 - o(1)) - gamma(m,m) >= m^(6/5) 2^(-O(sqrt log m)) and chi(D^n_2) >= n^(6/5) 2^(-O(sqrt log n)); S1125 holds for every eps < 1/5
status: refereed
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37384, S36372, S35821, S36820, S0030, S0320]
assumes: []
concludes: []
related: [S1125, S37303, S37025, S37021, S37300, S37382]
proofs: [attacks/round56-milestone/04-many-centres.md]
referees: [attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md]
superseded_by:
tags: [W-state, product, Dicke, lower-bound, polynomial, NORM-BASED, second-layer]
lean:
statement_sha: b55bf93cdeb75615
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $D^n_2$ the Dicke state of weight 2 on $n$ qubits. Then $\gamma(m,m)\ge m^{6/5}\,2^{-O(\sqrt{\log m})}$ and $\chi(D^n_2)\ge n^{6/5}\,2^{-O(\sqrt{\log n})}$. In particular for every $\epsilon<\frac15$, $\chi(D^n_2)\ge n^{1+\epsilon}$ for all large $n$, and for every fixed $k\ge2$, $\chi(D^n_k)\ge n^{6/5-o(1)}$.

## Description

Proves the milestone S1125 with exponent $\frac15$ instead of line 02's $0.0718$ (S37303). Descent on $W_{a}\otimes W_m$, $a=m,m-2,\dots\ge m/2$, with a fresh optimal (hence zero-sum free) decomposition at each stage: block reach (S36372) gives a term with $\dim\pi_{B_1}(A_u)\ge m^2/(4K)-1$, S37384 gives one block Pauli fixing $k+1\approx m^2/(8K\Lambda(K)\ln m)$ terms, and the R5 move (S35821) removes them with two coordinates. Over $\lfloor m/4\rfloor$ stages $K\ge\frac m5\cdot\frac{m^2}{K\Lambda(K)}2^{-O(\sqrt{\log m})}$, i.e. $K^2\Lambda(K)\gtrsim m^3$, and $\Lambda(K)=K^{1/2+o(1)}$ (S36820) gives $K\ge m^{6/5-o(1)}$. Transfer to $D^n_2$ by $\frac12(I-Z_{B_1})$ and monotonicity (round 55), to layer $k$ by restricting qubits to $|1\rangle$. Independent of S37020, S37023, S37025 (no ratio-6 closure, no Theorem M). Depends on S37300 (Lemma F, line 02, unrefereed when written) through S37382. NORM-BASED through Lemma Q (S36820) and S2303(2). Vacuous at computable sizes, like every bound through $\Lambda$. The exponent is limited by the UC threshold: a Lemma Q with threshold $N^{\lambda+o(1)}$ would give $m^{3/(2+\lambda)-o(1)}$, up to $m^{3/2}$.

## Evidence

`attacks/round56-milestone/04-many-centres.md`, Section 1.6 (Theorem E) and Section 2.

## History

- 2026-11-23 created in round 56 by line 04 (many centres).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md (fixes listed there).
