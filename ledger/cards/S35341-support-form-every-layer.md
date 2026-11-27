---
id: S35341
aliases: [S35341]
kind: theorem
title: support form at every layer - S_k(K) <= N_k(K) <= S_k(2K), N_k^+(K) <= T_k(2K), and T_k(K) <= S_k(2K) for k <= 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35340, S34132]
assumes: []
concludes: []
related: [S34739, S35211, S34554]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, support-rank, sieve, mod-4, ladder]
lean:
statement_sha: e1399cc3689cfd95
---

## Statement

With the functions of [[S35340]], for all $k\ge0$ and $K\ge1$: $S_k(K)\le N_k(K)\le S_k(2K)$ and $N_k(K)\le N^+_k(K)\le T_k(2K)$; and for $k\le3$, $T_k(K)\le S_k(2K)$. In particular PG$(\beta)$ of [[S34739]] holds iff PG$_3(\beta)$ holds (constants change by a factor at most $2^\beta$), and [[S35211]] holds iff every $g$ supported on $\Lambda_3$ satisfies $\chi(g)\ge c\,|\mathrm{supp}\,g|^{1/\beta}$ for some $\beta<\frac32$ and $c>0$.

## Description

Sieve: on the parity class $P^{(k)}$ of $k$, $\mathbf 1_{M^{(k)}}=\frac12(1+i^{-k}i^{|x|})$, so for $s$ supported in $P^{(k)}$, $s\mathbf 1_{M^{(k)}}=\frac12(s+i^{-k}S^{\otimes n}s)$ ($k\equiv3$: $\frac12(s+iS^{\otimes n}s)$; $k\equiv2$: $\frac12(s-S^{\otimes n}s)$; $k\equiv1$: $\frac12(s-iS^{\otimes n}s)$; $k\equiv0$: $\frac12(s+S^{\otimes n}s)$). Projecting each term with the Pauli projector $\frac12(1+(-1)^kZ^{\otimes n})$ and applying the sieve turns a $K$-term $f$ into $f\mathbf 1_{M^{(k)}}$, a combination of $\le2K$ stabilizer states equal to $f$ on $\Lambda_k$; if $f$ vanishes on $E^{(k)}$ it is supported on $\Lambda_k$, if only on $E^{(k)}_+$ it is supported in $\Lambda_{\le k}$. Conversely a $\Lambda_k$-supported vector vanishes on $E^{(k)}$. For $k\le3$ no weight $\equiv k\ (4)$ lies below $k$, which gives $T_k\le S_k(2K)$. For $k\ge4$ the comparison of $T_k$ with $S_k$ is open: stabilizer phases see only $|x|\bmod4$ ([[S34132]]). The factor $2$ is sharp at $k=1$: $N_1(K)=4K$ ([[S35346]]). This is (N1)+(N2) of round 52 line 68 at every layer.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.2 (Theorem 1.1, Corollary 1.2).

## History

- 2026-11-22 created in round 53 by line 04 (the coordinator's support form, verified at every $k\bmod4$).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
