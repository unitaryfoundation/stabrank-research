---
id: S3322
title: Universal Mixed-Layer Extinction on Type 2+1+1 Deep 4-Cells with e4 at Least 3
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus1plus1, mixed-layer-extinction, clifford-hierarchy]
uses: [S3321, S3660, S3926]
related: [S3325, S3333, S3673]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3673
statement_sha: e84006189b0b5191
---

## Statement

Set $e_{\mathrm{sh}} = 0$ and let $T = \{l_1, l_2, l_3, l_4\} \subset [L]$ be any Type $(2+1+1)$ deep 4-cell with $e_1 = e_2 > e_3 > e_4 \ge 3$. On every realized two-stage branch slice $\Omega_{T,b}^H := \Omega_{T,b}^\circ \cap \bigl(\bigcap_{m \notin T} H_m^c\bigr)$, the effective 4-cell coefficient satisfies $\tilde{c}_{1234}^{(b)} \in R = \mathbb{Z}[i]$ and
$$
\tilde{c}_{1234}^{(b)} \equiv c_0(x) \pmod{\varpi^3} \qquad \forall x \in \Omega_{T,b}^H.
$$
In particular, by the universal $\varpi^3$ indicator periodicity (`S2953`), the indicator $\mathbf{1}_{\Lambda_k}(x)$ is **identically constant** on each branch slice $\Omega_{T,b}^H$:
$$
\mathbf{1}_{\Lambda_k}(x) = \bigl|\tilde{c}_{1234}^{(b)}\bigr| = \begin{cases} 1 & \text{if } \tilde{c}_{1234}^{(b)} \equiv 1, i, -1, -i \pmod{\varpi^3}, \\ 0 & \text{if } \tilde{c}_{1234}^{(b)} \equiv 0, 1+i, 2, 2+i\text{-type non-units} \pmod{\varpi^3}, \end{cases}
$$
and **no mixed layers** ($0 < |\tilde{c}_{1234}^{(b)}| \notin \{0,1\}$ or $x$-dependent indicator values) can ever arise on any Type $(2+1+1)$ 4-cell with $e_4 \ge 3$.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Overclaimed: constancy on branch slices right; undefined $c_0(x)$, vacuous case formula, S2953 cited for a nonexistent periodicity
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; $c_0(x)$ undefined and S2953 has no such periodicity; true core is S3673.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3084 to S3926.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: S2953 dropped, it holds no such periodicity and route 04's proof uses S3320, S3321 only. Stays stated; true core is S3673.
- 2026-10-31 attacks/round38-prove/P03-report.md: $c_0(x)$ undefined and readings differ in truth value, S2953 has no such periodicity; the constancy is refereed S3673.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q05.md` confirmed the rejection of the sealed text.
