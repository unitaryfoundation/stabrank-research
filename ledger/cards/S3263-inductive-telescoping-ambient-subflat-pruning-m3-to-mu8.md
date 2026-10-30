---
id: S3263
title: Inductive Telescoping Ambient Subflat Web Pruning from m=3 to mu_0<=8
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [dicke, general-k, ambient-subflat, zero-crosstalk, inductive-telescoping, zero-dilution]
uses: [S0052, S2940, S2944, S3260, S3261, S3262, S3840]
related: [S0045, S0622, S3105]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3623
statement_sha: 5201ebacb8dcb97b
---

## Statement

Let $k \ge 3$ be odd and let $\mu_0 \in \{3, 4, \dots, 8\}$. Define inductively for $m = 3, 4, \dots, \mu_0$, $T \in \binom{H_{\mathrm{deep}}}{m}$, and $a \in W_T^{\mathrm{act}}$ the telescoped coefficient
$$\widetilde{D}_{T,a}^{(m)} := \bigl(1 - c_{T,a}^{(2)}\bigr) - \sum_{r=3}^{m-1} \sum_{\substack{S \in \binom{T}{r} \\ \dim A_{S,a|_S} > T_*(e_{S,a|_S})}} \widetilde{D}_{S,a|_S}^{(r)}, \qquad e_{T,a} := \max\bigl(0,\, -v_\varpi(\widetilde{D}_{T,a}^{(m)})\bigr),$$
and define the $\mu_0$-level ambient telescoping web
$$\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})} := \widetilde{G}_H^{(2)} + \sum_{m=3}^{\mu_0} \sum_{T \in \binom{H_{\mathrm{deep}}}{m}} \sum_{\substack{a \in W_T^{\mathrm{act}} \\ \dim A_{T,a} > T_*(e_{T,a})}} \widetilde{D}_{T,a}^{(m)} \mathbf{1}_{A_{T,a}}.$$
Then:
1. **(Zero $\varpi$-adic dilution):** For every $3 \le m \le \mu_0 \le 8$, $\widetilde{D}_{T,a}^{(m)} \in \mathbb{Z}[\varpi] \cdot \varpi^{-(e_{\mathrm{sh}}+m-1)}$, so $e_{T,a} \le e_{\mathrm{sh}} + m - 1$ with zero $\varpi$-adic dilution.
2. **(Exact ambient telescoping outside $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$):** Outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, $\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})}(x) = 1$ holds identically on every $m$-cell phase atom $\Omega_{T,a}^\circ$ ($3 \le m \le \mu_0$) with $\dim A_{T,a} > T_*(e_{T,a})$ at zero degree-$k$ closure cost.
3. **(Top-level reduced-equation promotion at $m = \mu_0$):** At the top level $m = \mu_0$, replacing $\mathbf{1}_{A_{T,a}}$ by the reduced-equation ambient subflat indicator $\mathbf{1}_{\widetilde{A}_{T,a}}$ from `S3260(2)` preserves exact zero crosstalk outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ and eliminates every top-level phase atom $\Omega_{T,a}^\circ$ with $\dim \widetilde{A}_{T,a} > T_*(e_{T,a})$.

## Proof Summary

By `S2944(2)`, $c_{T,a}^{(2)} \in \mathbb{Z}[\varpi] \cdot \varpi^{-(e_{\mathrm{sh}}+m-1)}$ for all $3 \le m \le 8$, giving (1) by induction on $m$. For any $x \in \Omega_{T_0,a_0}^\circ$ with $|T_0| = m \le \mu_0$, `S3260(1)` and `S2940(3)` imply that for each $3 \le r \le \mu_0$, the only pairs $(S,b)$ with $|S|=r$ and $x \in A_{S,b}$ are $S \subseteq T_0$ ($r \le m$) with $b = a_0|_S$, so the lower levels telescope identically. At the top level $m = \mu_0$, no level $m' > \mu_0$ is present outside $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, and `S3260(2)` shows $\mathbf{1}_{\widetilde{A}_{T,a}}$ agrees pointwise with $\mathbf{1}_{A_{T,a}}$ outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$. See Theorem 4.2 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: (2),(3) correct; (1) denominators attributed to S2944(2) (Kraft sum rule), unproved for $m\ge4$
- 2026-10-30 attacks/round35-repair/succ-01-report.md: same web as S3262; depth $e_{\mathrm{sh}}+m-1$ unproved because S2944(2) is a Kraft rule; S3623 gives the Smith depth.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
