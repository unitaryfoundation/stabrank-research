---
id: S4006
aliases: [S4006]
kind: theorem
title: Three-regime slicing inequality on a core-regular coordinate subcube
status: refuted
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2880, S2883, S2889, S3993]
assumes: []
concludes: []
related: [S3187, S2884, S2346]
proofs: [attacks/round35-repair/W2-K-note.md#sec-6, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-81]
referees: []
superseded_by: S4046
tags: [Dicke, three-regime-slicing, coordinate-subcube, round35]
statement_sha: 80d65d808f1cb8c3
---

## Statement

Let $k \ge 2$, and let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be a decomposition as in [[S2880]] at $e_{\mathrm{sh}} = 0$, with $T_* = a_N - 1 + \lceil 5k/2 \rceil$ and $a_N = \lceil \log_2\binom{n}{k} \rceil$ as in [[S2883]]. Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}$ with $|S| = n_{\mathcal{Q}}$ satisfy the **core-regularity** conditions of [[S2883]](2) at $F = \mathcal{Q}$:
$$n_{\mathcal{Q}} > T_*, \qquad n_{\mathcal{Q}} \ge a_N - 1 + \Big\lceil \frac{k}{2}\big(a_{\mathrm{full}}(\mathcal{Q}) + 3\big) \Big\rceil, \qquad g_{\mathrm{full},\mathcal{Q}}^{\mathrm{deep}}(y) \in R \quad \forall y \in \mathcal{Q}.$$
Let $\mathcal{F} := \{A_l \cap \mathcal{Q}\}_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q})}$, with $\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})$, $\mathrm{Ov}_3^{\mathrm{shift}}(\mathcal{F})$, $\mathrm{Ov}_3^{(\ge 2)}(\mathcal{F})$ as in [[S3993]]. Let $\Delta_3 := \Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}))$ be the discrepancy locus of [[S2883]](2), $\Delta_3^{\mathrm{in}} := \Delta_3 \cap \Lambda_k$, $\Delta_3^{\mathrm{out}} := \Delta_3 \setminus \Lambda_k$, and $\Delta_3^{\mathrm{in},(\ge 2)} := \Delta_3^{\mathrm{in}} \cap \mathrm{Ov}_3^{(\ge 2)}(\mathcal{F})$. Then
$$\binom{n_{\mathcal{Q}}}{k} \le |L(\mathcal{Q})|\, D_k(T_*) + \big|\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})\big| + \big|\mathrm{Ov}_3^{\mathrm{shift}}(\mathcal{F})\big| + \big|\Delta_3^{\mathrm{in},(\ge 2)}\big| + h_{\Delta_3^{\mathrm{out}}}(k).$$

## Description

Route Theorem 8.1(1), the true core of [[S3187]]. The sealed card has no such inequality: it drops core-regularity and never mentions the outside-layer shadow $h_{\Delta_3^{\mathrm{out}}}(k)$, which is what this inequality must carry (referee R19).

Changes from the route. (i) The route writes $T_* = a_2 - 1 + \lceil 5k/2 \rceil$ and fixes $k \in \{3,5,7\}$. The results it cites use $a_N$, and nothing needs the restriction on $k$. (ii) The route cites [[S2884]](3), which applies to a cube $\mathcal{Q}_T$ of a non-empty origin-containing $T$. [[S2883]](2) applies directly to any $F = \mathcal{Q}$, including the first cube of a cascade, so that is used instead. (iii) The route's aside that core-regularity "holds automatically when $F_{\mathrm{full}}^H(\mathcal{Q}_R) = \emptyset$ after a phantom reset" is dropped: all sets here are computed in the full decomposition $[M]$, and [[S4007]] handles the cascade.

Proof. [[S2883]](2) gives $\binom{n_{\mathcal{Q}}}{k} \le |L(\mathcal{Q})| D_k(T_*) + h_{\Delta_3}(k)$. Subadditivity of $h$ and $h_X(k) \le |X|$ give $h_{\Delta_3}(k) \le |\Delta_3^{\mathrm{in}}| + h_{\Delta_3^{\mathrm{out}}}(k)$, as in [[S2889]](1). Since $\Delta_3^{\mathrm{in}} \subseteq \mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q})) \cap \Lambda_k$, the partition of [[S3993]] splits it, and the first two parts are bounded by the full cone and shift sets.

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 6.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 8.1(1) and its proof.
- `attacks/round35-repair/referee-R19.md`, notes on S3187.

Refuted in round 35: the counterexample is in `attacks/round35-repair/W3-B-report.md`, under this card.

## History

- 2026-10-30 created in round 35 by agent W2-K, carding route Theorem 8.1(1) in place of S3187.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: false by X2 Example E: $n=12$, $k=2$, $\mathcal Q=\mathbb F_2^{12}$, right side 0, left 66. Needed S2883(2). Counterexample in attacks/round35-repair/W3-B-note.md section 4.
