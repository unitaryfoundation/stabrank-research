---
id: S37421
aliases: [S37421]
kind: theorem
title: second-layer milestone with every eps below 1/7 - gamma(m,m) at least m^(1+eps) and chi(D^n_2) at least n^(1+eps), by linear ball growth from the single-centre gap law, without Theorem M
status: proved
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37420, S36780, S36660, S35821, S36372, S0030, S0320, S37021]
assumes: []
concludes: []
related: [S1125, S37303, S37025, S37023, S37024, S37301, S37302]
proofs: [attacks/round56-milestone/05-referee-02a.md]
referees: []
superseded_by:
tags: [W-state, product, Dicke, lower-bound, polynomial, milestone, frame, NORM-BASED, second-layer]
lean:
statement_sha: 29a99db3693edc55
---

## Statement

For every $0<\epsilon<\frac17$ there is $m_0$ such that $\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ for all $m\ge m_0$, and there is $n_0$ such that $\chi(D^n_2)\ge n^{1+\epsilon}$ for all $n\ge n_0$.

## Description

The statement of the milestone S1125 with exponent $\frac17$ (S37303 gives $\beta/(2+3\beta)\approx0.0718$, $\beta=1/\log_244$). Proof: Lemma G$'$ (in the proof file): by S37420 at a term $u$ with block projection $p$, for $H=H_K$ and every $j$ with $j(jH+1)\le p-2$, the ball $B(u,jH)$ gains a new term in each step of $H$, so it holds $j$ terms besides $u$ with $\sum(\delta+1)\le j(jH+1)\le p-2$, and the cluster Pauli S36780(d) fixes them and $u$. The descent of S37021 (fresh optimal decompositions of $W_{a_i}\otimes W_{b_i}$, block reach S36372 giving a top term with $p_i\ge\frac{m^2}{16K}-\frac12$, the R5 move S35821, at least $m/4$ stages) with $j=\lfloor\sqrt{(p-2)/(H+1)}\rfloor$ gives $K\ge\frac m4\sqrt{(\pi-2)/(H+1)}$; if $K<m^{1+\epsilon}$ then $\pi\approx m^{1-\epsilon}$, $H\le m^{(1+\epsilon)/2+o(1)}$, so $K\ge m^{1+(1-3\epsilon)/4-o(1)}$, a contradiction for $\epsilon<\frac17$. Transfer to $D^n_2$ by $\frac12(I-Z_{B_1})$ (S0320) and monotonicity. Needs neither Theorem M (S37023) nor the reduction S37025. The remaining loss is the UC threshold $\Lambda(K)=K^{1/2+o(1)}$; a polylogarithmic threshold would give every $\epsilon<\frac13$ by the same count (open). NORM-BASED through S37420 (Lemma Q, S2303(2)). Needs an independent referee; novelty against the literature not checked (no web).

## Evidence

`attacks/round56-milestone/05-referee-02a.md`, Section 1.7 (Lemma G$'$ and Theorem E).

## History

- 2026-11-23 created in round 56 by referee A of line 02 (file 05).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
