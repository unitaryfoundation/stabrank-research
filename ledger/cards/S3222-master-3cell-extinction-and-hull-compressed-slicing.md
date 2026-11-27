---
id: S3222
kind: theorem
title: "Master 3-cell extinction and hull-compressed layer-slicing synthesis on Ov_3(H_deep) at fixed k >= 3"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S2342, S2343, S2401, S2402, S2620, S2643, S2681, S2682, S2784, S2820, S2821, S2824, S2825, S2840, S2841, S2842, S2844, S2861, S2862, S2880, S3220]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S4143]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, deep-3cells, component-collapse, layer-hull, symplectic-isotropy, referee-synthesis]
superseded_by: S4143
statement_sha: 30fe002cc7efdfad
---

## Statement

Let $k \ge 3$ be a fixed integer (in particular $k = 3$ or $k = 5$), set $e_{\mathrm{sh}} = 0$ and $T_* = a_N - 1 + \lceil 5k/2 \rceil = O_k(\log n)$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be $\varpi^3$-normalized on $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ (`S2342`). After applying the shifted-cutoff / extended component-collapsed pair-web exchange at $e_{\mathrm{cut}} = 2$ (`S2643`, `S2880`), every point $x \in \Delta_3(H_{\mathrm{deep}}) \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ either lies in $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ or lies in a unique deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ for a triple $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ that simultaneously satisfies all seven of the following structural constraints:

1. **(Strict $2+1$ Valuation Hierarchy with Gap $\delta \in \{1, 2\}$ and $e_3 \ge 3$, `S2401`, `S2402`, `S2643`):**
   $e_1 = e_2 > e_3 \ge 3$, and whenever $c_{l_1} - c_{l_2} \in \varpi^{-2} R$, $\delta := e_1 - e_3 \in \{1, 2\}$. All equi-valuation triples ($e_1 = e_2 = e_3$), odd-leader triples ($e_1 > e_2$), mixed-layer triples ($e_3 \in \{1, 2\}$), and Regime-A triples ($\delta \ge 3$ with $\{l_1, l_2\} \in E(\widehat{\Gamma}_2^{\mathrm{deep}})$) are $100\%$ eliminated from $\Delta_3(H_{\mathrm{deep}})$.
2. **(Global Extinction of Coherent Leader-Pair 3-Cells, `S2682`):**
   If $c_{l_1} - c_{l_2} \in R$, then $\tau_{l_2}|_{A_{123}} \not\equiv -\tau_{l_1}|_{A_{123}}$.
3. **(Phase-Atom Confinement and Complementary Self-Puncture into $\operatorname{Ov}_4(H_{\ge e_3})$, `S2681`, `S2682`, `S2784`):**
   At $\delta = 1$, $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq H_{123}^{\mathrm{odd}} \cap \{\hat{q}_{12} = \ell_{13}\}$ and $H_{123}^{\mathrm{even}} \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-1})$; at $\delta = 2$, $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{123}(+1)$ and $(H_{123}^{\mathrm{odd}} \sqcup Q_{123}(-1)) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-2})$.
4. **(Symplectic Isotropy Dimension Drop vs. $\operatorname{Ov}_4$ Protrusion, `S2861`, `S2862`):**
   With $2r_{12} = \mathrm{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$, either $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}$ ($\dim A_{123} \le \dim A_{12} - r_{12}$) or at least $\frac{1}{8}|A_{123}|$ points of $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ protrude into $\operatorname{Ov}_4(H_{\mathrm{deep}})$.
5. **(Layer-Hull Free-Cone Vanishing, Odd-$k$ Origin Avoidance, and Free-Cone-Free Capacity Bound, `S2820`, `S2821`):**
   On $A_{123}^{(k)} = \mathrm{aff}(A_{123} \cap \Lambda_k)$ of dimension $d_T^{(k)} = d^{(k)}(A_{123})$, $C_0(A_{123}^{(k)}) = \emptyset$, $s_0(A_{123}^{(k)}) = 0$, $0 \notin A_{123}^{(k)}$ for odd $k$, $d_{\min}(\bar{A}_{123,0}^{(k)}) \ge 4$, and $|A_{123} \cap \Lambda_k| \le \min\big(D_{k-r_1}(d_T^{(k)}), (1 + (\frac{k-1}{2}+\frac{1}{k})s_{\max}^{(k)}(A_{123}))D_{k-1}(d_T^{(k)})\big)$.
6. **(Universal Codimension-$(k+1)$ Pivot-Pinned Hull Pruning Above $d_{\mathrm{cut}}^{\mathrm{hull}}(3)$, `S2620`, `S2824`, `S2825`):**
   For any 4-way hull dimension threshold $d_4^{\mathrm{hull}} \ge T_*$, every triple $T$ with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ whose 4-way intersections with $H \setminus T$ inside $A_{123}^{(k)}$ have dimension $\le d_4^{\mathrm{hull}}$ satisfies $d^{(k)}(A_{123}) \le d_4^{\mathrm{hull}} + k + 8 + \lceil\log_2 M\rceil$.
7. **(Disjoint-Pair Translation Reflection and Cubic 3-Sunflower Protrusion into Codimension-$\ge 2$ Punctures, `S2840`–`S2844`):**
   On $E_T = (C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Lambda_k$, either $|E_T| \le k D_{k-1}(d_T^{(k)})$, or any disjoint pair in $E_T$ translates $E_T$ (up to $\binom{2k}{k}$ points) injectively into $F_T^{(k)} \setminus \Lambda_k$ while $\Omega_k(|E_T|^3)$ 3-sunflower sums protrude into $F_T^{(k)} \setminus \Lambda_k$, avoiding all codimension-1 punctures of $A_{123}$.

## Proof

Combine `S2643` and `S2880` for (1), `S2682`(2)–(3) for (2), `S2681` and `S2682`(1) for (3), `S2861` and `S2862` for (4), `S2820` and `S2821` for (5), `S2824` and `S2825` with the sharpened 3-cell relative-phase degree $3(|T|-1) = 6$ of `S2620` for (6), and `S2840`–`S2844` for (7). $\blacksquare$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N10.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Wrong. Clause 4 drops the size hypotheses of S2862: an example with three deep pieces has $c=0<r_{12}=1$ and $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$. Other six clauses hold on one reading of $\Delta_3$. |
- 2026-10-30 attacks/round36-referee/Z7-report.md: clause 4 drops the size hypotheses, $k=3$, $n=100$ (attacks/round36-referee/referee-N10.md); S4143 keeps the seven clauses at cutoff 2 with those hypotheses.
