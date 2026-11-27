---
id: S33833
aliases: [S33833]
kind: theorem
title: weighted Schur test with exact overlaps for optimal W decompositions - one weighted row condition bounds the l2 mass and every single coefficient; all-high optimal decompositions have partners with joint direction space below 2 log2(m-1)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33530, S33531]
assumes: []
concludes: []
related: [S33532, S33537, S33834]
proofs: [attacks/round52-first-rungs/40-coefficient-bound-W.md]
referees: [attacks/round52-first-rungs/45-referee-40.md]
superseded_by:
tags: [W-state, stability, NORM-BASED, gram]
lean:
statement_sha: 561e72b06e04a3f0
---

## Statement

Let $S$ be a set of $\lceil m/2\rceil$ stabilizer states with $W_m\in\operatorname{span}S$ ($m\ge2$) and $\hat W=\sum_t\hat c_t\hat t$ its representation by normalized states. For $t\ne t'$ with $\langle t,t'\rangle\ne0$ let $k_{tt'}=\dim(V_t+V_{t'})$, $V_t$ the direction space of the support of $t$, and let $P(t)$ be the set of such $t'$. If there are $w_t>0$ and $\alpha<1$ with $\sum_{t'\in P(t)}2^{-k_{tt'}/2}w_{t'}\le\alpha w_t$ for every $t$, then $\sum_t|\hat c_t|^2\le(1-\alpha)^{-1}$, and for every $t$, $|\hat c_t|\le(1-\alpha)^{-1}w_t\max_s|\langle\hat s,\hat W\rangle|/w_s$. Moreover, if every term has support dimension $\ge D\ge7$, then some $t,t'$ with $\langle t,t'\rangle\ne0$ have $k_{tt'}<2\log_2(m-1)$.

## Description

Theorem 4 and Corollary 5 of the route file. By [[S33530]] the normalized overlap of non-orthogonal terms is exactly $2^{-k_{tt'}/2}$; the condition says the entrywise modulus of the off-diagonal Gram part has Perron root $\le\alpha$ (Collatz–Wielandt), which gives the $\ell^2$ bound; the coefficientwise bound comes from $G\hat c=b$ at the term maximizing $|\hat c_t|/w_t$. With $w\equiv1$ every term then has energy $|c_t|^2|A_t|\le\frac94(1-\alpha)^{-2}$ (unimodular $t$). [[S33532]] is the case $w\equiv1$ with the worst case $k\ge\max(d,d')$; $w_t=2^{d_t/2}$ turns the condition into $\sum_{t'\in P(t)}|A_t\cap A_{t'}|^{1/2}\le\alpha|A_t|$, which tolerates hubs whose partners meet them in small subflats. The last sentence: otherwise rows sum to $\le\frac12$ and [[S33531]](i) fails; for $D<2\log_2(m-1)$ it says that all-high optimal decompositions contain partners sharing subflats of dimension $>2D-2\log_2(m-1)$. Counterexamples to [[S33537]] at $K=0$ violate the condition for every weight vector with $\alpha=1-1/C$.

## Evidence

`attacks/round52-first-rungs/40-coefficient-bound-W.md`, Section 1.3.

## History

- 2026-11-22 created in round 52 (wave 4) by line 40.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/45-referee-40.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
