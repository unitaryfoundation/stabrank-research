---
id: S2784
aliases: [S2784]
kind: theorem
title: Affine-hull codimension-1 peeling, codimension-1 intersection forcing, and deep 3-cell top-pair phase locking
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0041, S2240, S2341, S2342, S2420, S3800, S2401]
assumes: []
concludes: []
related: [S0023, S0045, S0338, S0351, S0622, S2149, S2346, S2782, S2783, S4141]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4141
tags: [3-cells, affine-hull, codimension-1, phase-locking, valuation-profile, Dicke, round31]
statement_sha: 0cb74c511c0702ed
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$).
1. **(Cell Affine-Hull Layer Capacity and Codimension-1 Intersection Flat Forcing):** Let $T \subseteq H$ be any cell with $C_T^H \setminus U_{\le T_*} \ne \emptyset$, pick $x_0 \in C_T^H \setminus U_{\le T_*}$, and let $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(C_T^H \setminus U_{\le T_*}) \subseteq A_T$ have dimension $d_*(T) = \dim F_*(T)$. Then $|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k| \le h_{(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k}(k) \le D_k(d_*(T))$, and every active puncture $B_l \cap F_*(T) \ne \emptyset$ ($l \in [M] \setminus T$) satisfies $\mathrm{codim}_{F_*(T)}(B_l \cap F_*(T)) \ge 2$. Moreover, let $S_1(T) := \{l \in H \setminus T : \mathrm{codim}_{A_T}(B_l) = 1\}$ be the codimension-1 punctures of $A_T$ ($B_l = \{x \in A_T : \alpha_l(x) = 1\}$, $\alpha_l(x_0) = 0$) of functional rank $s_1(T) := \dim_{\mathbb{F}_2}\mathrm{span}\{d\alpha_l : l \in S_1(T)\}$. For any $1 \le s \le s_1(T)$ and any $l_1, \dots, l_s \in S_1(T)$ with $d\alpha_{l_1}, \dots, d\alpha_{l_s}$ linearly independent on $A_T$, the simultaneous intersection
   $$A_{T \cup \{l_1, \dots, l_s\}} = B_{l_1} \cap \dots \cap B_{l_s} = \big\{x \in A_T : \alpha_{l_1}(x) = \dots = \alpha_{l_s}(x) = 1\big\} \subseteq A_T \cap \mathrm{Ov}_{|T| + s}(H)$$
   is a non-empty affine subflat of $A_T$ of exact dimension $\dim A_T - s$.
2. **(Universal Deep 3-Cell Top-Pair Phase Locking Across All Gaps $e_1 - e_3 \ge 1$):** Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be a $\varpi^3$-normalized deep triple ($c_{l_i} = \varpi^{-e_i}(1 + \varpi^3 r_i)$) with $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, so $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ (`S2344`). Write $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = i^{\tilde{\lambda}_{12}(x)}(-1)^{\tilde{q}_{12}(x)}$ and $\overline{\tau_{l_1}(x)}\tau_{l_3}(x) = i^{\tilde{\lambda}_{13}(x)}(-1)^{\tilde{q}_{13}(x)}$ on $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$. Then at every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
   - **(a) Gap $e_1 - e_3 = 1$:** $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) \in \{i, -i\}$, so $\tilde{\lambda}_{12}(x) = \lambda_{l_1}(x) \oplus \lambda_{l_2}(x) \equiv 1 \pmod 2$; and whenever $\varpi^{e_1} t_{\mathrm{deep}}(x) \equiv 0 \pmod{\varpi^3}$ (which holds on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ when $e_3 \ge e_{\mathrm{sh}} + 2$, and on $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k$ when $e_{\mathrm{sh}} = 0, e_3 = 1$), we have $\tilde{q}_{12}(x) \oplus \tilde{\lambda}_{13}(x) \equiv 0 \pmod 2$.
   - **(b) Gap $e_1 - e_3 \ge 2$:** $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) \in \{1, -1\}$, so $\tilde{\lambda}_{12}(x) \equiv 0 \pmod 2$; and whenever $\varpi^{e_1} t_{\mathrm{deep}}(x) \equiv 0 \pmod{\varpi^3}$, $\tilde{q}_{12}(x) \equiv 0 \pmod 2$ ($\overline{\tau_{l_1}}\tau_{l_2} = +1$) if $e_1 - e_3 = 2$, and $\tilde{q}_{12}(x) \equiv 1 \pmod 2$ ($\overline{\tau_{l_1}}\tau_{l_2} = -1$) if $e_1 - e_3 \ge 3$.
3. **(Quarter-Flat 4-Overlap Forcing on Non-Collapsed Deep 3-Cells):** For every non-empty deep 3-cell $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ (with $e_3 \ge e_{\mathrm{sh}} + 2$, or on $H$ at $e_{\mathrm{sh}} = 0$) and every affine subflat $F \subseteq A_{123}$ on which $(\tilde{\lambda}_{12}, \tilde{q}_{12} \oplus \mathbf{1}_{e_1-e_3=1}\tilde{\lambda}_{13})$ is non-constant,
   $$\big|F \cap \big(U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})\big)\big| \ge 2^{\dim F - 2} - D_k(\dim F).$$

## Description

Proves two structural properties for fixed-$k$ cells and deep 3-cells: (1) any $s$ functionally independent codimension-1 punctures of $A_T$ avoiding $x_0$ are hyperplanes $\{\alpha_{l_i} = 1\}$ whose intersection is a single non-empty $(|T|+s)$-way flat $A_{T \cup \{l_1, \dots, l_s\}}$ of exact dimension $\dim A_T - s$; and (2) on any non-empty deep 3-cell ($e_1 = e_2 > e_3$), the top pair $\{l_1, l_2\}$ obeys a degree-1 linear parity lock ($\tilde{\lambda}_{12} = 1$ for $e_1 - e_3 = 1$, $\tilde{\lambda}_{12} = 0$ for $e_1 - e_3 \ge 2$) and a degree-2 quadratic lock modulo $\varpi^3$, forcing at least $1/4$ of any non-constant subflat $F \subseteq A_{123}$ outside $C_T^{\mathrm{deep}} \setminus (U_{\le T_*} \cup \Lambda_k)$.

## Evidence

- Proved in `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md` Section 5 (Theorem 5.1).
- Exhaustively verified across all $e_1 - e_3 \in \{1, 2, 3, 4\}$ and $\varpi^3$-normalized units in `scripts/r31_25_local_sl_kraft_slicing_verify.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N10.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 2 (Branch `argon`) by Agent 25.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: clause 1 with $E=C_T^H\setminus U_{\le T_*}$, $G=A_l$; S2483 is cited only in route 25 Sections 0, 3, for S2782, not in Theorem 5.1.
- 2026-10-30 attacks/round35-repair/W2-C-report.md: S2602 entry dropped; route 25 names it once beside S2344(3) for the profile, and the gap-1 lock is proved directly.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: only the profile of S2344(3) is cited, which is S2401(1); the gap locks are proved directly (W2-C).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Wrong. Clause 3, branch "on $H$ at $e_{\mathrm{sh}}=0$": at $e=(2,2,1)$ a shallow piece absorbs the lock-violating points; an $n=10$, $k=2$ example gives $0\ge3$. Everything else holds. |
- 2026-10-30 attacks/round36-referee/Z7-report.md: clause 3 fails at $e=(2,2,1)$, $n=10$, $k=2$ (attacks/round36-referee/referee-N10.md); clauses 1, 2 and corrected clause 3 are S4141.
