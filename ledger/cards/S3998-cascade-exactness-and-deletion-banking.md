---
id: S3998
aliases: [S3998]
kind: theorem
title: Cascade exactness and deletion banking above the threshold
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2882, S3997]
assumes: []
concludes: []
related: [S3184, S2886, S2884]
proofs: [attacks/round35-repair/W2-K-note.md#sec-3, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-5]
referees: [attacks/round36-referee/referee-N99.md]
superseded_by:
tags: [Dicke, subcube-cascade, phantom-reset, round35]
statement_sha: 4f1169293fe23c57
---

## Statement

For a cascade of [[S3997]] stopping at step $R$:

1. For every $0 \le j \le R$, $\sum_{l \in \mathcal{M}_j^+} c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k^{n_j}}$ on $\mathcal{Q}_j \cong \mathbb{F}_2^{n_j}$, and $|\mathcal{M}_j^+| = M - \sum_{i=0}^j |D_i|$.
2. If $n_R > T_*$, then with $P_i := \{l \in F_{\mathrm{prop}}^H(\mathcal{Q}_{i-1}) : \mathcal{Q}_i \subseteq A_l\}$ for $1 \le i \le R$, the sets $P_i$ are pairwise disjoint, $T_i \subseteq P_i$, and
$$M_{\mathrm{del}} + s_{\mathrm{full}}^{\mathrm{act}} \ge \sum_{i=1}^R |P_i| \ge t R, \qquad |L(\mathcal{Q}_R)| + |F_{\mathrm{prop}}^H(\mathcal{Q}_R)| \le M - M_{\mathrm{del}} - s_{\mathrm{full}}^{\mathrm{act}} \le M - t R.$$

## Description

Successor of [[S3184]](1). What was wrong with the root: it dropped the condition $n_{j+1} > T_*$ of [[S2886]]. A piece promoted onto a cube of dimension $\le T_*$ lands in the low class, not the full sector, so the second display can fail at $n_R \le T_*$. Counterexample (referee R19): $k = 2$, $T_* = 3$, $t = 1$, $n = 6$, $s_1 \equiv 2$, $A = \{x_4 + x_5 + x_6 = 0\}$, $A_b = A \cap \{x_1 = b\}$, pieces $13$ copies of $\frac{1}{13}\mathbf{1}_A$, $-\mathbf{1}_{A_0}$, $-\mathbf{1}_{A_1}$, and the singletons of $\Lambda_2^6$. Stepping along a copy of $A$ gives $n_1 = 3 \le T_*$, $R = 1$, and $18 > 17$. The fix is the hypothesis $n_R > T_*$; clause 1 needs nothing.

The route says each step promotes "new" pieces without the reason; the note gives it, following R19: a piece of $P_i$ is full on every later cube, so it is in no later $F_{\mathrm{prop}}^H$. $P_i$ is $\mathrm{cl}_{\mathrm{fc}}^{\mathcal{Q}_{i-1}}(T_i) \cap F_{\mathrm{prop}}^H(\mathcal{Q}_{i-1})$ of the root, written out.

The classes $L(\mathcal{Q}_R)$ and $F_{\mathrm{prop}}^H(\mathcal{Q}_R)$ are the same computed in the pool or in $[M]$: a deleted piece contains $\mathcal{Q}_R$ and, since $n_R > T_*$, is in neither.

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 3.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 5.1(1) and its proof.
- `attacks/round35-repair/referee-R19.md`, notes on S3184.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of S3184(1), with $n_R > T_*$ added.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N99.md`): Correct. Clause 1 is induction on restriction. Clause 2: $n_R > T_*$ forces $n_j > T_*$ for all $j$, so every $P_i$-piece stays in $F_{\mathrm{full}}^H$ until deleted; disjointness and the injection into deleted plus active piece
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
