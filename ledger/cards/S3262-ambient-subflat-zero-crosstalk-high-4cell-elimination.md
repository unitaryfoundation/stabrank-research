---
id: S3262
title: Ambient Subflat Zero-Crosstalk Elimination of High 4-Cells
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, zero-crosstalk, 4-cells, telescoping-web]
uses: [S0052, S2940, S2941, S3000, S3260, S3261, S3840]
related: [S0622, S2107, S3101, S3102, S3103]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3623
statement_sha: be7bc037b9c0137b
---

## Statement

Let $k \ge 5$ be odd and let $e_{\mathrm{sh}} \ge 0$. For each deep 3-cell $S \in \binom{H_{\mathrm{deep}}}{3}$ and $b \in W_S^{\mathrm{act}}$, let $D_{S,b}^{(3)} := 1 - c_{S,b}^{(2)}$ with depth $e_{S,b} := \max(0, -v_\varpi(D_{S,b}^{(3)})) \le e_{\mathrm{sh}} + 2$. For each deep 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ and $a \in W_T^{\mathrm{act}}$, let $D_{T,a}^{(4)} := 1 - c_{T,a}^{(2)}$ and define the telescoped 4-cell coefficient
$$\widetilde{D}_{T,a}^{(4)} := D_{T,a}^{(4)} - \sum_{\substack{S \in \binom{T}{3} \\ \dim A_{S,a|_S} > T_*(e_{S,a|_S})}} D_{S,a|_S}^{(3)}, \qquad e_{T,a} := \max\bigl(0,\, -v_\varpi(\widetilde{D}_{T,a}^{(4)})\bigr) \le e_{\mathrm{sh}} + 3.$$
Define the ambient-subflat 3-cell and 4-cell modified web
$$\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) := \widetilde{G}_H^{(2)}(x) + \sum_{S \in \binom{H_{\mathrm{deep}}}{3}} \sum_{\substack{b \in W_S^{\mathrm{act}} \\ \dim A_{S,b} > T_*(e_{S,b})}} D_{S,b}^{(3)} \mathbf{1}_{A_{S,b}}(x) + \sum_{T \in \binom{H_{\mathrm{deep}}}{4}} \sum_{\substack{a \in W_T^{\mathrm{act}} \\ \dim A_{T,a} > T_*(e_{T,a})}} \widetilde{D}_{T,a}^{(4)} \mathbf{1}_{A_{T,a}}(x).$$
Then:
1. **(Zero degree-$k$ closure cost):** Every indicator $\mathbf{1}_{A_{S,b}}$ and $\mathbf{1}_{A_{T,a}}$ is supported on a true affine subflat of $\mathbb{F}_2^n$ of dimension $> T_*(e_{S,b})$ and $> T_*(e_{T,a})$, respectively, so by `S3261` it contributes $\equiv 0 \pmod{\varpi^{e_{\max}+1}}$ to the degree-$k$ closure pairing outside $U_{\le T_*^{(3)}}$.
2. **(Zero horizontal and vertical crosstalk outside $\mathrm{Ov}_5(H_{\mathrm{deep}}) \cup U_{\le T_*^{(3)}}$):** On $(\Lambda_k \setminus \{0^n\}) \setminus (U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}}))$, $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) \equiv 1 \pmod{\varpi}$ holds on all 1-cells and 2-cells, equals $1$ identically on every 3-cell phase atom $\Omega_{S,b}^\circ$ with $\dim A_{S,b} > T_*(e_{S,b})$, leaves low 3-cell atoms unchanged, and equals $1$ identically on every 4-cell phase atom $\Omega_{T,a}^\circ$ with $\dim A_{T,a} > T_*(e_{T,a})$.
3. **(Unconditional elimination independent of $\dim F_*(T,a)$):** Every 4-cell phase atom $\Omega_{T,a}^\circ$ with $\dim A_{T,a} > T_*(e_{T,a})$ is eliminated from the residual exceptional locus unconditionally, regardless of its punctured interior subcube dimension $\dim F_*(T,a)$.

## Proof Summary

By `S3260(1)` at $m=3$ and $m=4$, outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$, any point $x$ with $|T_{\mathrm{deep}}(x)| = 3$ lies in a unique $A_{S_0,b_0}$ and in no 4-cell flat $A_T$, while any point $x$ with $|T_{\mathrm{deep}}(x)| = 4$ lies in a unique 4-cell subflat $A_{T_0,a_0}$ and (by functorial restriction `S2940(3)`) in $A_{S,b}$ if and only if $S \in \binom{T_0}{3}$ and $b = a_0|_S$. The 3-cell sum on $\Omega_{T_0,a_0}^\circ$ therefore cancels the subtracted sum in $\widetilde{D}_{T_0,a_0}^{(4)}$ identically, yielding $c_{T_0,a_0}^{(2)} + D_{T_0,a_0}^{(4)} = 1$. See Theorem 4.1 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: (2) telescoping verified; (1) zero closure cost rests on S3261; $e_{T,a}\le e_{\mathrm{sh}}+3$ uncarded
- 2026-10-30 attacks/round35-repair/succ-01-report.md: constant $D\mathbf 1_{A}$ is not exact off the layer and $c^{(2)}_{S,b}$ is not constant; S3623 is the phase form.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
