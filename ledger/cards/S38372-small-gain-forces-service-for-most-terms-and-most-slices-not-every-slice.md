---
id: S38372
aliases: [S38372]
kind: lemma
title: small gain forces near-full service for most terms and near-optimal slice decompositions for most slices (not every slice) - fractions below delta/eta; gain exactly 1 forces every term to cover the odd-weight hyperplane
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38190, S37700, S38016, S38017]
proofs: [attacks/round58-tower-growth/04-tower-adversary.md]
referees: []
superseded_by: S38440
tags: [W-state, tower, slice, counting]
lean:
statement_sha: 153f71f9e21d21fa
---

## Statement

Let $\Psi\ne0$ be a vector on qubits $R$, $g=\chi(\Psi)$, $W_m$ the W state on a disjoint block $C$, and $\Psi\otimes W_m=\sum_{t=1}^Kc_t\tau_t$ a decomposition into stabilizer states with $K<(1+\delta)g$. Let $s_t=|\{i:\langle e_i|_C\tau_t\ne0\}|$ and $n_i=|\{t:\langle e_i|_C\tau_t\ne0\}|$. Then $n_i\ge g$ for every $i$, and for every $\eta\in(0,1)$:
(a) $|\{t:\ s_t<(1-\eta)m\}|<\frac\delta\eta g$, and the $C$-projection of the support of $\tau_t$ has dimension $\ge s_t-1$;
(b) $|\{i:\ n_i>(1+\eta)g\}|<\frac\delta\eta m$.
If $K=g$, then $s_t=m$ and $n_i=g$ for all $t,i$, the $C$-projection of every $\tau_t$ contains the odd-weight vectors $O_m$, and $\sum_tc_t\langle x|_C\tau_t=0$ with all $g$ summands nonzero for every $x\in O_m$ with $|x|\ge3$.

## Description

Checks the coordinator's remark in `attacks/round58-tower-growth/00-brief.md` ("what a small gain forces"). The near-full-term half is right in measure ($\delta/\eta$ fraction of exceptions); the clause "every slice decomposition of $\Psi$ is near-optimal" holds only for all but a $\delta/\eta$ fraction of the slices: counting allows one slice with $n_i$ up to $g+\delta mg$. Arguments that apply a rigidity statement to a prescribed slice must first pick a good one (a random slice is good with probability $>1-\delta/\eta$; the expected number of terms missing a random slice is $<\delta g$). Proof: the nonzero contractions $\langle e_i|_C\tau_t$ are stabilizer states summing to $\Psi$, so $n_i\ge g$; $\sum_ts_t=\sum_in_i$, $\sum_t(m-s_t)=mK-\sum_in_i<\delta mg$ and $\sum_i(n_i-g)<\delta mg$; Markov. A flat of dimension $p$ contains at most $p+1$ unit vectors, and a flat containing $e_1,\dots,e_m$ contains their affine hull $O_m$. The gain-1 clause explains the contrast with $\chi(T\otimes T)=\chi(T)$: the slices of $T$ form its whole (affine) support, so no cancellation is needed, while for $W_m$, $m\ge3$, gain 1 needs a $g$-term cancellation at each of the $2^{m-1}-m$ points of $O_m$ of weight $\ge3$.

## Evidence

`attacks/round58-tower-growth/04-tower-adversary.md`, Section 1.3.

## History

- 2026-11-23 created in round 58 by line 04 (tower adversary).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); deprecated in favour of S38440 (referee).
