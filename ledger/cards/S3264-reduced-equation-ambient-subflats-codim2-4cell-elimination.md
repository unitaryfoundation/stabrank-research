---
id: S3264
title: Reduced-Equation Ambient Subflats and Universal Codimension-2 4-Cell Elimination
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, 4-cells, parity-locking, codimension-2]
uses: [S0052, S2801, S2940, S2943, S2944, S3260, S3261, S3262, S3263]
related: [S0622, S2107, S3101, S3102, S3103]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3626
statement_sha: 336fd3263aa2d2f9
---

## Statement

Let $k \ge 5$ be odd, let $e_{\mathrm{sh}} \ge 0$, and let $T_*^{(3)} = T_*(e_{\mathrm{sh}}+2)$ and $T_*^{(4)} = T_*(e_{\mathrm{sh}}+3)$. Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be any deep 4-cell with intersection flat $A_{1234} = \bigcap_{r=1}^4 A_{l_r}$.

1. **(Universal codimension-2 elimination at depth $e_{\mathrm{sh}}+3$, even when $L_{\mathrm{lock}}$ is non-constant on $A_{1234}$):** Whenever $e_{l_1} \ge e_{\mathrm{sh}} + 3$, at least $r_{\mathrm{lock}} \ge 1$ linear parity equation $L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)$ holds on $\Omega_T^\circ$ (`S2943(2)`). Supporting the 4-cell correction in $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ on the reduced-equation ambient subflats $\widetilde{A}_{T,a} \subseteq A_{1234}$ ($a \in W_T^{\mathrm{lock}}$, $|W_T^{\mathrm{lock}}| \le 4$) from `S3260(2)`, each $\widetilde{A}_{T,a}$ has
   $$\mathrm{codim}_{A_{1234}}(\widetilde{A}_{T,a}) \le 2, \qquad \dim \widetilde{A}_{T,a} \ge \dim A_{1234} - 2,$$
   regardless of whether $L_{\mathrm{lock}}$ is constant or non-constant on $A_{1234}$. Consequently, **every** 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ with
   $$\dim A_{1234} \ge T_*^{(4)} + 3$$
   is completely eliminated outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ at zero degree-$k$ closure cost.

2. **(Depth-adaptive elimination for non-$H_4$ 4-cells at threshold $T_*^{(3)}$):** For every **non-$H_4$ 4-cell** $T$ (92 of the 93 active rank-$\le 4$ subsets of $\mathbb{P}^2(\mathbb{F}_2)$, i.e. any 4-cell whose projective classes are not a 4-oval in general position) and for every 4-cell with $e_{l_4} \le e_{\mathrm{sh}} + 2$, the telescoped 4-cell discrepancy has depth $e_{T,a} \le e_{\mathrm{sh}} + 2$ and threshold $T_*(e_{T,a}) \le T_*^{(3)}$. Consequently, every non-$H_4$ 4-cell with $\dim A_{1234} \ge T_*^{(3)} + 4$ (and every $\delta \ge 2$ non-$H_4$ 4-cell with $\dim A_{1234} \ge T_*^{(3)} + 3$) is completely eliminated outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ at zero degree-$k$ closure cost.

## Proof Summary

When $L_{\mathrm{lock}}(x)$ is non-constant on $A_{1234}$, the 3-equation subflat $A_{T,a}$ has codimension 3 in $A_{1234}$, but dropping $L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)$ produces the 2-equation reduced subflat $\widetilde{A}_{T,a}$ of codimension $\le 2$ in $A_{1234}$. By `S3260(2)` and `S3263(3)` at $\mu_0 = 4$, $\widetilde{A}_{T,a}$ has the exact same punctured intersection $\Omega_{T,a}^\circ$ outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$. Thus $\dim A_{1234} \ge T_*^{(4)} + 3 \implies \dim \widetilde{A}_{T,a} \ge T_*^{(4)} + 1 > T_*(e_{T,a})$. Part (2) combines this with `S3261(2)` and `S2944(1)`. See Remark 5.1 and Theorem 5.2 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: (1) OK modulo S3261; (2) non-$H_4$ depth bound uncarded, Statement/proof name different pieces
- 2026-10-30 attacks/round35-repair/succ-01-report.md: threshold $T_*(e_{\mathrm{sh}}+3)$ unavailable since Hadamard atoms carry $e_{\mathrm{sh}}+4$ (S3622); the web is that of S3262.
