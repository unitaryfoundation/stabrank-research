---
id: S3331
title: Telescoping Rank-1 Zero-Crosstalk High-Hull 3-Cell and 4-Cell Elimination at Depth e_sh+2
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 234-hypergraph, zero-crosstalk, rank-1-elimination, telescoping-sum]
uses: [S3325, S3669, S3670, S3671, S3672, S3929, S3930, S3931]
related: [S3334, S3335, S4341, S4342, S4343]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4342
statement_sha: 066edbc910dbe89e
---

## Statement

Fix $e_{\mathrm{sh}} \ge 0$ and assume $\mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$ on $\Lambda_k \setminus U_{\le T_*}$ (`S3335`). Let $\{d_u\}_{u \in H_{\mathrm{deep}}}$ ($d_u \in \varpi^{-e_{\mathrm{sh}}} R$, with $d_u = 0$ for $u \in H_{\le e_{\mathrm{sh}}+2}$) be the valuation-shift assignment constructed by the 2–3–4 hypergraph forest elimination (`S3330`). Define the global subtracted residual function
$$
\Phi_{\mathrm{sub}}(x) := \sum_{u \in H_{\mathrm{deep}}} (c_u - d_u)\tau_u(x)\mathbf{1}_{H_u}(x) - \sum_{(P,b) \in \mathcal{R}_2^{\mathrm{hi}}} g_{P,b}(x) - \sum_{(T,b) \in \mathcal{R}_3^{\mathrm{hi}}} g_{T,b}(x) - \sum_{(Q,b) \in \mathcal{R}_4^{\mathrm{hi}}} g_{Q,b}(x),
$$
where:
- $\mathcal{R}_2^{\mathrm{hi}}$ ranges over non-coherent high-hull 2-cell branches ($\dim W_P \ge 2$, `S3087`);
- $\mathcal{R}_3^{\mathrm{hi}}$ ranges over cycle-obstructed ($E \notin \mathcal{F}_{234}$) and boundary ($e_3 \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$) high-hull 3-cell branches ($\dim W_T \ge 3$, `S3087`, `S3090`);
- $\mathcal{R}_4^{\mathrm{hi}}$ ranges over cycle-obstructed ($E \notin \mathcal{F}_{234}$) and boundary ($e_4$ or $e_{\mathrm{eff}} \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$) high-hull 4-cell branches ($\dim W_Q = 4$, `S3325`, `S3329`).

Then for every $x \in \Lambda_k \setminus U_{\le T_*}$, the deep residual collapses identically to
$$
c_0(x) + \sum_{u \in H_{\le e_{\mathrm{sh}}}} c_u \tau_u(x)\mathbf{1}_{H_u}(x) + \sum_{u \in H_{\mathrm{deep}}} d_u \tau_u(x)\mathbf{1}_{H_u}(x) + \sum_{\mathcal{R}_2^{\mathrm{hi}} \cup \mathcal{R}_3^{\mathrm{hi}} \cup \mathcal{R}_4^{\mathrm{hi}}} g_{\bullet}(x) \equiv 0 \pmod{\varpi^3},
$$
where every subtracted piece $d_u\tau_u\mathbf{1}_{H_u}$ and $g_\bullet$ is a quadratic exponential on an affine subflat of $\mathbb{F}_2^n$ with coefficient in $\varpi^{-(e_{\mathrm{sh}}+2)} R$ (valuation depth $\le e_{\mathrm{sh}} + 2$). The total number of rank-1 pieces outside $U_{\le T_*}$ is at most
$$
R_{\mathrm{deep}}(e_{\mathrm{sh}}) := |H_{\ge e_{\mathrm{sh}}+3}| + |\mathcal{R}_2^{\mathrm{hi}}| + |\mathcal{R}_3^{\mathrm{hi}}| + |\mathcal{R}_4^{\mathrm{hi}}, \text{pieces}|.
$$
In particular, when $\beta_1(\mathcal{H}_{234}) = 0$ and there are no boundary-shell high-hull 3-cells or 4-cells in $\{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$, **all** high-hull 3-cells and 4-cells across all shells $\ge e_{\mathrm{sh}}+3$ contribute **zero** additional pieces ($|\mathcal{R}_3^{\mathrm{hi}}| = |\mathcal{R}_4^{\mathrm{hi}}| = 0$).

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Gap: undefined $c_0(x)$; mod $\varpi^3$ where route is exact; residual loci omitted
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; undefined $c_0(x)$, residual loci omitted, telescoping not supplied.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3087 to S3929, S3930, S3931, S3090 to S3931.
- 2026-10-31 attacks/round38-prove/P03-report.md: $c_0(x)$ undefined, stated on the layer only, residual loci omitted; the shifted telescoped web is S4342, its slicing form S4343; depth fails only at Type (4) Hadamard atoms.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q06.md` confirmed the rejection of the sealed text.
