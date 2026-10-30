---
id: S3272
title: Shell-Stratified and Shifted-Cutoff Ambient 4-Cell Elimination at k=7
kind: theorem
status: refuted
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [dicke, k7, ambient-subflat, shell-stratified, shifted-cutoff, 4-cells]
uses: [S0052, S0620, S0740, S2260, S3004, S3260, S3261, S3262, S3264, S3265, S3266, S3267, S3271]
related: [S0622, S3103, S3273]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3625
statement_sha: 3550b8944d8d0a7f
---

## Statement

Let $k = 7$, let $e_{\mathrm{sh}} \ge 0$ be any shell-stratified shallow cutoff ($H = H_{\mathrm{sh}} \sqcup H_{\mathrm{deep}}$ with $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\}$ and $M_{\mathrm{deep}} = |H_{\mathrm{deep}}|$), and let $\Delta_3, \Delta_4 \ge 0$ be arbitrary dimension shifts with shifted cutoffs
$$T_3^* := T_*^{(3)}(e_{\mathrm{sh}}) + \Delta_3 = a_N + 17 + \lfloor 3.5 e_{\mathrm{sh}} \rfloor + \Delta_3, \qquad T_4^* := T_*^{(4)}(e_{\mathrm{sh}}) + \Delta_4 = a_N + 20 + \lfloor 3.5 e_{\mathrm{sh}} \rfloor + \Delta_4.$$
Running the ambient telescoping web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ by eliminating 3-cell subflats $A_{S,b}$ with $\dim A_{S,b} > T_3^*$ and reduced-equation 4-cell subflats $\widetilde{A}_{T,a}$ with $\dim \widetilde{A}_{T,a} > T_4^*$:
1. **(Zero degree-7 closure cost at shifted cutoffs):** Since $T_3^* \ge T_*^{(3)}(e_{\mathrm{sh}})$ and $T_4^* \ge T_*^{(4)}(e_{\mathrm{sh}})$, every added ambient subflat has dimension strictly exceeding its per-piece 2-adic closure threshold (`S3261`).
2. **(Shifted dimension cap and Dicke capacity of surviving cells):** Every surviving 3-cell has $\dim A_{123} \le T_3^* + 2$ (and $\le T_3^* + 1$ when $\delta_S \ge 2$), and every surviving 4-cell has $\dim A_{1234} \le T_4^* + 2$ (and $\le T_3^* + 2$ if non-$H_4$ with $\delta_T \ge 2$, $\le T_3^* + 1$ if Type $(2+2)$ or $(2+1+1)$ with $\delta_T \ge 2$). For any triple-hub cutoff $d_3^* \ge T_4^* + 2$, all surviving 3-cells and all low-triple 4-cells are absorbed into $\le \binom{M_{\mathrm{deep}}}{3}$ flats of dimension $\le d_3^*$, leaving only high-triple jump 4-cells with $\dim A_{1234} \le T_4^* + 2$ and $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}(e_{\mathrm{sh}})}$.

## Proof Summary

In `S3262` and `S3263`, the telescoping definition of $\widetilde{D}_{T,a}^{(4)}$ subtracts precisely those 3-cell terms $S \in \binom{T}{3}$ that were included in the 3-cell sum (namely $\dim A_{S,a|_S} > T_3^*$). Hence exact vertical cancellation on $\Omega_{T,a}^\circ$ holds for any choice of cutoffs $T_3^* \ge T_*^{(3)}(e_{\mathrm{sh}})$ and $T_4^* \ge T_*^{(4)}(e_{\mathrm{sh}})$, extending `S3004` from 3-cells to 4-cells. See Section 7.1 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): $T_*^{(4)}(e_{\mathrm{sh}})$ formula wrong for odd $e_{\mathrm{sh}}$; absorption condition fails when $\Delta_3>\Delta_4+3$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-01-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-01-report.md: ceiling $T_*$ replaces the floor formula and S3625 takes $d\ge\max(T_3+2,T_4+3)$, repairing absorption for $\Delta_3>\Delta_4+3$.
