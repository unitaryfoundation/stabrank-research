---
id: S38440
aliases: [S38440]
kind: lemma
title: small gain - every slice decomposition of Psi has fewer than (1+delta) chi(Psi) terms, all but a delta/eta fraction of terms serve (1-eta)m slices, most slices within 1+eta; gain 1 forces a g-term cancellation on the odd-weight hyperplane (corrects S38372)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38372, S38190, S37700, S38016, S38017]
proofs: [attacks/round58-tower-growth/06-referee-04.md]
referees: []
superseded_by:
tags: [W-state, tower, slice, counting]
lean:
statement_sha: 8acfa1f23779855d
---

## Statement

Let $\Psi\ne0$ be a vector on qubits $R$, $g=\chi(\Psi)$, $W_m$ the W state on a disjoint block $C$, $\delta>0$, and $\Psi\otimes W_m=\sum_{t=1}^Kc_t\tau_t$ with stabilizer states $\tau_t$, $c_t\ne0$ and $K<(1+\delta)g$. Put $s_t=|\{i\in[m]:\langle e_i|_C\tau_t\ne0\}|$ and $n_i=|\{t:\langle e_i|_C\tau_t\ne0\}|$. Then:
(i) $g\le n_i\le K<(1+\delta)g$ for every $i\in[m]$, and $\Psi=\sum_{t:\langle e_i|_C\tau_t\ne0}c_t\langle e_i|_C\tau_t$ is a stabilizer decomposition of $\Psi$ with $n_i$ terms;
(ii) for every $\eta\in(0,1)$, $|\{t:s_t<(1-\eta)m\}|<\frac\delta\eta g$, and the projection to $C$ of the support of $\tau_t$ is an affine flat of dimension $\ge s_t-1$;
(iii) for every $\eta\in(0,\delta)$, $|\{i:n_i>(1+\eta)g\}|<\frac\delta\eta m$;
(iv) if $K=g$, then $s_t=m$ and $n_i=g$ for all $t,i$, the projection to $C$ of the support of every $\tau_t$ contains the set $O_m$ of odd-weight vectors, and for every $x\in O_m$ with $|x|\ge3$ one has $\sum_{t=1}^gc_t\langle x|_C\tau_t=0$ with all $g$ summands nonzero.

## Description

Replaces [[S38372]], whose Statement is correct but whose title and Description announced a correction to the coordinator's remark in `attacks/round58-tower-growth/00-brief.md` that does not exist: the slice decomposition at slice $i$ uses a subset of the $K$ terms, so (i) holds at every slice, and the remark "every slice decomposition of $\Psi$ is near-optimal" (within the factor $1+\delta$ that defines a small gain) is right verbatim. The remark's other half ("almost every term serves almost every slice") is a measure statement, quantified by (ii). Part (iii) is the finer information: for $\eta<\delta$ most slices are within $1+\eta$ (for $\eta\ge\delta$ the set is empty by (i)).

Proof. Contracting with $\langle e_i|_C$ maps $\Psi\otimes W_m$ to $W_m(e_i)\Psi=\Psi$ and each $\tau_t$ to $0$ or a stabilizer state, so $g\le n_i\le K$. Double counting: $\sum_ts_t=\sum_in_i\in[mg,mK]$, so $\sum_t(m-s_t)$ and $\sum_i(n_i-g)$ are both $\le m(K-g)<\delta mg$; Markov gives (ii) and (iii). The served unit vectors are affinely independent points of the projected flat. (iv): $K=g$ forces $s_t=m$ and $n_i=g$; a flat containing $e_1,\dots,e_m$ contains their affine hull $O_m$; for $x\in O_m$ of weight $\ge3$, $W_m(x)=0$ and $\langle x|_C\tau_t\ne0$ since $x$ lies in the projected support.

## Evidence

`attacks/round58-tower-growth/06-referee-04.md`, Section 1.4 (checks of S38372 and of the brief's remark); original argument in `attacks/round58-tower-growth/04-tower-adversary.md`, Section 1.3.

## History

- 2026-11-23 created in round 58 by the referee of line 04 (file 06), superseding S38372 (wrong title and Description, correct Statement).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
