---
id: S3277
title: Fixed k=5 Ambient 3-Cell and 4-Cell Pruning and Leader-Pair Ov_5 Reduction
kind: theorem
status: deprecated
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, k5, ambient-subflat, leader-pair, 4-cells, ov5-reduction, beyond-quadratic]
uses: [S0620, S2940, S3000, S3260, S3265, S3621, S3623, S3626, S3844]
related: [S0023, S2107, S4334, S4332]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S4334
statement_sha: 443bf070ded73e47
---

## Statement

Let $k = 5$, let $e_{\mathrm{sh}} \ge 0$, and let $T_*^{(3)} = a_N + 12 + \lfloor 2.5 e_{\mathrm{sh}} \rfloor$ and $T_*^{(4)} = a_N + 14 + \lfloor 2.5 e_{\mathrm{sh}} \rfloor$. Applying the ambient telescoping web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ with reduced-equation 4-cell subflats (`S3264`, `S3265`) and leader-pair grouping (`S2947(2)`) at pair-flat cutoff $d_2^* = \Theta(\log n)$:
1. **(Ambient dimension caps on surviving 3-cells and 4-cells):** Every surviving 3-cell satisfies $\dim A_{123} \le T_*^{(3)} + 1$, and every surviving 4-cell satisfies $\dim A_{1234} \le T_*^{(4)} + 2$ (and $\le T_*^{(3)} + 2$ if non-$H_4$ with $\delta \ge 2$, $\le T_*^{(3)} + 1$ if Type $(2+2)$ or $(2+1+1)$ with $\delta \ge 2$).
2. **(Complete absorption of all low-pair 3-cells and low-pair 4-cells up to $M = o(n^{5/2} / (\log n)^{5/2})$):** Every surviving 3-cell and every surviving 4-cell that contains at least one hub pair $\{l_i, l_j\} \subset T$ with $\dim A_{l_i,l_j} \le d_2^*$ satisfies $\Omega_T^\circ \subseteq A_T \subseteq A_{l_i,l_j}$, and their union is covered by at most $\binom{M}{2}$ pair flats of dimension $\le d_2^*$ with total weight-5 Dicke capacity at most
   $$\binom{M}{2} \binom{d_2^*}{5} = O\bigl(M^2 (\log n)^5\bigr) = o\left(\binom{n}{5}\right) \quad \text{whenever } M = o\bigl(n^{5/2} / (\log n)^{5/2}\bigr).$$
3. **(Residual locus for $k=5$ beyond-quadratic rank `S2107`):** For $M = o(n^{5/2} / (\log n)^{5/2})$, the entire surviving exceptional locus outside $o(\binom{n}{5})$ low-flat and low-pair points consists solely of:
   - high-pair jump 3-cells ($\dim A_{ij} > d_2^*$ for all 3 pairs, $\dim A_{123} \le T_*^{(3)} + 1$),
   - high-pair jump 4-cells ($\dim A_{ij} > d_2^*$ for all 6 pairs, $\dim A_{1234} \le T_*^{(4)} + 2$), and
   - $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}$.

## Proof Summary

Apply `S3261`, `S3262`, `S3264`, `S3265`, and `S3266` at $k=5$ to eliminate all ambient-high 3-cells and 4-cells, and apply `S2947(2)` together with `S0620` to cover all surviving 3-cells and 4-cells having $\min_{\{i,j\}\subset T} \dim A_{l_i,l_j} \le d_2^*$ by at most $\binom{M}{2}$ flats of dimension $\le d_2^*$. See Theorem 8.3 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Minor: thresholds verified; 3-cell cap off by one Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-01-report.md: proved to stated; 3-cell cap off by one, constant-$D$ web, in-layer residual; clause 2 is S2947 and true.
- 2026-10-30 attacks/round35-repair/W2-D-report.md: S2947 re-pointed to S3844, step is $A_T\subseteq A_{l_il_j}$; S2954 dropped, context only; route's $\binom{d_2^*}5$ is exactly $D_5(d_2^*)$, off by lower-order terms.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S3005 entry dropped; uses edge only.
- 2026-10-30 $k=5$: the closure step is the per-piece form, S3621, already in uses; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Surviving undefined on deprecated webs, 3-cell cap off by one (S3626), Type cap on refuted S3265, $\binom d5$ no capacity; Hilbert form S4334; see attacks/round38-prove/P02-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q04.md` confirmed the rejection of the sealed text.
