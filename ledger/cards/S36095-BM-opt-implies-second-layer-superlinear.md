---
id: S36095
aliases: [S36095]
kind: theorem
title: reduction, BM for optimal decompositions (S36094) implies chi(D^n_2)/n -> infinity, and with C_r polynomial in r implies the second-layer milestone chi(D^n_2) >= n^(1+eps)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S35821]
assumes: [S36094]
concludes: [S1125]
related: [S35825, S35823, S35824, S36092]
proofs: [attacks/round54-second-layer/10-bounded-multiplicity.md, attacks/round54-second-layer/02-exact-cancellation.md]
referees: [attacks/round54-second-layer/16-referee-10.md]
superseded_by:
tags: [Dicke, second-layer, reduction, W-state, product, optimal-decomposition]
lean:
statement_sha: e960699b6150de06
---

## Statement

Assume [[S36094]] with constants $\delta$, $C_r$. Then for every $r\ge0$ there is $E_r(m)=O_r(m^{1-\delta})$ with $\chi(W_a\otimes W_b)\ge\frac12\max(a,b)+\frac{r+2}2\min(a,b)-E_r(m)$ for all $1\le a,b\le m$; hence $\chi(D^n_2)/n\to\infty$. If moreover $C_r\le C(r+1)^A$ for constants $C,A$, then for every $\epsilon<\delta/(A+3)$, $\chi(D^n_2)\ge n^{1+\epsilon}$ for all large $n$, which is [[S1125]].

## Description

Replaces [[S35825]], whose hypothesis [[S35824]] is false ([[S35970]]); the proof is that of S35825 verbatim, which already works with an optimal decomposition at each level of the induction on $a+b$. If $K=\chi(W_a\otimes W_b)$ is below the potential $\frac12\max+\frac{r+2}2\min-E_r$, block reach (S35500 at $k=2$; line 02 Lemma 5) gives a term of dimension $>C_rK^{1-\delta}+2$; [[S36094]] gives a Hermitian Pauli of $X$-weight $\ge3$ fixing $r+2$ terms; its $X$-part has two ones in one block, and the move [[S35821]] removes all $r+2$ terms with two coordinates of that block. The potential drops by at most $r+2$ per move, the base is the W law ([[S0030]]), and $r\approx m^{\delta/(A+3)}$ gives the second part. Then $\chi(D^n_2)\ge\chi(W_{\lfloor n/2\rfloor}\otimes W_{\lceil n/2\rceil})$.

## Evidence

`attacks/round54-second-layer/10-bounded-multiplicity.md`, Section 1.5(c) (Reduction); `attacks/round54-second-layer/02-exact-cancellation.md`, Section 1.9 (the induction and step check, recomputed by `07-referee-02b.md`).

## History

- 2026-11-22 created in round 54 by line 10.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/16-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
