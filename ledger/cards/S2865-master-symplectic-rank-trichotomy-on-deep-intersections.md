---
id: S2865
aliases: [S2865]
kind: theorem
title: Master symplectic-rank trichotomy on deep intersections for fixed-k Dicke states
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0065, S2140, S2240, S2242, S2340, S2342, S2400, S2401, S2402, S2403, S2420, S2524, S2860, S2861, S2862, S2863, S2864, S0052]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S4155]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4155
tags: [symplectic-rank-trichotomy, code-merging, isotropic-dimension-drop, 4-overlap-cascade, dicke-state, fixed-k, round31]
statement_sha: 765918f195dce7d9
---

## Statement

Fix $k \ge 3$ (specifically $k \in \{3, 5\}$), let $\sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with dimension cutoff $T_* = a_2 - 1 + \lceil 5k/2 \rceil$, and let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$, or $E \ge 3$ at $e_{\mathrm{sh}} = 0$) be $\varpi^3$-normalized deep pieces with intersection $A_{12} = A_{l_1} \cap A_{l_2}$ of dimension $d_{12} \ge T_* + \lceil\log_2(16 M)\rceil + 4$ and relative symplectic rank $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$. Fix any integer rank threshold $R_0 \ge 1$. Then at least one of the following three structural regimes holds:
1. **(Regime I — Bounded Symplectic Rank $0 \le r_{12} \le R_0$: Code Merging and Lagrangian Subflat Splitting):**
   The Sinha–Lovitz merged stabilizer code $\mathcal{C}(s_{l_1}, s_{l_2})$ has dimension at most $2^{c(l_1, l_2) + c(l_2, l_1) + 2R_0 + 3}$, and by [[S2524]](1) the intersection flat $A_{12}$ partitions into $2^{r_{12}} \le 2^{R_0}$ disjoint isotropic affine subflats $A_{12, u}$ ($u \in \mathbb{F}_2^{r_{12}}$) of dimension $d_{12} - r_{12} \ge d_{12} - R_0$ on each of which $\beta_{12}$ is purely affine-linear, reducing $(s_{l_1}, s_{l_2})|_{A_{12, u}}$ to the $r_{12} = 0$ flat-coset structure of [[S2864]].
2. **(Regime II — High Symplectic Rank $r_{12} > R_0$ with Isotropic 3-Cell Dimension Collapse):**
   At least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ is covered by $\operatorname{Ov}_4$-avoiding 3-cells $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ ($l_3 \in H_{=E-1} \cup H_{=E-2}$), every one of which is an isotropic subflat satisfying the large dimension drop
   $$\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} > R_0 \qquad \bigl(\dim A_{123} \le d_{12} - r_{12} < d_{12} - R_0\bigr),$$
   and $|H_{=E-1}| + |H_{=E-2}| \ge 2^{r_{12} - 3} > 2^{R_0 - 3}$. In particular, Regime II is impossible whenever $R_0 \ge \lceil\log_2 M\rceil + 3$.
3. **(Regime III — High Symplectic Rank $r_{12} > R_0$ Forcing Massive 4-Way Overlap Cascade):**
   There exists $l_3 \in H_{=E-1} \cup H_{=E-2}$ with $\mathrm{codim}_{A_{12}}(A_{123}) \le \min(r_{12} - 1, \lceil\log_2 M\rceil + 3)$ on which the quadric-atom obstruction ([[S2861]]–[[S2862]]) forces at least $\frac{1}{8}|A_{123}|$ points of $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ into $\operatorname{Ov}_4(H_{\mathrm{deep}})$, producing a 4-tuple $J = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ with $\mathrm{codim}_{A_{12}}(A_J) \le 2\lceil\log_2 M\rceil + 6$.

## Description

Synthesizes the symplectic phase-rank and quadric-atom covering obstruction theory ([[S2860]]–[[S2864]]) with Sinha–Lovitz code merging ([[S2340]]) and Lagrangian subflat splitting ([[S2524]]) at fixed $k \in \{3, 5\}$. On any high-dimensional equal-valuation deep intersection $A_{12}$, either $r_{12} \le R_0$ is small (allowing code merging of dimension $\le 2^{c_1+c_2+2R_0+3}$ and splitting into $\le 2^{R_0}$ quadratic-free subflats), or $r_{12} > R_0$ is large and every $\operatorname{Ov}_4$-avoiding 3-cell must drop dimension by at least $r_{12} > R_0$ (impossible once $R_0 \ge \lceil\log_2 M\rceil + 3$), or else $A_{123}$ is non-isotropic and cascades at least $\frac{1}{8}|A_{123}|$ of its outside-layer points into 4-way deep overlaps $\operatorname{Ov}_4(H_{\mathrm{deep}})$.

## Evidence

Proved in `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md` Section 5.2 (Theorem 5.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N13.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 29.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route 29 names S2520 only in its focus line; proofs use S2340, S2522, S2524.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 29 Thm 5.2 names only the spanning-tree drop of S2345, which is S4061.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N13.md`): Wrong. Not exhaustive: all deep pieces at depth 3 with $r_{12}=2>R_0=1$ leaves no $l_3$, so no regime holds. Regime I's partition also fails at $r_{12}=0$, $\beta_{12}=x_1x_2$. |
- 2026-10-30 The disjunction fails, $n=64$ (attacks/round36-referee/referee-N13.md); the conditional clauses stand in S4155; $a_2$ comes from S0052; attacks/round36-referee/Z8-report.md.
