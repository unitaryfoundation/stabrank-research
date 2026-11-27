---
id: S33150
aliases: [S33150]
kind: proposition
title: optimised contraction thresholds - terms with at least 13 weight-one Z-logicals (35 of any type) give slope above 1/2; at excess o(b) at most (28/(5(l-1)) + o(1)) b codes have l weight-one Z-logicals
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0030, S32800, S33033, S33035]
related: [S32940, S33034, S32805]
proofs: [attacks/round52-first-rungs/19-referee-10.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: 4b118c3bbbf2121a
---

## Statement

Let $T$ be a decomposition of $\psi_{3,b}=W_3\otimes W_b$ into stabilizer states $s$ with $Z_Ls=-s$, and $e=|T|-\lceil b/2\rceil$. For $\ell\ge2$ let $T'_\ell$ be the set of $s\in T$ that have reduced state of rank $4$ on $L$ and at least $\ell$ coordinates $p\in R$ with $Z_p\in C_s\setminus S_s$ (notation of [[S33033]]). Put $k=\ell-1$ and $g_k(q)=\frac5{112}\bigl(1-(1-q)^k\bigr)-\frac q2$. Then:

1. If $T'_\ell=T$, then $|T|\ge(\frac12+g_k(q))\,b-\frac12$ for every $q\in(0,1)$. Moreover $\max_{0<q<1}g_k(q)>0$ if and only if $\ell\ge13$, and $\sup_qg_k(q)\to\frac5{112}$ as $\ell\to\infty$.
2. The same holds with "$Z_p$" replaced by "some single-qubit Pauli at $p$" and with $g_k(q)=\frac5{112}(1-(1-\frac q3)^k)-\frac q2$, which is positive for some $q$ if and only if $\ell\ge35$.
3. For every $q\in(0,1)$, $|T'_\ell|\le\frac{56}5\bigl(e+\frac{q(b-1)+1}2\bigr)\big/\bigl(1-(1-q)^k\bigr)$. In particular, along any sequence of such decompositions with $e=o(b)$, $|T'_\ell|\le\bigl(\frac{28}{5(\ell-1)}+o(1)\bigr)b$.

## Description

A referee observation (round 52, line 19) on Corollary D2 of line 10 ([[S33035]]). D2 (b) gives, for random $\Sigma$ of density $q$ and $r=|0^\Sigma\rangle$, the inequality $e\ge\frac5{56}(1-(1-q)^{\ell-1})|T'_\ell|-\frac{q(b-1)+1}2$. Line 10 fixes $q=\frac1{\ell-1}$ and gets the thresholds $\ell\ge19$ ($Z$-type) and $\ell\ge55$ (any type).

Optimising $q$ helps. $g_k$ is concave with $g_k(0)=0$ and $g_k'(0)=\frac{5k}{112}-\frac12$, so the method gives slope above $\frac12$ exactly when $k>11.2$, and $k>33.6$ for all types. Constants: $\max g_{12}\approx1.1\cdot10^{-4}$, at $(1-q)^{11}=\frac{14}{15}$; $\max g_{18}\approx3.9\cdot10^{-3}$ against line 10's $c_{19}\approx4.4\cdot10^{-4}$; the limit is $\frac5{112}\approx0.0446$ against $0.0282$.

Part 3 comes from rearranging and then letting $q\downarrow0$, using that $q/(1-(1-q)^k)$ decreases to $\frac1k$. With $|T_4|\ge\frac b2-11.2e$ ([[S32800]]), at excess $o(b)$ at least $(0.189-o(1))b$ codes have fewer than $19$ weight-one $Z$-logicals, against the $(0.0078-o(1))b$ of line 10. The subclass results stay far from the pure case [[S32940]]: a term with a single spread-out logical is still uncharged.

## Evidence

`attacks/round52-first-rungs/19-referee-10.md`, Section 4 ("Improvement"); the base inequality is `attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Section 2.3 (Theorem D, Lemma D1, Corollary D2), checked Correct in the same referee file.

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 19 (review of line 10); needs its own referee.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
