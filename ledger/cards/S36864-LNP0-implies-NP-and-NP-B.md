---
id: S36864
aliases: [S36864]
kind: theorem
title: LNP0 implies NP with threshold zero and NP-B at every threshold; conversely every local proof of NP or NP-B proves LNP0
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36991, S36862]
assumes: [S36863]
concludes: [S36476, S36822]
related: [S36661, S36823, S36781, S1125, S36474]
proofs: [attacks/round55-beyond-linear/12-padding-adversary.md]
referees: [attacks/round55-beyond-linear/16-referee-12.md]
superseded_by:
tags: [W-state, product, padding, reduction, barrier, second-layer]
lean:
statement_sha: f6d18fc779a021f9
---

## Statement

If S36863 holds for $r_0$, then in every optimal decomposition of $W_a\otimes W_b$ with lexicographically minimal dimension profile, no term of maximal dimension is cancelled on its support by at most $r_0$ other terms, whatever its block projection; in particular S36476 holds with $p_0\equiv0$ and S36822 holds with any $A$ and $p_*$. Conversely, if S36863 fails for some $r_0$, then for every $p$ there is a vector $h$ and a profile-minimal optimal decomposition of $h$ with $r_0+1$ terms in which a top term of block projection $\ge p$ is cancelled on its support by the other terms, all of which share with it a Hermitian Pauli whose $X$-part has two ones in the block.

## Description

Direct part: a padding $P$ of a top term $t$ of such a decomposition $T$ makes $(h_S,S,t)$, $S=\{t\}\cup P$, a local padding by S36860(a),(b). Converse: S36862 with $s=|+\rangle^{\otimes m}$, $m\ge p$. Reading: the hypotheses "block projection $\ge p_0(r_0)$" (S36476) and "shared block-directed Pauli, threshold $\max(p_*,r_0^A)$" (S36822) give nothing to an argument that sees only the padded sub-sum; such an argument proves S36863, and otherwise the target must be used, as line 10's S36781 does (vanishing of the target on the weight-$\ge2$ set inside every near support). With [[S36661]] and line 11's S36823 (unrefereed), S36863 would give $\gamma(m,m)/m\to\infty$ and [[S1125]].

## Evidence

`attacks/round55-beyond-linear/12-padding-adversary.md`, Section 1.3 (Theorem 4).

## History

- 2026-11-22 created in round 55 by line 12.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/16-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): [[S36863]] is refuted, so this reduction no longer bears on an open card.
