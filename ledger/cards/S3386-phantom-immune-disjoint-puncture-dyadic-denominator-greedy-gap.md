---
id: S3386
aliases: [S3386]
kind: theorem
title: Phantom-immune disjoint-puncture dyadic denominator and greedy binary gap forcing on parity sub-hulls
status: refuted
priority: high
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2842, S2982, S3381, S3382, S3383, S3384, S3970, S3981, S3987]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: []
superseded_by:
tags: [Dicke, weight-k, round32, krypton, disjoint-puncture, dyadic-denominator, greedy-binary-gap, phantom-immunity, parity-hull, kraft-inequality]
statement_sha: 13e140ba707c81e1
---

## Statement

Let $F = \mathrm{aff}_{\mathbb{F}_2}(E) \subseteq F_*(T, a)$ ($\emptyset \ne E \subseteq \Omega_{T,a}^\circ$, $\dim F = d \ge 2$), and let
$$\mathcal{I}_{H,\mathrm{vis}}^*(F) := \big\{l' \in \mathcal{N}_{\mathrm{vis}}(T) : F \cap A_{l'} \ne \emptyset\big\} = \{l'_1, \dots, l'_{q_{\mathrm{vis}}}\} \qquad \big(q_{\mathrm{vis}} := |\mathcal{I}_{H,\mathrm{vis}}^*(F)|\big)$$
be the active **phantom-visible** high punctures on $F$, with codimensions $c^*_j := \mathrm{codim}_F(F \cap A_{l'_j}) \ge 2$ ([[S2842]](2)) ordered so $2 \le c^*_1 \le \dots \le c^*_{q_{\mathrm{vis}}} \le d$, and $c_{\max}^{\mathrm{vis}} := \max_j c^*_j$. Set $U_T^{H,\mathrm{vis}}(F) := \bigcup_{j=1}^{q_{\mathrm{vis}}} (F \cap A_{l'_j})$, $\beta_{\mathrm{vis}}(F) := |U_T^{H,\mathrm{vis}}(F)| / 2^d$, and $\mathcal{K}_{H,\mathrm{vis}}(F) := \sum_{j=1}^{q_{\mathrm{vis}}} 2^{-c^*_j}$. Then:

1. **(Phantom-Visible Multiplicity-Kraft Excess and Disjoint-Puncture Laws when $F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) = \emptyset$):**
   We have $q_{\mathrm{vis}} \ge 4\,\mathcal{K}_{H,\mathrm{vis}}(F) \ge 4\,\beta_{\mathrm{vis}}(F)$. If no two distinct phantom-visible lines $l'_i \ne l'_j \in \mathcal{I}_{H,\mathrm{vis}}^*(F)$ intersect inside $F$ ($F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) = \emptyset$), then $\{F \cap A_{l'_j}\}_{j=1}^{q_{\mathrm{vis}}}$ are pairwise disjoint inside $F \setminus E$, at most $3$ have codimension $2$, and for $q_{\mathrm{vis}} \ge 3$:
   $$\beta_{\mathrm{vis}}(F) = \mathcal{K}_{H,\mathrm{vis}}(F) \le \min\!\Big(1 - 2^{-c_{\max}^{\mathrm{vis}}},\;\; 1 - 2^{-(q_{\mathrm{vis}} - 1)},\;\; 1 - \frac{|E|}{2^d}\Big), \qquad \big|F \setminus U_T^{H,\mathrm{vis}}(F)\big| \ge \max\!\Big(2^{d - c_{\max}^{\mathrm{vis}}},\; 2^{d - (q_{\mathrm{vis}} - 1)},\; |E|\Big).$$

2. **(Degree-$0$ Full-Hull Phantom-Immune Regimes — Forcing $q_{\mathrm{vis}} \ge 4$ and $F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) \ne \emptyset$):**
   Whenever $P_T^{\in R^\times}|_F \equiv 1$ on $F$ (which holds for all shallow cells $e_j \le 1$, all depth-1 2-cells $e_1 = e_2 = 1$, Branch B of all deep 3-cells with $e_3 = 1$, Branch B of all Hierarchy II deep 4-cells with $e_3 = e_4 = 1$, and all Hierarchy III deep 4-cells with $e = 1$), every point of $F \setminus (E \cup (F \cap U_{\le T_*}))$ has $v_\varpi(g_T^H(x)) = 0$ and must be covered by $U_T^{H,\mathrm{vis}}(F)$ (excluding all phantom supersets where $P_T^{\in R^\times} \equiv 0$). Hence $\beta_{\mathrm{vis}}(F) \ge 1 - (|E| + |F \cap U_{\le T_*}|)/2^d$, so whenever $d \ge \lfloor\log_2(D_k(d) + |L|2^{T_*})\rfloor + 3$:
   - $\beta_{\mathrm{vis}}(F) > \frac{3}{4}$ and **at least $q_{\mathrm{vis}} \ge 4$ distinct phantom-visible high flats must puncture $F$**;
   - If either $\mathcal{K}_{H,\mathrm{vis}}(F) > 1 - |E|/2^d$ or $\min(q_{\mathrm{vis}} - 1, c_{\max}^{\mathrm{vis}}) \le d - \lfloor\log_2(D_k(d) + |L|2^{T_*})\rfloor - 1$, then **$F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) \ne \emptyset$ is unconditionally forced**!

