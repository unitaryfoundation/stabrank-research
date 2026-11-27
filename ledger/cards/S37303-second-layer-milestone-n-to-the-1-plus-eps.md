---
id: S37303
aliases: [S37303]
kind: theorem
title: second-layer milestone - gamma(m,m) at least m^(1+eps) and chi(D^n_2) at least n^(1+eps) for every eps below beta/(2+3 beta), beta = 1/log2(44), so chi(D^n_2) at least n^1.07 for large n
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37302, S37025, S37023, S36780, S36660, S35821, S36372, S0030, S0320]
assumes: []
concludes: []
related: [S1125, S37024, S37021, S37301, S37304, S36823, S37106]
proofs: [attacks/round56-milestone/02-ull-adversary.md]
referees: [attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Dicke, lower-bound, polynomial, milestone, NORM-BASED, second-layer]
lean:
statement_sha: 2e4e8dfec8131a79
---

## Statement

Let $\beta=1/\log_244$ and $\epsilon_*=\beta/(2+3\beta)$ (so $\epsilon_*>0.0718$). For every $0<\epsilon<\epsilon_*$ there is $m_0$ such that $\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ for all $m\ge m_0$, and there is $n_0$ such that $\chi(D^n_2)\ge n^{1+\epsilon}$ for all $n\ge n_0$. In particular $\chi(D^n_2)\ge n^{1.07}$ for all large $n$.

## Description

This is the statement of the milestone S1125, with an explicit exponent; it raises the second-layer bound from $(\frac1{16}-o(1))n\log_6n$ (S37021) to a power. Proof: S37025(b) is the refereed implication "ULL (S37024) with constant $C$ implies the bounds for $\epsilon<\beta/(2+3\beta)$, $\beta=1/\log_2(6C+2)$"; S37302 proves the statement of S37024 with $C=7$, $A=4$, and $6C+2=44$. The descent behind S37025: fresh optimal decompositions of $W_a\otimes W_b$ at each stage, block reach (S36372) giving a top term of block projection at least $\frac{m^2}{16K}-\frac12$, Theorem M (S37023) turning ULL at every centre into $s+1>(\pi/(14784\Lambda(K)))^\beta$ nearby terms fixed by one block Pauli (S36780(d)), the R5 move (S35821), at least $m/4$ stages, and transfer to $D^n_2$ by $\frac12(I-Z_{B_1})$ and monotonicity. NORM-BASED through S37020 (Lemma Q S36820, S36660 Lemma R1, S2303(2)). The only new ingredients are the frame change S37300 and its use in S37301; everything downstream was refereed in round 55 (`attacks/round55-beyond-linear/20-referee-17.md`). Needs an independent referee of S37300-S37302 before S1125 is marked proved. Novelty against the literature not checked (no web).

## Evidence

`attacks/round56-milestone/02-ull-adversary.md`, Section 1.4 (Theorem S, with the descent written out).

## History

- 2026-11-23 created in round 56 by line 02.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
