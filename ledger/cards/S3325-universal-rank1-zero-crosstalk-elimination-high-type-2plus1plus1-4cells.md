---
id: S3325
title: Universal Rank-1 Zero-Crosstalk Elimination of High-Hull Type 2+1+1 Deep 4-Cells
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus1plus1, zero-crosstalk, rank-1-elimination]
uses: [S3000, S3321, S3660, S3661, S3662, S3929, S3930, S3931]
related: [S3326, S3331, S4340, S4341]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4340
statement_sha: 4c7ee72cba871da7
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \subset [L]$ be any high-hull Type $(2+1+1)$ deep 4-cell ($\dim W_T = 4$) across all shells $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$, and let $b = (b_1, b_2)$ be any realized branch slice $\Omega_{T,b}^\circ$ (or boundary branch slice at $e_4 \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$). Under any global valuation-shift assignment $\{d_u\}$ with $d_u \in \varpi^{-e_{\mathrm{sh}}} R$ produced by a 2–3–4 forest elimination (`S3330`), the residual contribution of $(T, b)$ satisfies
$$
\Delta_{T,b}(x) = D_{T,b}\,\tau_{l_4}(x) \mathbf{1}_{\Omega_{T,b}^\circ}(x), \qquad D_{T,b} := d_{l_4} + \overline{\zeta_{34}}\bigl(d_{l_3} + \overline{\eta_b}(d_{l_1} + \zeta_{b_1} d_{l_2})\bigr) \in \varpi^{-(e_{\mathrm{sh}}+2)} R.
$$
Define the ambient subflat-supported rank-1 piece
$$
g_{T,b}(x) := D_{T,b}\,\tau_{l_4}(x) \mathbf{1}_{A_{T,a(b)}}(x),
$$
where $A_{T,a(b)} \subset \mathbb{F}_2^n$ is the ambient codimension-3 affine subflat from `S3321`. Then:

1. **Rank-1 Quadratic Exponential Support:** Because $A_{T,a(b)}$ is an affine subflat of $\mathbb{F}_2^n$, $g_{T,b}$ is a single rank-1 piece of valuation depth $\le e_{\mathrm{sh}} + 2$.
2. **Exact Cancellation on $\Omega_{T,b}^\circ$:** On $\Omega_{T,b}^\circ$, $g_{T,b}(x) = \Delta_{T,b}(x)$, completely eliminating the residual of $(T, b)$.
3. **Zero Crosstalk on Other Branches and Deep Cells:** By `S3321`, $A_{T,a(b)} \cap \Omega_{T,b'}^\circ = \emptyset$ for all $b' \ne b$, and $A_{T,a(b)} \setminus \Omega_{T,b}^\circ \subset U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$, which is absorbed directly into the low-hull subspace $U_{\le T_*}$ (once $\mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$).
4. **Forest-Handled Edges Drop Out Automatically:** Whenever $(T, b)$ is a tree edge of the 2–3–4 hypergraph forest (`S3330`), $D_{T,b} = 0$ and $g_{T,b} \equiv 0$ contributes zero rank.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Overclaimed: boundary regimes $e_4\le e_{\mathrm{sh}}+2$ have no $\tau_4$ lock; zero crosstalk at $\delta_{34}=1$ unproved
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; no $\tau_{l_4}$ lock at $e_4\le e_{\mathrm{sh}}+2$, so the sealed formula is meaningless there; deep regime is S3672.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3087 to S3929, S3930, S3931.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 04 never cites S3001; edge dropped; stays stated.
- 2026-10-31 attacks/round38-prove/P03-report.md: boundary formula with $\tau_{l_4}$ fails, the ratio to $\tau_{l_3}$ is not constant on a slice; S3672 is the deep regime, S4340 covers all shells.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q05.md` confirmed the rejection of the sealed text.
