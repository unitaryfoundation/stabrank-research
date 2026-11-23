---
id: S34102
aliases: [S34102]
kind: theorem
title: strong dichotomy - TD* (diversity at all non-diagonal Paulis) implies chi(D^n_3) >= (eps/10) n^2 - O(n), hence chi(T^m) = Omega(m^2)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0302, S0314, S34101]
assumes: [S34104]
concludes: [S33281]
related: [S33803, S33804, S34100, S34105]
proofs: [attacks/round52-first-rungs/46-skip-states-and-TD.md]
referees: [attacks/round52-first-rungs/51-referee-46.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, T-state, reduction]
lean:
statement_sha: 4217d6ed7cd57e13
---

## Statement

If [[S34104]] holds with $\epsilon>0$, then $\chi(D^n_3)\ge\frac{\epsilon}{10}n^2-O(n)$ and $\chi(T^{\otimes M})\ge\frac{\epsilon}{160}M^2-O(M)$, where $T=|0\rangle+e^{i\pi/4}|1\rangle$ and the $O$-constants depend only on $\epsilon$ and the threshold $m_1$ of [[S34104]].

## Description

The analogue of [[S33804]] with anchored twists included. Put $\iota(m)=\chi(D^{m+1}_3)-\chi(D^m_3)\ge0$ ([[S0314]]) and $\Delta_5(m+1)=\sum_{l=0}^4\iota(m-l)$. Dichotomy at each $m\ge m_1$: if $\iota(m)\ge\epsilon m$ then $\Delta_5(m+1)\ge\epsilon m$; otherwise [[S34104]] gives an optimal decomposition and a Pauli with nonzero $X$-part stabilizing more than $\epsilon m$ of its terms, and [[S34101]](a) at excess $0$ gives $\Delta_5(m+1)>\epsilon m$. Summing over $m_1\le m<n$, each $\iota(l)$ is counted at most five times, so $5\chi(D^n_3)\ge\epsilon\binom n2-O(1)$. Transfer as in [[S33804]]: $n=\lfloor M/4\rfloor+1$, $\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})$ ([[S0302]]), and $\chi(T^{\otimes M})$ is nondecreasing in $M$; $\frac\epsilon{10}\cdot\frac{M^2}{16}=\frac\epsilon{160}M^2$. Beyond the published $\Omega(M^2/\log M)$.

[[S33803]] (TD, diversity only at $X$-weight $\ge4$) implies [[S34104]], so this card also re-derives S33804 with a weaker hypothesis and constant $\frac\epsilon{10}$ in place of $\frac\epsilon8$. The proof uses [[S34104]] only through the window statement $\Delta_5(m+1)\ge\epsilon m$ (W$_\epsilon$ in the route file), which therefore suffices on its own, also on a set of $m$ of positive density in every $[N/2,N]$.

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Section 1.2 (Proposition 3) and Section 1.4.

## History

- 2026-11-22 created in round 52 by line 46.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/51-referee-46.md (fixes listed there).
