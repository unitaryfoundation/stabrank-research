---
id: S36171
aliases: [S36171]
kind: theorem
title: the second layer has slope one (NORM-BASED) - gamma(a,b) >= a + b - O(sqrt(m log m)), so chi(W_m (x) W_m) >= 2m - o(m), chi(D^n_2) >= n - O(sqrt(n log n)) and chi(D^n_k) >= n - k - O(sqrt(n log n))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S0314, S0320, S35821, S36170]
assumes: []
concludes: []
related: [S35823, S1125, S0338, S32860, S33280, S36172, S36173]
proofs: [attacks/round54-second-layer/12-past-three-quarters.md]
referees: [attacks/round54-second-layer/14-referee-12.md, attacks/round54-second-layer/15-referee-12b.md]
superseded_by:
tags: [Dicke, second-layer, W-state, product, lower-bound, NORM-BASED]
lean:
statement_sha: 37839a4b5a417857
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ and $E_1(m)=12+48\sqrt{32\,m\log_2(64m)}$. For all integers $1\le a,b\le m$ with $\min(a,b)>E_1(m)$,
$$\gamma(a,b)\ \ge\ a+b-2E_1(m)-4 .$$
Hence $\chi(W_m\otimes W_m)\ge2m-2E_1(m)-4$; $\chi(D^n_2)\ge n-2E_1(\lceil n/2\rceil)-4$ whenever $\lfloor n/2\rfloor>E_1(\lceil n/2\rceil)$; and $\chi(D^n_k)\ge n-k-2E_1(n)-2$ whenever $2\le k\le n$ and $\lfloor(n-k+2)/2\rfloor>E_1(n)$. In particular $\liminf_n\chi(D^n_2)/n\ge1$ and $\liminf_m\chi(W_m\otimes W_m)/m\ge2$.

## Description

NORM-BASED (through [[S36170]], i.e. [[S2303]]). Improves [[S35823]] ($\frac34n$, $\frac32m$). Induction on $a+b$ with an optimal decomposition and potential $a+b-2E_1-4$. Let $a\ge b>E_1$ and $K=\gamma(a,b)<a+b\le2a$. Block reach on the larger block ($\sum_t(\dim\pi_{B_1}(A_t)+1)\ge a\lceil b/2\rceil$, from [[S0030]]) gives a term with $\dim\pi_{B_1}(A_t)>2+12\sqrt{16K\log_2(32K)}$; [[S36170]] with $J=B_1$ gives a second term sharing a Hermitian Pauli whose $X$-part has two ones in $B_1$; the R5 move [[S35821]] gives $K\ge2+\gamma(a-2,b)$. Every move hits the larger block, so the blocks shrink together down to about $(E_1,E_1)$, and the potential drops by exactly $2$ per move. The worst case behind $\frac34$ (all shared Paulis in the smaller block) is thereby excluded. Transfer: $\frac12(I-Z_{B_1})\delta_{n,2}=W\otimes W$ ([[S0320]]); layers: restrict $k-2$ qubits to $|1\rangle$ ([[S0314]]). Previously $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ ([[S32860]]) and $\chi(D^n_3)\ge\lceil n/2\rceil$ ([[S33280]]). Asymptotic only: beats $\lfloor n/2\rfloor+1$ from about $n=1.7\cdot10^7$. The method stops at slope $1$ ([[S36173]]); not a step toward [[S1125]] by itself.

## Evidence

`attacks/round54-second-layer/12-past-three-quarters.md`, Section 1.3 (Theorem 2, block reach in projected form, Corollaries 2.1 and 2.2).

## History

- 2026-11-22 created in round 54 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/14-referee-12.md, attacks/round54-second-layer/15-referee-12b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
