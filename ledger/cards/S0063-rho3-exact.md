---
id: S0063
aliases: [S0063]
kind: theorem
title: rho_3 = 225/8, F(D^n_3) = (225/8) C(n,3)^(-1) for n >= 10
status: refereed
date: 2026-09-28
round: attacks/round23-capture
uses: [S0004, S0040]
proofs: [attacks/round23-capture/14-rho3.md]
referees: [attacks/round23-capture/REPORT.md]
tags: [Dicke, fidelity, exact-values]
statement_sha: c97b170b6371e608
---

## Statement

$\rho(\Lambda_3)=\max_s|\langle s|\mathbf 1_{\Lambda_3}\rangle|^2/\|s\|^2$ over stabilizer states equals $225/8$ for every $n\ge10$, attained uniquely by odd-weight subcubes of 10-sets with constant phase. Hence $F(D^n_3)=\frac{225}8\binom n3^{-1}$ for $n\ge10$.

## Description

Reduces to $f(r)$, the maximum number of weight-3 words in a binary code of dimension $\le r$, via a deletion lemma $N\le f(r-1)r/(r-3)$ and $f(r)=\binom r3$ for $r\ge6$. Coordinator verified everything except the deletion lemma (not re-derived); listed as proved and refereed in the round-23 net result. Replaces the $n\le8$ computer claim in the Dicke draft's thm:fidelity; candidate prop:rho3. Byproduct: route 02's $16/15$ example refutes $\mathrm{cap}_M\le MF$ at $k=3$. Conjecture: $\rho_5=\binom{17}5^22^{-16}\approx584.3$.

## Evidence

`attacks/round23-capture/REPORT.md` (Route 14).

## History

- 2026-10-02 card created (backfill of round 23).
