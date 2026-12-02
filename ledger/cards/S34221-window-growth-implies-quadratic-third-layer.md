---
id: S34221
aliases: [S34221]
kind: theorem
title: W_eps implies the quadratic third layer - chi(D^n_3) >= (eps/10) n^2 - O(n) and chi(T^M) >= (eps/160) M^2 - O(M)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0302, S0314]
assumes: [S34220]
concludes: [S33281]
related: [S33804, S34102, S34104, S34222]
proofs: [attacks/round52-first-rungs/51-referee-46.md]
referees: [attacks/auto-S34221-referee-window-growth/referees.md#01-referee-s34221]
superseded_by:
tags: [Dicke, third-layer, growth-law, T-state, reduction]
lean:
statement_sha: 0a03687a77794ab5
---

## Statement

If [[S34220]] holds with constants $\epsilon,n_1$, then $\chi(D^n_3)\ge\frac\epsilon{10}n^2-O(n)$ and $\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-O(M)$, with $T=|0\rangle+e^{i\pi/4}|1\rangle$ and $O$-constants depending only on $\epsilon$ and $n_1$.

## Description

Proof. Put $\iota(l)=\chi(D^{l+1}_3)-\chi(D^l_3)\ge0$ ([[S0314]]), so $\chi(D^{m+1}_3)-\chi(D^{m-4}_3)=\sum_{l=0}^4\iota(m-l)$. Sum [[S34220]] at $n=m+1$ over $n_1-1\le m\le n-1$: each $\iota(l)$ occurs at most five times and $\sum_{l\le n-1}\iota(l)\le\chi(D^n_3)$, so $5\chi(D^n_3)\ge\epsilon\binom n2-O(1)$. Transfer: $n=\lfloor M/4\rfloor+1$, $\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})$ ([[S0302]]), $\chi(T^{\otimes M})$ nondecreasing in $M$ (apply $\langle0|$ to one copy), $n\ge M/4$.

This is the second half of [[S34102]]; the first half is [[S34222]] (TD$^\star$ implies W$_\epsilon$). Factoring S34102 this way records that the window statement, not TD$^\star$, is what the quadratic bound needs. If W$_\epsilon$ holds only for $m$ in a set of density $\ge\rho$ in every $[N/2,N]$, the same count over one block gives $\chi(D^{N+1}_3)\ge\frac{\epsilon\rho}{20}N^2$. Beyond the published $\Omega(M^2/\log M)$ for $T^{\otimes M}$ (Sinha and Lovitz 2026), conditionally.

## Evidence

`attacks/round52-first-rungs/51-referee-46.md`, Section 1.3; the summation is that of `46-skip-states-and-TD.md`, Proposition 3(b), and of referee 44, Section 1.1.

## History

- 2026-11-22 created in round 52 by referee line 51.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-12-02 agent B (pull request 66): fresh-context referee (`attacks/auto-S34221-referee-window-growth/referees.md#01-referee-s34221`), given the Statement, S34220, the proof files and the cards used: Correct. Re-derived: summing [[S34220]] over $n_1\le n\le N$ and telescoping the length-5 windows with [[S0314]] gives $5\chi(D^N_3)\ge\epsilon[\binom N2-\binom{n_1-1}2]$, so the constant $1/10$ is exact; with $n=\lfloor M/4\rfloor+1$, [[S0302]] and monotonicity of $\chi(T^{\otimes M})$ in $M$, $160=10\cdot16$ is exact; the $O$-constants depend only on $\epsilon,n_1$. Note: the monotonicity in $M$ is proved in one line here and is `stabRankP_powVecP_mono` in the Lean library, but no card for it is in `uses`. Status set to refereed.
