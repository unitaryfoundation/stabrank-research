---
id: S2889
aliases: [S2889]
kind: theorem
title: Outer-branch-free additive hub-coverage decomposition and outside-layer discrepancy confinement
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S2422, S2880, S2882, S2883]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S2887, S2888, S2890, S4044]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-5, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, additive-hub-bound, discrepancy-splitting, outside-layer, round31]
superseded_by: S3883
statement_sha: f73629539e40ac93
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, and decompose the active discrepancy locus $\Delta_3(H_{\mathrm{deep}})$ of [[S2880]] into $\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}}) := \Delta_3(H_{\mathrm{deep}}) \cap \Lambda_k$ and $\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}}) := \Delta_3(H_{\mathrm{deep}}) \setminus \Lambda_k$. Then:
1. **(In-Layer vs. Outside-Layer Discrepancy Split):**
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \big|\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}})\big| + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k).$$
2. **(Outer-Branch-Free Additive Bound Over Any $B$ Core-Regular Hubs):** For any $B \ge 1$ core-regular affine subflats $A_*^{(1)}, \dots, A_*^{(B)} \subseteq \mathbb{F}_2^n$ (of arbitrary codimensions $n - \dim A_*^{(b)}$, satisfying the hypotheses of [[S2883]](2)) and $\Delta_{3, \mathrm{rem}}^{\mathrm{in}} := \Delta_3^{\mathrm{in}}(H_{\mathrm{deep}}) \setminus \bigcup_{b=1}^B A_*^{(b)}$,
   $$\big|\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}})\big| \le \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}\big| + \sum_{b=1}^B |L(A_*^{(b)})| \cdot D_k(T_*) + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k),$$
   $$\binom{n}{k} \le \left(|L| + \sum_{b=1}^B |L(A_*^{(b)})|\right) D_k(T_*) + \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}\big| + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k) + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k) \le (B + 1) M \cdot D_k(T_*) + \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}\big| + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k) + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k).$$
3. **(Outside-Layer Discrepancy Confinement at $e_{\mathrm{sh}} = 0$):** At $e_{\mathrm{sh}} = 0$, every flat-closed cell $C_T^H \setminus U_{\le T_*}$ ($3 \le |T| \le \mu_0$) whose proper supersets have dimension $\le d_{\mathrm{cut}}^{\mathrm{SL}}(|T|+1)$ and that satisfies $\dim A_T > d_{\mathrm{cut}}^{\mathrm{SL}}(|T|)$ has $g_T^H \equiv 0$ on $A_T$ by [[S2422]](2) and [[S2882]](3), so $\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ is confined to intersection flats of dimension $\le d_{\mathrm{cut}}^{\mathrm{SL}}(3)$.

## Description

Demonstrates that because $h_S(k) = |S|$ for $S \subseteq \Lambda_k$, the in-layer points of any $B$ core-regular heavy hubs $A_*^{(1)}, \dots, A_*^{(B)}$ can be bounded directly on each $A_*^{(b)}$ via [[S2883]](2) and summed over $b = 1, \dots, B$ with purely linear overhead $(B+1)M D_k(T_*)$, without branching into outer cosets and completely independent of $\mathrm{codim}_{\mathbb{F}_2^n}(A_*^{(b)})$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 5.3 (Theorem 5.3).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X2.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X2.md`): Wrong. (3) false: R12's example holds at $n=64$, $k=2$: $E_0\setminus\Lambda_2\subseteq\Delta_3^{\mathrm{out}}$, dimension 62 against cutoff 37. (2) false by the $n=12$ example. (1) stands. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: clause (3) false, R12's S3026 example, $E_0\setminus\Lambda_k\subseteq\Delta_3^{\mathrm{out}}$ on a flat of dimension $n-2$; clause (2) inherits S2883(2); Evidence in attacks/round35-repair/referee-R12.md.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: keeps superseded_by S3883; S4044 is the form with $(B+1)M$; (1) has no user left, so no card.
