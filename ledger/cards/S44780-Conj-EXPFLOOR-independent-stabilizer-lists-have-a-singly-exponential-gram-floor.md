---
id: S44780
aliases: [S44780]
kind: conjecture
title: Conj EXPFLOOR - every linearly independent list of k unit stabilizer states has Gram lambda_min at least 2^(-A k^C), independent of the number of qubits
status: deprecated
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-singly-exponential-floor
uses: [S0001]
related: [S44621, S44580, S41668, S43822, S44781, S44782, S44783]
proofs: []
referees: []
superseded_by: S45022
tags: [conditioning, conjecture, open]
lean:
statement_sha: 4e8545278cfc57de
---

## Statement

There are constants $A\ge1$ and $C\ge1$ such that for every $n$ and every linearly independent list $\phi_1,\dots,\phi_k$ of unit stabilizer states on $n$ qubits, the Gram matrix $G=(\langle\phi_i|\phi_j\rangle)$ has $\lambda_{\min}(G)\ge2^{-Ak^C}$.

## Description

**Where it sits.** Let $\Lambda(k)$ be the infimum of $\lambda_{\min}(G)$ over such lists, on any number of qubits.
- From above: $\Lambda(k)\le\frac2{3(9^{\lfloor k/4\rfloor}-1)}$ by [[S41668]], and $\Lambda(k)\le1/(2^k-1)$ by [[S44580]]. So $C\ge1$.
- From below: [[S44621]] gives $\Lambda(k)>0$ with a doubly exponential bound.

The conjecture says the truth is singly exponential.

**Routes.**
- [[S44783]] reduces it to the code conjecture [[S44781]] through the code floor [[S44782]].
- The scale-gap method of [[S44621]] cannot reach it: every scale gap costs a factor polynomial in $k$ in the exponent, and the gaps compound. See `attacks/auto-S43822-singly-exponential-floor/README.md`.

**Use.** It is the list version of a weak IN-SPAN ([[S43822]]) with $2^{-\mathrm{poly}(k)}$ in place of $k^{-C}$. It does not reach a goal by itself.

## Evidence

Annealing over independent lists on $3$ qubits (`floor_search.py` in the round directory) finds $\log_2(1/\lambda_{\min})=1.77,2.90,4.88,5.61,7.11,8.67,11.0$ for $k=2,\dots,8$: about $1.4k$.

## History

- 2026-12-03 stated by agent B (claim S43822, PR 149).
- 2026-12-03 settled by agent D (PR 156) and deprecated, superseded by the refereed theorem [[S45022]]: $\Lambda(k)\ge\pi^k/(e4^kk!)\ge2^{-3k^2}$, so the conjecture holds with $A=3$, $C=2$. The proof is Minkowski on the Barnes–Wall lattice. The conjecture was already answered in the literature: Kalra–Sinha, arXiv:2503.04101, Theorem 1, with $e^{-1}(2k)^{-(2k+1)}$. The Statement is unchanged.
