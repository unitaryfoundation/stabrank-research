---
id: S4161
aliases: [S4161]
kind: theorem
title: Even-swap parity subcube restriction - exact layer slice and vanishing or forcing dichotomy
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0041, S2560, S4113, S2882]
assumes: []
concludes: []
related: [S2885, S1640, S2884, S2562, S2567]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-4, attacks/round36-referee/referee-N14.md]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [round36, Dicke, parity-subcube, swap-class, full-support-promotion]
lean:
statement_sha: 5931f37d16be0823
---

## Statement

In the setting of [[S2882]] with $T_* \ge k \ge 2$, let $H := \{l \in [M] : \dim A_l > T_*\}$, and put $F_{\mathrm{full}}(G) := \{l \in [M] : G \subseteq A_l\}$ for a flat $G$. Let $T \subseteq H$ be nonempty with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, let $C_v(A_T)$ be a non-zero column equivalence class of $A_T$ of size $s_v := |C_v(A_T)| \ge k + 2$, and let $x_0 \in A_T \cap \Lambda_k$ have block weight $r_0 := |x_0 \cap C_v(A_T)| \in \{0, 1, \dots, k\}$. Define the $(s_v - 1)$-dimensional affine parity subcube $\mathcal{P}_v(x_0) := x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ ([[S2560]](1), [[S4113]](2)) and $\mathrm{cl}_{\mathrm{par}}(T, x_0, v) := \{l \in [M] : \mathcal{P}_v(x_0) \subseteq A_l\} \supseteq F_{\mathrm{full}}(A_T) \supseteq T$. Then:
1. **(Full-support promotion and exact layer slice):** Every piece $l \in \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ has full support on $\mathcal{P}_v(x_0) \cong \mathbb{F}_2^{s_v - 1}$, and
   $$\big|\mathcal{P}_v(x_0) \cap \Lambda_k\big| = \binom{s_v}{r_0} < D_k(s_v - 1).$$
   If $k \le \lceil s_v/2 \rceil$, in particular if $k \le 3$, then also $\binom{s_v}{r_0} \le \binom{s_v}{k}$.
2. **(Parity-subcube vanishing versus proper-subflat forcing):** Let $s_{\mathrm{full}} := |\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H| \ge |T|$. If $2^{s_v - 2 - \psi(s_{\mathrm{full}})} > \binom{s_v}{r_0} + |L(\mathcal{P}_v(x_0))| 2^{T_*}$, then either:
   - **(a)** $g_{\mathrm{full}, \mathcal{P}_v(x_0)}^H \equiv 0$ identically on $\mathcal{P}_v(x_0)$, so all $s_{\mathrm{full}}$ pieces in $\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H$ cancel identically on $\mathcal{P}_v(x_0)$ and $(C_T^H \setminus U_{\le T_*}) \cap \mathcal{P}_v(x_0) \cap \Lambda_k = \emptyset$; or
   - **(b)** there exists a proper subflat piece $l' \in H \setminus \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ with $1 \le \mathrm{codim}_{\mathcal{P}_v(x_0)}(A_{l'} \cap \mathcal{P}_v(x_0)) \le \psi(s_{\mathrm{full}}) + \lceil\log_2 M\rceil + 1$ such that on $\mathcal{P}_v(x_0) \cap A_{l'}$, the full-support high sector increases to size $\ge s_{\mathrm{full}} + 1$.

## Description

Successor of S2885.

What was wrong: the middle link $\binom{s_v}{r_0} \le \binom{s_v}{k}$ of S2885(1). Referee N14: $n=7$, $k=4$, $A=\{x_1+\dots+x_6=1\}$, $s_v=6$, $x_0=1110001$, $r_0=3$ gives $20 > 15$ on a legal flat. The route never argues the link.

What changed: the link is dropped from the chain and kept only where it holds, $k \le \lceil s_v/2 \rceil$. The hypothesis $k \ge 2$ is written out, since at $k=1$, $r_0=1$ the strict bound is an equality. The notation $F_{\mathrm{full}}$ is defined here, so S2881 is not needed; S1640 is not invoked directly. $D_k$ is that of S0041.

Proof. (1) $\mathrm{Even}(C_v(A_T))$ has dimension $s_v-1$ and lies in $\mathrm{dir}(A_T)$. A point of $\mathcal{P}_v(x_0)$ has weight $k$ iff its block weight is $r_0$. By Pascal, $\binom{s_v}{r_0} = \binom{s_v-1}{r_0} + \binom{s_v-1}{r_0-1}$ is at most two terms of $D_k(s_v-1)$. Since $k \ge 2$ and $s_v - 1 \ge k+1$, a third term is positive. The last sentence is unimodality of binomials.

(2) Run the proof of S2882(2) on $F = \mathcal{P}_v(x_0)$, $d = s_v - 1$, with $|F \cap \Lambda_k|$ in place of $D_k(d)$. Here $d > T_*$ is automatic: $T \subseteq \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$, so $d \le T_*$ would put $T$ in $L(F)$ and force $s_v - 2 - \psi(s_{\mathrm{full}}) > T_*$. The disjointness in (a): a point of that set has active high set $T$, so $\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H = T$ and $1 = g_{\mathrm{full}, F}^H(x) = 0$.

## Evidence

- `attacks/round31-argon/30-telescoping-coset-hub-elimination.md`, Theorem 4.2 and its proof.
- `attacks/round36-referee/referee-N14.md`, S2885: counterexample, the repair of clause 2, $D_k$ direction.

## History

- 2026-10-30 created in round 36 by agent Z9, successor of S2885.
- 2026-10-30 Created in round 36 by agent Z9, successor of S2885; see attacks/round36-referee/Z9-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Correct. Exact count, strict $D_k$ bound and $k\le\lceil s_v/2\rceil$ unimodality check. In (2), $d>T_*$ is forced by the hypothesis, $\mathrm{cl}_{\mathrm{par}}\subseteq H$, and disjointness in (a) follows from $g(x)=1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
