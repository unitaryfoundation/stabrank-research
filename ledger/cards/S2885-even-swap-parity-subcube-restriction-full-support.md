---
id: S2885
aliases: [S2885]
kind: theorem
title: Even-swap parity subcube restriction and full-support promotion on large column equivalence classes
status: refuted
priority: normal
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2560, S2568, S2882]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2562, S2567, S2884]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-4, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, parity-subcube, swap-class, column-multiplicity, full-support-promotion, round31]
superseded_by: S4161
statement_sha: 22181c972b14e7b6
---

## Statement

Let $T \subseteq H$ be a nonempty subset of high pieces with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, let $C_v(A_T)$ be a non-zero column equivalence class of $A_T$ of size $s_v := |C_v(A_T)| \ge k + 2$, and let $x_0 \in A_T \cap \Lambda_k$ have block weight $r_0 := |x_0 \cap C_v(A_T)| \in \{0, 1, \dots, k\}$. Define the $(s_v - 1)$-dimensional affine parity subcube $\mathcal{P}_v(x_0) := x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ ([[S2560]](1), [[S2568]](2)) and $\mathrm{cl}_{\mathrm{par}}(T, x_0, v) := \{l \in [M] : \mathcal{P}_v(x_0) \subseteq A_l\} \supseteq F_{\mathrm{full}}(A_T) \supseteq T$. Then:
1. **(Full-Support Promotion and Exact Layer Slice on $\mathcal{P}_v(x_0)$):** Every piece $l \in \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ becomes a $100\%$ full-support stabilizer state on $\mathcal{P}_v(x_0) \cong \mathbb{F}_2^{s_v - 1}$, while
   $$\big|\mathcal{P}_v(x_0) \cap \Lambda_k\big| = \binom{s_v}{r_0} \le \binom{s_v}{k} < D_k(s_v - 1).$$
2. **(Parity-Subcube Vanishing vs. Proper-Subflat Forcing Dichotomy):** Let $s_{\mathrm{full}} := |\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H| \ge |T|$. If $2^{s_v - 2 - \psi(s_{\mathrm{full}})} > \binom{s_v}{r_0} + |L(\mathcal{P}_v(x_0))| 2^{T_*}$, then either:
   - **(a)** $g_{\mathrm{full}, \mathcal{P}_v(x_0)}^H \equiv 0$ identically on $\mathcal{P}_v(x_0)$, so all $s_{\mathrm{full}}$ pieces in $\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H$ cancel identically on $\mathcal{P}_v(x_0)$ and $(C_T^H \setminus U_{\le T_*}) \cap \mathcal{P}_v(x_0) \cap \Lambda_k = \emptyset$; or
   - **(b)** there exists a proper subflat piece $l' \in H \setminus \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ with $1 \le \mathrm{codim}_{\mathcal{P}_v(x_0)}(A_{l'} \cap \mathcal{P}_v(x_0)) \le \psi(s_{\mathrm{full}}) + \lceil\log_2 M\rceil + 1$ such that on $\mathcal{P}_v(x_0) \cap A_{l'}$, the full-support high sector increases to size $\ge s_{\mathrm{full}} + 1$.

## Description

Provides the swap-class counterpart of [[S2884]] for the second structural regime of [[S2567]](2): restricting to the $(s_v - 1)$-dimensional even-swap parity subcube $\mathcal{P}_v(x_0) = x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ promotes all pieces in $F_{\mathrm{full}}(A_T) \supseteq T$ to full support on $\mathcal{P}_v(x_0)$, where $\Lambda_k$ meets $\mathcal{P}_v(x_0)$ in only $\binom{s_v}{r_0}$ points.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 4.2 (Theorem 4.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N14.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Wrong. Clause 1 link $\binom{s_v}{r_0}\le\binom{s_v}{k}$ fails: $k=4$, $s_v=6$, $r_0=3$ gives $20>15$ on a legal flat. The proof never argues it; everything else stands. |
- 2026-10-30 Middle link of clause 1 false: $k=4$, $s_v=6$, $r_0=3$ gives $20>15$ (attacks/round36-referee/referee-N14.md); the rest stands as S4161, attacks/round36-referee/Z9-report.md.
