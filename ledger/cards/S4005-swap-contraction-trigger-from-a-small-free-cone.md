---
id: S4005
aliases: [S4005]
kind: proposition
title: Swap-contraction trigger from a small free cone on a low-codimension subflat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3180, S4001, S4002]
assumes: []
concludes: []
related: [S3186, S3991]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-71]
referees: [attacks/round37-referee/referee-R07.md]
superseded_by:
tags: [Dicke, even-swap-contraction, column-class, round35]
statement_sha: 3c3755df7a7995d1
---

## Statement

Let $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ be a coordinate subcube, $W \subsetneq \mathcal{Q}$ a proper affine flat of codimension $c \ge 1$, let $s_1 \in [k, s_0]$ with $s_0^{\mathcal{Q}}(W) \le s_1 - 1$, and let $\ell \ge 0$.

1. If $s_0 - s_1 + 1 \ge (2^c - 1)(\ell + k + 1) + 1$, then $s_{\max}^{\mathcal{Q}}(W) \ge \ell + k + 2$.
2. If $s_0 - s_1 \ge (2^c - 1)k$, then $s_{\max}^{\mathcal{Q}}(W) \ge k + 1$.

Hence for odd $k \ge 3$, if $W = W_{l'}$ is the support of a term of a decomposition as in [[S4001]], then under (2) the class $C_{v_*}^{\mathcal{Q}}(W)$ of size $s_{\max}^{\mathcal{Q}}(W)$ satisfies the hypothesis of [[S4001]], and under (1) it satisfies the hypothesis of [[S4002]] for every set $K \ni l'$ of terms fixed by a stabilizer group of order $2^{s_0 - \ell}$.

## Description

Successor of [[S3186]] by carding route Theorem 7.1(2). It is arithmetic on [[S3180]](2), which gives $s_{\max}^{\mathcal{Q}}(W) \ge \lceil (s_0 - s_1 + 1)/(2^c - 1) \rceil$. In (1) the quotient exceeds $\ell + k + 1$; in (2) it exceeds $k$.

The route states it inside Branch B3(i) of the root [[S3181]], for the forced subflat. No part of that setting is used, so the card takes any proper flat; the forced subflat of [[S3990]](B) and case B3i of [[S3991]] are the intended instance. There $c \le \psi_*(r) + \lceil \log_2 M \rceil + 1$; at the top of that range the hypothesis asks $s_0 - s_1$ to be of order $2^{\psi_*(r)} M k$, so the trigger can only fire at such $c$ when $M = O(n)$. The route does not say so.

The route's ending, "immediately triggers a contraction reducing $s_0 \to s_0 - k - 1$", is what [[S4001]] and [[S4002]] then give. Under (2), $s_0 \ge s_1 + (2^c - 1)k \ge 2k \ge k + 2$, so the size hypothesis of [[S4001]] holds. Under (1) the class has size at least $k + 2$.

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 7.1(2) and its proof.

## History

- 2026-10-30 created in round 35 by agent W2-K, carding route Theorem 7.1(2) in place of S3186.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R07.md`): Correct. Clauses (1), (2) are arithmetic on [[S3180]](2); the transfer to [[S4001]], [[S4002]] holds, with $s_0 \ge k + 2$ forced by each hypothesis. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
