---
id: S3271
title: Unconditional Fixed k=7 Ambient-Pruned Ov_4 Slicing and Ov_5 Forcing
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, k7, ambient-subflat, zero-crosstalk, 4-cells, ov5-forcing, super-quadratic]
uses: [S0052, S0620, S2940, S3101, S3102, S3260, S3261, S3262, S3264, S3265, S3266, S3267, S3844]
related: [S0023, S0622, S3103, S3273]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3625
statement_sha: 583f8e6f73ad3577
---

## Statement

Let $k = 7$ and $e_{\mathrm{sh}} = 0$, so $H_{\mathrm{deep}} = H_{\ge 3}$ has $M = |H_{\ge 3}|$ deep hubs, $T_*^{(3)} = T_*(2) = a_N + 17$, and $T_*^{(4)} = T_*(3) = a_N + 20$ (or $a_N + 24$ in the conservative un-halved convention of `S3101`). Fix any triple-hub dimension cutoff $d_3^* \ge T_*^{(4)} + 2$. On each Dicke witness component $S_t \subseteq \Lambda_7 \setminus \{0^n\}$, the ambient-modified web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ (with reduced-equation 4-cell subflats $\widetilde{A}_{T,a}$) satisfies $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) \equiv 1 \pmod{\varpi}$ at every point $x \in S_t$ outside the union of three residual sets:

1. **(Low-flat and low-triple-hub union $U_{\le d_3^*}^{(3)}$):** The union of the original low pieces $U_{\le a_N+17}$ and at most $\binom{M}{3}$ intersection 3-flats $A_S$ ($S \in \binom{H_{\ge 3}}{3}$, $\dim A_S \le d_3^*$), which absorbs **all surviving 3-cells** ($\dim A_{123} \le a_N + 18$) and **all low-triple 4-cells** ($\min_{S \in \binom{T}{3}} \dim A_S \le d_3^*$), with total weight-7 Dicke capacity at most
   $$\bigl|U_{\le d_3^*}^{(3)} \cap \Lambda_7\bigr| \le |U_{\le a_N+17} \cap \Lambda_7| + \binom{M}{3}\binom{d_3^*}{7};$$
2. **(Ambient-low high-triple jump 4-cell union $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}}$):** The union of punctured 4-cells $\Omega_T^\circ$ ($T \in \binom{H_{\ge 3}}{4}$) that simultaneously satisfy:
   - $\dim A_S > d_3^*$ for all four subtriples $S \in \binom{T}{3}$; and
   - $\dim A_{1234} \le T_*^{(4)} + 2$ ($= a_N + 22$ or $a_N + 26$) if $T$ is an $H_4$ 4-oval with $d_1 \ge 5$, $\dim A_{1234} \le a_N + 19$ if $T$ is non-$H_4$ with $d_1 \ge 4$, and $\dim A_{1234} \le a_N + 18$ if $T$ is Type $(2+2)$ or $(2+1+1)$ with $d_1 \ge 4$;
   where each such surviving jump 4-cell $\Omega_T^\circ$ is covered by a **single affine flat** $H_T^{\mathrm{lock}} \subseteq A_{1234}$ of dimension $\le \dim A_{1234}$;
3. **(The 5-deep-hub overlap locus):** $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le a_N+17}$.

In particular, for $M = o(n^{7/3}/\log n)$ and $d_3^* = \Theta(\log n)$, the entire union $U_{\le d_3^*}^{(3)}$ of all low flats, all 3-cells, and all low-triple 4-cells has weight-7 Dicke capacity $o(\binom{n}{7})$.

## Proof Summary

Specialize `S3261`, `S3262`, `S3264`, `S3265`, `S3266`, and `S3267` to $k=7, e_{\mathrm{sh}}=0$. Every 3-cell with $\dim A_{123} \ge a_N + 19$ and every 4-cell whose ambient intersection flat dimension $\dim A_{1234}$ exceeds the stated upper bounds in (2) is eliminated at zero degree-7 closure cost, while every surviving 3-cell and every low-triple 4-cell lies in $A_S$ for some triple $S$ with $\dim A_S \le d_3^*$. See Theorem 7.1 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Overclaimed: 3-cell cap $a_N+18$ (route $+19$, correct $T_*^{(3)}+2$); case split omits $\delta=1$ non-$H_4$ and $d_1\le4$ $H_4$ cells, so the three residual sets do not exhaust $S_t$; inherits S3261
- 2026-10-30 attacks/round35-repair/succ-01-report.md: $\equiv1$ mod $\varpi$ on $S_t$ is the wrong exactness and $H_{\ge3}$ at $e_{\mathrm{sh}}=0$ mismatches; S3625 exhausts by construction.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2947 re-pointed to S3844.
