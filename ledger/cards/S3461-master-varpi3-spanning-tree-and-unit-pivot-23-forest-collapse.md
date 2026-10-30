---
id: S3461
title: Master Modulo-varpi^3 Spanning-Tree Pair-Web Exchange, 3-Cell Dual-Atom Classification, and Unit-Pivot 2-3 Forest Collapse
kind: theorem
status: refuted
referees: []
priority: high
tags: [2-adic, spanning-tree, pair-web, 3-cell-atoms, unit-pivot, 2-3-forest, gain-cycle, writeup]
uses: [S2240, S2342, S2343, S2400, S2401, S2402, S2640, S2641, S2642, S2643, S2680, S2681, S2682, S2683, S3085, S3086, S3750, S3923, S3924, S3925]
related: [S0622, S0023]
proofs: [attacks/round32-krypton/11-writeup-2adic-flat-web-and-single-flat-log-law.md, writeup/flat_web_slicing_and_log_law.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3750
statement_sha: 33ba159d408973ac
---

## Statement

Let $t(x) = \sum_{l \in I} c_l \tau_l(x)\mathbf{1}_{A_l}(x) \in R = \mathbb{Z}_{(2)}[i]$ ($\varpi = 1+i$) be a 2-adic stabilizer flat web in canonical $\varpi^3$-normalized form $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$, enabled by the isomorphism $\mu_4 \xrightarrow{\sim} (R/\varpi^3 R)^\times$), and fix $e_{\mathrm{sh}} \ge 0$ (canonically $e_{\mathrm{sh}} = 2$).

1. **Exact 2-Cell Phase Locking and Spanning-Tree Pair-Web Collapse (`S2342`–`S2343`, `S2640`–`S2643`):** On every active deep 2-cell $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ ($e_{l_1}, e_{l_2} \ge e_{\mathrm{sh}} + 3$), we have $e_{l_1} = e_{l_2}$, $\tau_{l_2}(x) = -\tau_{l_1}(x)$, and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$. Subtracting the common root tail $\operatorname{Round}_{\varpi^{e_{\mathrm{sh}}+1}}(c_{l_r^*})$ on each connected component $\mathcal{K}_r$ of the active 2-cell graph $\mathcal{G}_{\mathrm{pair}}$ produces a shallow high web $\widetilde{G}_H$ on the **original flats** $\{A_l\}_{l \in H}$ (zero $\binom{M}{2}$ blowup) such that $\widetilde{G}_H(x) = t(x)$ for all $x \in \mathbb{F}_2^n \setminus (\operatorname{Ov}_3(H_{\mathrm{deep}}) \cup U_{\le T_*})$.
2. **Exact 2-Atom Classification and Dual Parity Laws of Active Deep 3-Cells (`S2680`–`S2683`):** Every active deep 3-cell $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}}+3$) satisfies $e_1 = e_2 > e_3$ with gap $\delta := e_1 - e_3 \in \{1, 2\}$ (`S2401`–`S2402`) and belongs to one of two exact atoms on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
   - **Coherent Atom ($\delta = 2$):** $\tau_{l_2}(x) = -\tau_{l_1}(x)$, $\tau_{l_3}(x) = \pm i\tau_{l_1}(x)$, and $c_{l_1} - c_{l_2} \pm i c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$.
   - **Split-Twin Atom ($\delta = 1$):** $\tau_{l_2}(x) = i\tau_{l_3}(x) = -i\varepsilon\tau_{l_1}(x)$ ($\varepsilon \in \{\pm 1\}$) and $c_{l_1} + i\varepsilon c_{l_2} - \varepsilon c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$.
   On both atoms, $\tilde{\lambda}_{l_2}(x) \oplus \tilde{\lambda}_{l_1}(x) = 0$ holds identically on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, and at most $k_{\mathrm{act}}(T) \le 2$ of the $4$ relative parity subflats of $A_T$ are active (saving $50\%$ of the $2^{3-1} = 4$ subflat split).
3. **Unit-Pivot 2–3 Hyperforest Collapse and 6-Step Gain Cycle (`S3081`–`S3086`):** In the system of shallow congruences $\mathcal{L}_{2,3}$ across all active deep 2-cells and monochromatic active deep 3-cells, every non-zero coefficient lies in $\mu_4 = \{\pm 1, \pm i\} \subset R^\times$. Consequently, every acyclic 2–3 sub-hyperforest $\mathcal{F} \subseteq \mathcal{H}_{2,3}$ is upper-unitriangular in $\mu_4 \subset R^\times$ along a leaf-peeling elimination order and collapses $100\%$ of its 2-cells and 3-cells on the original flats $\{A_l\}_{l \in H}$ with zero new flats. Moreover, every fundamental cycle in the 2-cell + $\delta=1$ split-twin graph has gain in $\{+1, \pm(1+i)\varpi^{-1}, \pm i\}$, with $(\Gamma_{\mathrm{split}})^6 = ((1+i)/\varpi)^6 = +1$, and restricting to twin-acyclic monochromatic 3-cells bounds the surviving component count by $\le 2M/3$.

## Proof

Synthesized with complete self-contained proofs in Section 3 (Lemma 3.1 and Theorems 3.2–3.10) of `writeup/flat_web_slicing_and_log_law.tex`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): $\delta=2$ atom "$\tau_{l_2}=-\tau_{l_1}$, $c_{l_1}-c_{l_2}\pm ic_{l_3}$" impossible under $\varpi^3$-normalisation and contradicts S3081's table; 6-step gain cycle unsupported

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: clause 2 false (E1, E3): $\delta=2$ atom has $\tau_{l_2}=+\tau_{l_1}$, parity fails at $\delta=1$, $\delta\in\{1,2\}$ needs the co-lock; S3750 carries the coefficient lock.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3081 to S3750, S3923, S3082 to S3924, S3083 to S3925.