3. **(Quarter-Hull Degree-$\le 2$ Phantom-Immune Regimes Across Deep 2-Cells, Deep 3-Cells, and Hierarchy I/II Deep 4-Cells):**
   Across $100\%$ of active deep 2-cells, deep 3-cells ($e_1 = e_2 > e_3 \ge 1$), and Hierarchy I/II deep 4-cells on $F \subseteq F_*(T, a)$, [[S3381]]–[[S3383]] give $|U_T^{H,\mathrm{vis}}(F)| \ge 2^{d - 2} - \mathbf{1}_{\text{Branch B}}|E| - |F \cap U_{\le T_*}|$ (with **zero $|E|$ subtraction in Branch A** when $e_1 \ge 3$!). Thus whenever $d > T_* + \lceil\log_2(8|L|)\rceil + 2$ and (in Branch B) $2^{d-3} > D_k(d)$, we have $\mathcal{K}_{H,\mathrm{vis}}(F) \ge \beta_{\mathrm{vis}}(F) > \frac{1}{8}$ (and $> \frac{3}{16}$ in Branch A), forcing $q_{\mathrm{vis}} \ge 1$ with $2 \le c^*_1 \le \lceil\log_2 q_{\mathrm{vis}}\rceil + 2$.

## Description

Combines Agent 35's Disjoint-Puncture Dyadic Denominator Law and Greedy Binary Gap Theorem (`S2982`) with phantom-subflat immunity (`S3164`, `S3384`) and the degree-$0$ and degree-$2$ parity-hull regimes (`S3381`–`S3383`). Because phantom supersets $A_{T'}$ outside $\mathcal{N}_{\mathrm{vis}}(T)$ contribute zero points to $\operatorname{supp}(P_T^{\in R^\times})$ or $\operatorname{supp}(P_T^{\in \mu_4})$, all Kraft mass and dyadic denominator gap bounds hold restricted strictly to the phantom-visible high punctures $\mathcal{I}_{H,\mathrm{vis}}^*(F)$.

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 7, Theorem 7.1) and verified in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 5).

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-07-report.md`, under this card.

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07): verdict Gap: (3) under its own thresholds $\beta_{\mathrm{vis}}\ge7/64<1/8$; (2) inequality false for proper $E$
- 2026-10-30 attacks/round35-repair/succ-07-report.md: clause (2) false for proper $E$, four coplanar layer points give $\beta_{\mathrm{vis}}=0<1/4$ (note section 7), independent of S3384; also a $7/64$ gap in (3).
- 2026-10-30 attacks/round35-repair/W2-J-report.md: the statement has no $T_{\mathrm{red}}$, so S3160 is dropped; S3970, S3981 give the immunity types; refuted on its own account (succ-07).
