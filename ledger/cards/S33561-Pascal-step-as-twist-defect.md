---
id: S33561
aliases: [S33561]
kind: theorem
title: exact Pascal step at every layer - chi(D^(m+1)_k) - chi(D^m_k) = min over decompositions U of D^m_k of excess(U) + twist defect(U)
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33560]
assumes: []
concludes: []
related: [S0408, S33292, S33421, S33298, S33281]
proofs: [attacks/round52-first-rungs/31-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/36-referee-31.md]
superseded_by:
tags: [Dicke, growth-law, slice-and-lift, third-layer]
lean:
statement_sha: c1eca886a117f58b
---

## Statement

Let $1\le k\le m$, $\delta_{m,j}=\sum_{|x|=j}|x\rangle$ and $f_k(m)=\chi(D^m_k)$. For a family $U=(u_j,c_j)_{j\le r}$ of stabilizer states and scalars with $\sum_jc_ju_j=\delta_{m,k}$ put $\mathrm{ex}(U)=r-f_k(m)$ and $\tau(U)=\min\chi\big(\delta_{m,k-1}-\sum_jc_j\mu_jP_ju_j\big)$, the minimum over $\mu_j\in\{0,\pm1,\pm i\}$ and Pauli operators $P_j$. Then $f_k(m+1)-f_k(m)=\min_U\big(\mathrm{ex}(U)+\tau(U)\big)$.

## Description

[[S33560]] applied to $\delta_{m+1,k}=|0\rangle\delta_{m,k}+|1\rangle\delta_{m,k-1}$. The minimum is attained with odd-supported $u_j$ and odd X-parts when $k$ is odd (apply $\Pi_{\rm odd}$ to an optimal decomposition first). Readings, each one line:
- $\tau\le f_{k-1}(m)$, so the Pascal defect of [[S0408]] is $\max_U(f_{k-1}(m)-\tau(U)-\mathrm{ex}(U))$.
- At $k=3$, the increment law IL3 ([[S33292]]) is equivalent to twist rigidity: $\mathrm{ex}(U)+\tau(U)\ge\epsilon f_2(m)$ for all $U$ and large $m$. The form with $\epsilon m$ in place of $\epsilon f_2(m)$ already gives $\chi(D^n_3)\ge\frac\epsilon2n^2-O(n)$, hence $\chi(T^{\otimes m})=\Omega(m^2)$ by [[S0302]].
- Since the Pascal bound gives $f_3(n)\le f_3(6)+\sum_{m=6}^{n-1}f_2(m)$, the integrated law IIL3 ([[S33421]]) holds iff the Pascal recursion is optimal up to a constant factor at layer 3.
- A linear third layer, $f_3(n)\le\Lambda n$, gives for at least half of the $m\le N$ a decomposition of $\delta_{m,3}$ with excess $\le2\Lambda$ that a per-term Pauli twist turns into $\delta_{m,2}$ up to $2\Lambda$ terms.
Each twist $P_j$ is a local unitary, so it preserves every local-unitary invariant of every term; a proof of twist rigidity must use the translations $\alpha_j$ of the supports.

## Evidence

`attacks/round52-first-rungs/31-quadratic-third-layer.md`, Section 1.1 (Corollary A1 and readings).

## History

- 2026-11-22 created in round 52 by line 31.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/36-referee-31.md (fixes listed there).
