---
id: S3276
title: General mu_0-Level Ambient Zero-Dilution Slicing for All Odd k > 2 mu_0
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [dicke, general-k, ambient-subflat, zero-dilution, inductive-telescoping, higher-overlaps]
uses: [S0620, S2940, S2944, S3260, S3621, S3623, S3626, S3840]
related: [S0023, S0045, S0622, S3105, S4333, S3624]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S4333
statement_sha: 32f504dd8b318ceb
---

## Statement

Let $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ and let $k \ge 2\mu_0 + 1$ be odd. Under the inductive telescoping ambient web $\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})}$ (`S3263`) at shallow cutoff $e_{\mathrm{sh}} \ge 0$:
1. **(Zero-dilution ambient elimination up to $\mu_0$):** Every $m$-cell phase atom $\Omega_{T,a}^\circ$ ($3 \le m \le \mu_0$) with $\dim A_{T,a} > T_*(e_{\mathrm{sh}} + m - 1)$ (where $T_*(e) = a_N - 1 + \lceil \frac{k}{2}(e+3)\rceil$) is eliminated at zero degree-$k$ closure cost and zero $\varpi$-adic dilution.
2. **(Single-flat covering and $\tilde{\Omega}(n^{k/\mu_0})$ reduction to $\mathrm{Ov}_{\mu_0+1}$):** Every surviving $m$-cell ($3 \le m \le \mu_0$) has ambient flat dimension
   $$\dim A_T \le T_*(e_{\mathrm{sh}} + m - 1) + m - 1$$
   and is covered by the **single intersection flat $A_T$** of weight-$k$ Dicke capacity $D_k(\dim A_T) \le \binom{\dim A_T}{k}$. Consequently, for $a_N, e_{\mathrm{sh}} \le O(\log n)$, the union of all surviving $m$-cells for $3 \le m \le \mu_0$ has total weight-$k$ Dicke capacity at most
   $$\sum_{m=3}^{\mu_0} \binom{M}{m} \binom{T_*(e_{\mathrm{sh}}+m-1) + m - 1}{k} = o\left(\binom{n}{k}\right) \quad \text{whenever } M = o\bigl(n^{k/\mu_0} / (\log n)^{k/\mu_0}\bigr),$$
   reducing the super-quadratic stabilizer rank bound $\chi_{\mathrm{odd}}(\mathcal{D}_n^k) \ge \tilde{\Omega}(n^{k/\mu_0}) = \omega(n^2)$ solely to the subcompleteness of $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}$.

## Proof Summary

By `S3263(1)-(2)`, for $3 \le m \le \mu_0 \le 8$, the telescoped coefficient $\widetilde{D}_{T,a}^{(m)}$ has depth $\le e_{\mathrm{sh}} + m - 1$ with zero $\varpi$-adic dilution. Since $\mathrm{codim}_{A_T}(A_{T,a}) \le m - 1$, any $m$-cell with $\dim A_T \ge T_*(e_{\mathrm{sh}} + m - 1) + m$ has $\dim A_{T,a} > T_*(e_{T,a})$ for all $a \in W_T^{\mathrm{act}}$ and is completely eliminated. Each surviving $m$-cell has $\Omega_T^\circ \subseteq A_T$ with $\dim A_T \le T_*(e_{\mathrm{sh}} + m - 1) + m - 1$, and summing $D_k(\dim A_T)$ (`S0620`) over $\binom{M}{m}$ tuples gives the stated bound. See Theorem 8.2 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: $e_{T,a}\le e_{\mathrm{sh}}+m-1$ for $m\ge5$ uncarded
- 2026-10-30 attacks/round35-repair/succ-01-report.md: stays stated; depth $e_{\mathrm{sh}}+m-1$ unproved at $m=4,6$, in-layer subcompleteness; S3624 is the sound general-$\mu_0$ slicing.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 The closure step is the per-piece form, S3621, already in uses; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Web of S3263 not exact off the layer; depth $e_{\mathrm{sh}}+m-1$ false at $m=4$; $D_k\le\binom{\cdot}{k}$ false; slicing is S3624, caps and count S4333; see attacks/round38-prove/P02-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q03.md` confirmed the rejection of the sealed text.
