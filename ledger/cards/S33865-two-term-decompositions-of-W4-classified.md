---
id: S33865
aliases: [S33865]
kind: theorem
title: the 15 two-term stabilizer decompositions of W_4 (pairings, (s_sigma + s_-sigma)/2, W_3-with-line) - every plane through W_4 in the odd sector holds at most two stabilizer states
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030]
related: [S33403, S33122, S33313, S33862, S33866, S33867]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/49-referee-41.md]
superseded_by:
tags: [W-state, classification, exact-values, structure]
lean:
statement_sha: d26cf7204c0ef254
---

## Statement

On $4$ qubits let $\mathcal O_4$ be the span of the odd-weight basis states, $e_i$ the weight-one strings, $\bar e_l=1111+e_l$, $\pi_{ij}=|e_i\rangle+|e_j\rangle$. Up to scalars on the two terms, the decompositions $W_4=\alpha s+\beta s'$ with $s,s'$ non-proportional stabilizer states in $\mathcal O_4$ are exactly:
- (D1) $\{\pi_{ij},\pi_{kl}\}$ with $\{i,j,k,l\}=\{1,2,3,4\}$;
- (D2) $\{s_\sigma,s_{-\sigma}\}$, $s_\sigma=\sum_i|e_i\rangle+\sum_l\sigma_l|\bar e_l\rangle$ with $\sigma\in\{\pm1\}^4$, $\prod_l\sigma_l=1$, and $W_4=\frac12(s_\sigma+s_{-\sigma})$;
- (D3) $\{\sum_{i\ne l}|e_i\rangle+\epsilon|\bar e_l\rangle,\ |e_l\rangle-\epsilon|\bar e_l\rangle\}$ with $l\in[4]$, $\epsilon=\pm1$.

That is $3+4+8=15$ decompositions. The span of each pair contains no other stabilizer state. Consequently every $2$-dimensional subspace of $\mathcal O_4$ containing $W_4$ contains at most two stabilizer states up to scalars.

## Description

Line 41, Lemma 5. The proof works on supports: both terms have the same weight-three support $J$, and the case analysis is on $J$ and on the support types. A function on a plane of $O_4$ is a stabilizer state iff its values have one modulus, lie in $c\{\pm1,\pm i\}$, and an even number of them lie in $c\{\pm i\}$. A real $\pm1$ function on $O_4$ is a stabilizer state iff the product of its values is $1$. (D3) is the $m=4$ case of [[S33403]], and (D2) is the $W_4$-block of [[S33122]].

Uses:
- $\chi^{(2)}(W_4)=4$ ([[S33862]]);
- $P_0(4,b)\ge\lceil b/2\rceil+2$ for $b\ge5$ ([[S33866]]);
- the finite lemma L5 ([[S33867]]).

It does not by itself classify optimal decompositions of $W_m$ for $m>4$.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.3 (Lemma 5 and proof).

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/49-referee-41.md (fixes listed there).
