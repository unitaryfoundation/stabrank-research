---
id: S2567
kind: theorem
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N04.md]
priority: high
tags: [Dicke, high-deep-locus, t-wise-intersection, column-multiplicity, free-subcube, swap-class]
uses: [S2560, S2562, S1640]
related: [S0023, S0622, S2149, S2565, S2566, S2568]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Decoupled t-wise intersection layer coverage and free-cone versus swap-class forcing on high-multiplicity loci"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
statement_sha: 2067430c09fbfde6
---

## Statement

Let $U = \mathrm{Supp}(\Phi) \subseteq \Lambda_k$ be covered by $r$ affine flats $A_1, \dots, A_r$, let $M \ge t \ge 2$, and let $U_{\ge M} = \{x \in U : \deg_{\mathcal{A}}(x) \ge M\}$. For each $t$-subset $T \in \binom{[r]}{t}$ with $A_T := \bigcap_{l \in T} A_l \ne \emptyset$, let $d_T := \dim A_T$, $s_0(A_T) := |C_0(A_T)| = |\bigcap_{l \in T} C_0(A_l)|$, and $s_{\max}(A_T) := \max_{v \ne 0} |C_v(A_T)|$.

1. **(Decoupled $t$-Wise Intersection Coverage Bound):** For any family $\mathcal{T}_{\mathrm{small}} \subseteq \binom{[r]}{t}$ of $t$-subsets, the set of points $U_{\ge M}(\mathcal{T}_{\mathrm{small}}) := \{x \in U_{\ge M} : \binom{I(x)}{t} \subseteq \mathcal{T}_{\mathrm{small}}\}$ satisfies
   $$|U_{\ge M}(\mathcal{T}_{\mathrm{small}})| \le \frac{1}{\binom{M}{t}} \sum_{T \in \mathcal{T}_{\mathrm{small}}} \left[ \binom{s_0(A_T)}{k} \mathbf{1}_{0 \in A_T} + \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right) s_{\max}(A_T)\right) D_{k-1}(d_T) \right].$$

2. **(Free-Cone vs. Swap-Class Threshold Dichotomy):** Fix thresholds $S_0 \ge k$, $S_{\max} \ge 1$, and $D_t \ge k$, and let
   $$\mathcal{T}_{\mathrm{small}} := \left\{ T \in \binom{[r]}{t} : s_0(A_T)\mathbf{1}_{0 \in A_T} \le S_0 \text{ and } s_{\max}(A_T) D_{k-1}(d_T) \le S_{\max} D_{k-1}(D_t) \right\}.$$
   Then
   $$|U_{\ge M}(\mathcal{T}_{\mathrm{small}})| \le \frac{\binom{r}{t}}{\binom{M}{t}} \left[ \binom{S_0}{k} + \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right) S_{\max}\right) D_{k-1}(D_t) \right].$$
   Consequently, if $|U_{\ge M}|$ exceeds this bound, then at least one point $x \in U_{\ge M}$ lies in a $t$-tuple of flats $T \in \binom{I(x)}{t}$ satisfying at least one of the two structural regimes:
   - **(Shared Origin-Containing Free Cone):** $0 \in A_l$ for all $l \in T$ and $\left|\bigcap_{l \in T} C_0(A_l)\right| = s_0(A_T) \ge S_0 + 1$; or
   - **(Large Shared Swap Class $\times$ Dimension):** $s_{\max}(A_T) D_{k-1}(d_T) > S_{\max} D_{k-1}(D_t)$, where every non-zero column class $C_w(A_T)$ of size $s_{\max}(A_T)$ is contained in a single column class of $A_l$ for every $l \in T$.

## Proof

**Part 1:** Every point $x \in U_{\ge M}(\mathcal{T}_{\mathrm{small}})$ has $|I(x)| = \deg_{\mathcal{A}}(x) \ge M$, so $x$ belongs to at least $\binom{M}{t}$ distinct $t$-tuples $T \in \binom{I(x)}{t} \subseteq \mathcal{T}_{\mathrm{small}}$. By double counting (as in [[S2241]]),
$$|U_{\ge M}(\mathcal{T}_{\mathrm{small}})| \le \frac{1}{\binom{M}{t}} \sum_{T \in \mathcal{T}_{\mathrm{small}}} |A_T \cap \Lambda_k|.$$
Applying the decoupled layer bound [[S2562]](1) to each intersection flat $A_T$ yields the stated inequality.

**Part 2:** For every $T \in \mathcal{T}_{\mathrm{small}}$, $\binom{s_0(A_T)}{k}\mathbf{1}_{0 \in A_T} \le \binom{S_0}{k}$ and $s_{\max}(A_T) D_{k-1}(d_T) \le S_{\max} D_{k-1}(D_t)$ (and since $s_{\max}(A_T) \ge 1$ whenever $d_T > s_0(A_T)$, $D_{k-1}(d_T) \le s_{\max}(A_T) D_{k-1}(d_T) \le S_{\max} D_{k-1}(D_t)$; if $d_T = s_0(A_T)$, $|A_T \cap \Lambda_k| = \binom{s_0(A_T)}{k}\mathbf{1}_{0 \in A_T} \le \binom{S_0}{k}$). Summing over $|\mathcal{T}_{\mathrm{small}}| \le \binom{r}{t}$ gives the upper bound. If $|U_{\ge M}|$ exceeds this bound, $U_{\ge M} \setminus U_{\ge M}(\mathcal{T}_{\mathrm{small}}) \ne \emptyset$, so some $x \in U_{\ge M}$ has a $t$-tuple $T \in \binom{I(x)}{t} \setminus \mathcal{T}_{\mathrm{small}}$. By [[S2560]](2), $0 \in A_T \iff \forall l \in T,\, 0 \in A_l$, $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$, and every non-zero column class of $A_T$ refines the column classes of each $A_l$ ($l \in T$). $\blacksquare$

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Minor. Part 1 holds. Part 2's proof gives $(1+f)S_{\max}$, not the sealed $1+fS_{\max}$; a sharper per-slice bound repairs it and the sealed inequality holds. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: S0047, S2140, S2561 never invoked, S2241 has no such double count; the repair of Part 2 uses S1640 (attacks/round36-referee/referee-N04.md).
