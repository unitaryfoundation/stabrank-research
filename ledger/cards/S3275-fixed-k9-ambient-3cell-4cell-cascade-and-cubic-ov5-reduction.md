---
id: S3275
title: Fixed k=9 Ambient 3-Cell and 4-Cell Cascade and Cubic Ov_5 Reduction
kind: theorem
status: deprecated
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, k-9, ambient-subflat, zero-dilution, 4-cells, cubic-rank, ov5-reduction]
uses: [S0620, S2944, S3260, S3267, S3621, S3623, S3626]
related: [S0023, S0045, S0622, S3625]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3625
statement_sha: aa6e6db6ef8bfaef
---

## Statement

Let $k = 9$ and $e_{\mathrm{sh}} = 0$ ($H_{\mathrm{deep}} = H_{\ge 3}$, $M = |H_{\ge 3}|$).
1. **(Zero-dilution ambient thresholds at $k=9$):** Under the ambient telescoping web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$, the per-piece dimension thresholds (`S3261`, `S3263`) at $k=9$ are
   $$T_*^{(3)} = T_*(2) = a_N + 22 \quad (\text{for 1-flats, 3-cells, and all non-}H_4\text{ 4-cells}),$$
   $$T_*^{(4)} = T_*(3) = a_N + 26 \quad (\text{or } a_N + 31 \text{ in the un-halved convention, for } H_4\text{ 4-cells}),$$
   improving on the diluted threshold $T_*(4) = a_N + 40$ of `S3105` by $9$ to $18$ dimensions.
2. **(Single-flat ambient-low covering at $M = o(n^{9/4} / (\log n)^{9/4})$):** By `S3266`, every surviving 3-cell is covered by a single flat $H_S^{\mathrm{lock}} \subseteq A_{123}$ of dimension $\le T_*^{(3)} + 1$, and every surviving 4-cell is covered by a single flat $H_T^{\mathrm{lock}} \subseteq A_{1234}$ of dimension $\le T_*^{(4)} + 2$ (removing the factor of $8$ in $8\binom{M}{4}$ from `S3105`). Thus the total weight-9 Dicke capacity of all surviving 3-cells and 4-cells is at most
   $$\binom{M}{3} D_9(T_*^{(3)}+1) + \binom{M}{4} D_9(T_*^{(4)}+2) = o\left(\binom{n}{9}\right) \quad \text{whenever } M = o\bigl(n^{9/4} / (\log n)^{9/4}\bigr),$$
   reducing $\chi_{\mathrm{odd}}(\mathcal{D}_n^9) \ge \tilde{\Omega}(n^{9/4})$ solely to the subcompleteness of $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le T_*^{(3)}}$.
3. **(Cubic $\tilde{\Omega}(n^3)$ upgrade via low-triple absorption):** Fix $d_3^* = \Theta(\log n) \ge T_*^{(4)} + 2$. By `S3267(1)`, all surviving 3-cells and all low-triple 4-cells ($\mathcal{T}_4^{\mathrm{low}\text{-}3}$) are covered by $\le \binom{M}{3}$ triple flats of dimension $\le d_3^*$, with total weight-9 Dicke capacity $\le \binom{M}{3}\binom{d_3^*}{9} = o(\binom{n}{9})$ for all $M = o(n^3 / (\log n)^3)$. Consequently, if $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}} \cup (\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le T_*^{(3)}})$ is subcomplete on $\Lambda_9$, then $\chi_{\mathrm{odd}}(\mathcal{D}_n^9) \ge \tilde{\Omega}(n^3)$.

## Proof Summary

Combine `S3261`, `S3263`, `S3264`, `S3266`, and `S3267` at $k=9, e_{\mathrm{sh}}=0$. Since $9/4 = 2.25 > 2$ and $9/3 = 3$, the $\binom{M}{4} D_9(O(\log n))$ union bound is $o(\binom{n}{9})$ up to $M \ll n^{9/4}/(\log n)^{9/4}$, and the low-triple $\binom{M}{3} D_9(O(\log n))$ union bound is $o(\binom{n}{9})$ up to $M \ll n^3/(\log n)^3$. See Theorem 8.1 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Minor: thresholds verified; (3) conditional on an uncarded prose hypothesis Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-01-report.md: proved to stated; depth $e_{\mathrm{sh}}+3$ and $H_{\ge3}$ mismatch in (1), subcomplete must be Hilbert; S3625 at $k=9$ is the sound inequality.
- 2026-10-30 attacks/round35-repair/W2-D-report.md: S2942, S2947 entries dropped; S2942 is only a comparison baseline, S2947 is reached through S3267(1); card stays conditional on S3261-S3267.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3105 entry dropped; S3275 only compares thresholds.
- 2026-10-30 $k=9$: the closure step is the per-piece form, S3621, already in uses; attacks/round36-referee/Y1-report.md.
- 2026-10-31 attacks/round38-prove/P01-report.md: $e_{\mathrm{sh}}=0$ and $H_{\ge3}$ conflict and give different thresholds; $\chi_{\mathrm{odd}}$, subcomplete undefined; S3625 at $k=9$ is the sound inequality, its Hilbert rates $n^{9/4}$, $n^3$ are in the note.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q02.md` confirmed the rejection of the sealed text.
