---
id: S3991
aliases: [S3991]
kind: theorem
title: Three-way split of a proper subflat of a coordinate subcube
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S2560, S2721, S2722, S3180]
assumes: []
concludes: []
related: [S3181, S2884, S3990]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-2]
referees: [attacks/round37-referee/referee-R07.md]
superseded_by:
tags: [Dicke, coordinate-subcube, shifted-subcube, column-class, round35]
statement_sha: 770eed9f5c20c441
---

## Statement

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact decomposition ($n \ge k \ge 2$), $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}$ a coordinate subcube with $|S| = s_0 \ge k$, $\mathcal{F} := \{l : \mathcal{Q} \subseteq A_l\}$, and $l' \notin \mathcal{F}$ with $W := A_{l'} \cap \mathcal{Q} \ne \emptyset$. So $W \subsetneq \mathcal{Q}$; let $c := \mathrm{codim}_{\mathcal{Q}}(W) \ge 1$. Write $C_0^{\mathcal{Q}}(W)$, $s_0^{\mathcal{Q}}(W)$, $s_{\max}^{\mathcal{Q}}(W)$, $S_1^{\mathcal{Q}}(W)$, $w_{\min}^{\mathcal{Q}}(W)$ for the invariants of [[S2560]], [[S2721]], [[S2722]] of $W$ as a flat in $\mathbb{F}_2^S$, as in [[S3180]]. For every $s_1 \in [k, s_0]$, at least one of the following four cases holds, with $s_0' := s_0^{\mathcal{Q}}(W)$.

1. **(B1)** $0 \in W$ and $s_0' \ge s_1$. Then $\mathcal{Q}' := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \{0\} \subseteq W$, the pieces restricted to $\mathcal{Q}'$ form an exact decomposition of $\mathbf{1}_{\Lambda_k^{s_0'}}$, and $\mathcal{Q}' \subseteq A_l$ for every $l \in \mathcal{F} \sqcup \{l'\}$.
2. **(B2)** $0 \notin W$, $w_{\min}^{\mathcal{Q}}(W) = 1$ and $s_0' \ge s_1$. Then for each $i_* \in S_1^{\mathcal{Q}}(W)$ the set $\mathcal{Q}_* := e_{i_*} + (\mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \{0\})$ lies in $W$, the map $z \mapsto e_{i_*} + z$ carries the restricted pieces to an exact decomposition of $\mathbf{1}_{\Lambda_{k-1}^{s_0'}}$, and $\mathcal{Q}_* \subseteq A_l$ for every $l \in \mathcal{F} \sqcup \{l'\}$. If moreover $\mathcal{F}' := \{l : \mathcal{Q}_* \subseteq A_l\}$ has $\sum_{l \in \mathcal{F}'} c_l \tau_l \equiv 0$ on $\mathcal{Q}_*$, then $M \ge \chi(D^{s_0'}_{k-1}) + |\mathcal{F}'| \ge \chi(D^{s_0'}_{k-1}) + |\mathcal{F}| + 1$.
3. **(B3i)** $s_0' \le s_1 - 1$. Then $s_{\max}^{\mathcal{Q}}(W) \ge \lceil (s_0 - s_1 + 1)/(2^c - 1) \rceil$ and
$$|W \cap \Lambda_k^{s_0}| \le \binom{s_1 - 1}{k}\mathbf{1}_{0 \in W} + s_{\max}^{\mathcal{Q}}(W)\binom{s_0}{k-1}.$$
4. **(B3ii)** $0 \notin W$ and $w_{\min}^{\mathcal{Q}}(W) \ge 2$. Then
$$|W \cap \Lambda_k^{s_0}| \le \frac{1}{2} s_{\max}^{\mathcal{Q}}(W)\left(\binom{s_0}{k-1} - \binom{s_0'}{k-1}\right).$$

## Description

Successor of the sub-branches of [[S3181]](2). Two changes. First, as in [[S3990]], the bound in B2 is for $M$, not $\chi(D^n_k)$: the root assumed no optimality. Second, the root asserted $|F_{\mathrm{full}}^H(\mathcal{Q}')| \ge r + 1$, but $F_{\mathrm{full}}^H$ is defined only on flats of dimension $> T_*$ ([[S2882]]), and $s_0' \ge s_1$ does not give $s_0' > T_*$. The same slip broke [[S3184]] (referee R19). Here the claim is the containment $\mathcal{Q}' \subseteq A_l$, which is what the proof gives and holds with no size condition. No threshold $T_*$ appears in this card.

The cases are exhaustive: if $s_0' \le s_1 - 1$ this is B3i; otherwise $0 \in W$ gives B1, and $0 \notin W$ gives B2 or B3ii by [[S2721]](1). In B3ii the first line of [[S2722]](2) applies with $s_1(W) = 0$.

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 2.1(2), Branch B, and its proof.
- `attacks/round35-repair/referee-R18.md`, notes on S3181: B1, B2, B3 checked.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of the sub-branches B1, B2, B3 of S3181(2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R07.md`): Minor. All four cases and exhaustiveness check. The route's B1 cites refuted S2884; the sealed B1 is containment plus restriction, repaired in two lines. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
