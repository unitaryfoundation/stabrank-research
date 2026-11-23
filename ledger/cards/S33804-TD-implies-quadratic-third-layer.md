---
id: S33804
aliases: [S33804]
kind: proposition
title: TD implies a quadratic third layer - chi(D^n_3) >= (eps/8) n^2 - O(n), hence chi(T^m) = Omega(m^2)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0302, S33801]
assumes: [S33803]
concludes: [S33281]
related: [S33292, S33421, S33802, S33805]
proofs: [attacks/round52-first-rungs/39-twist-rigidity.md]
referees: [attacks/round52-first-rungs/44-referee-39.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction, T-state]
lean:
statement_sha: af1860be63ea4023
---

## Statement

If [[S33803]] holds with constant $\epsilon$, then $\chi(D^n_3)\ge\frac\epsilon8n^2-O(n)$ and $\chi(T^{\otimes M})\ge\frac{\epsilon}{128}M^2-O(M)$; in particular [[S33281]] holds.

## Description

Dichotomy at each step. Let $T$ be optimal for $\delta_{m+1,3}$ and $\iota(m)=\chi(D^{m+1}_3)-\chi(D^m_3)$. If some Pauli of $X$-weight $\ge4$ stabilizes (with one sign) more than $\epsilon m$ terms, [[S33801]] gives $\epsilon m<\chi(D^{m+1}_3)-\chi(D^{m-3}_3)=\sum_{j=0}^3\iota(m-j)$. Otherwise $T$ is $\epsilon m$-diverse and [[S33803]] gives $\iota(m)\ge\epsilon m$. Either way $\sum_{j=0}^{3}\iota(m-j)\ge\epsilon m$ for all large $m$; summing over $m<n$ the left side is at most $4\chi(D^n_3)$, the right side $\frac\epsilon2n^2-O(n)$. Then $\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})$ ([[S0302]]) and monotonicity of $\chi(T^{\otimes M})$ in $M$.

So twist rigidity, hence the quadratic third layer, reduces to the diverse case: a proof may assume that no Pauli stabilizer of $X$-weight $\ge4$ is shared by more than $\epsilon m$ terms. The resulting bound $\Omega(M^2)$ for $T^{\otimes M}$ would be new (the best published exact bound is $\Omega(M^2/\log M)$, Sinha and Lovitz 2026). Compare [[S33802]]: boundedly many twists give the stronger IIL3.

## Evidence

`attacks/round52-first-rungs/39-twist-rigidity.md`, Section 1.4 (Proposition 1.4).

## History

- 2026-11-22 created in round 52 by line 39.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/44-referee-39.md (fixes listed there).
