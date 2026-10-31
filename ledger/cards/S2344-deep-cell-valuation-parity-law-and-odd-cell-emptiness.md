---
id: S2344
slug: deep-cell-valuation-parity-law-and-odd-cell-emptiness
title: Deep cell valuation parity law and emptiness of odd-multiplicity cells on the deepest shell
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [padic-valuation, parity-law, odd-multiplicity, 3-cell-obstruction, deepest-shell]
uses: [S0001, S0065, S2142, S2241]
assumes: []
concludes: []
updated: 2026-04-13
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4080
related: [S2400]
statement_sha: 7aa0efa4c21e5deb
---

## Statement

In the setup of S2142 and S2241, let $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\}$ where $e_l = -v_\varpi(c_l)$. For any non-empty subset $J \subseteq H_{\mathrm{deep}}$, let
$$
C_J^{\mathrm{deep}} := \left(\bigcap_{l \in J} A_l\right) \setminus \left(\bigcup_{l' \in H_{\mathrm{deep}} \setminus J} A_{l'}\right)
$$
be the exact deep cell of active index set $J$, let $e_{\max}(J) := \max_{l \in J} e_l$, and let $J_{\max} := \{l \in J : e_l = e_{\max}(J)\}$.

1. **(Even-cardinality parity law at maximum cell valuation)** If $C_J^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, then the number of pieces in $J$ attaining the maximum valuation depth $e_{\max}(J)$ is even:
   $$
   |J_{\max}| \equiv 0 \pmod{2}.
   $$

2. **(Emptiness of all odd-multiplicity cells on a single valuation shell)** For any subset $S \subseteq H_{\mathrm{deep}}$ on which $e_l = e$ is constant (in particular, for the deepest shell $H_{\max} := \{l \in H_{\mathrm{deep}} : e_l = e_{\max}\}$ when $H_{\mathrm{deep}} = H_{\max}$), every cell $C_J^{\mathrm{deep}}$ with $J \subseteq S$ and $|J|$ odd satisfies
   $$
   C_J^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset.
   $$
   Consequently, if $H_{\mathrm{deep}}$ consists of a single valuation shell, then no 3-cells exist off $U_{\le T_*}$:
   $$
   \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} = \operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}.
   $$

3. **(Valuation profile of non-empty 3-cells)** Every non-empty 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $e_{l_1} \ge e_{l_2} \ge e_{l_3} \ge e_{\mathrm{sh}} + 1$ must have the strict two-tier valuation profile
   $$
   e_{l_1} = e_{l_2} > e_{l_3}.
   $$
   Furthermore, if $e_{l_1} = e_{l_2} \ge e_{\mathrm{sh}} + 3$ and the coefficients are normalized via S2342(1) as $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$, then on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$:
   - If $e_{l_1} - e_{l_3} \ge 3$, then $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds identically on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$.
   - If $e_{l_1} - e_{l_3} \in \{1, 2\}$, then $\tau_{l_2}(x)/\tau_{l_1}(x) \equiv -1 \pmod{\varpi^{e_{l_1} - e_{l_3}} R}$, which restricts $\tau_{l_2}(x)/\tau_{l_1}(x)$ to $\{\pm 1\}$ when $e_{l_1} - e_{l_3} = 1$ and forces $\tau_{l_2}(x) = -\tau_{l_1}(x)$ when $e_{l_1} - e_{l_3} = 2$.

## Proof / Evidence

**Part 1.** Let $x \in C_J^{\mathrm{deep}} \setminus U_{\le T_*}$ and write $e := e_{\max}(J) \ge e_{\mathrm{sh}} + 1$. For each $l \in J$, $c_l s_l(x) = \varpi^{-e_l} u_l(x)$ where $u_l(x) \in R^\times$ is a unit in $R$, hence $u_l(x) \equiv 1 \pmod{\varpi R}$ since $R / \varpi R \cong \mathbb{F}_2$. Multiplying $t_{\mathrm{deep}}(x) = \sum_{l \in J} c_l s_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^e$ gives
$$
\sum_{l \in J_{\max}} u_l(x) + \sum_{l \in J \setminus J_{\max}} \varpi^{e - e_l} u_l(x) = \varpi^e t_{\mathrm{deep}}(x) \in \varpi^{e - e_{\mathrm{sh}}} R \subseteq \varpi R.
$$
Since $e - e_l \ge 1$ for all $l \in J \setminus J_{\max}$, reducing modulo $\varpi R$ yields
$$
|J_{\max}| \equiv \sum_{l \in J_{\max}} 1 \equiv \sum_{l \in J_{\max}} u_l(x) \equiv 0 \pmod{\varpi R}.
$$
Since $R / \varpi R \cong \mathbb{F}_2$, $|J_{\max}|$ is even.

**Part 2.** If $J \subseteq S$ is non-empty and $e_l = e$ for all $l \in S$, then $J_{\max} = J$. By Part 1, $C_J^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ implies $|J| = |J_{\max}|$ is even. Hence every cell $C_J^{\mathrm{deep}} \setminus U_{\le T_*}$ of odd multiplicity $|J| \in \{1, 3, 5, \dots\}$ is empty. In particular, when $H_{\mathrm{deep}}$ has constant valuation $e$, both 1-cells and 3-cells are empty off $U_{\le T_*}$, so every point of $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ belongs to a cell of multiplicity $\ge 4$.

**Part 3.** For $J = \{l_1, l_2, l_3\}$ with $e_{l_1} \ge e_{l_2} \ge e_{l_3}$, Part 1 requires $|J_{\max}| \in \{1, 2, 3\}$ to be even, so $|J_{\max}| = 2$, which means $e_{l_1} = e_{l_2} > e_{l_3}$. Under the $\varpi^3$-normalization $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ of S2342(1), multiplying $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_{l_1}} \tau_{l_1}(x)^{-1}$ on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ gives
$$
1 + \frac{\tau_{l_2}(x)}{\tau_{l_1}(x)} + \varpi^3\left(r_{l_1} + r_{l_2}\frac{\tau_{l_2}(x)}{\tau_{l_1}(x)}\right) + \varpi^{e_{l_1} - e_{l_3}}\bigl(1 + \varpi^3 r_{l_3}\bigr)\frac{\tau_{l_3}(x)}{\tau_{l_1}(x)} \in \varpi^{e_{l_1} - e_{\mathrm{sh}}} R \subseteq \varpi^3 R.
$$
Thus $1 + \tau_{l_2}(x)/\tau_{l_1}(x) \in \varpi^{\min(3, e_{l_1} - e_{l_3})} R$. Since $1 - (\pm i) \in \varpi R \setminus \varpi^2 R$ and $1 - 1 = 0$, $1 - (-1) = 2 \in \varpi^2 R \setminus \varpi^3 R$, congruence modulo $\varpi R$ restricts $\tau_{l_2}/\tau_{l_1}$ to $\{\pm 1\}$, and congruence modulo $\varpi^2 R$ or $\varpi^3 R$ forces $\tau_{l_2}(x) = -\tau_{l_1}(x)$.

## Obstructions / Notes

- This parity law reveals a structural hierarchy across valuation shells: the deepest shell $H_{\max}$ cannot terminate in 3-cells by itself; any 3-cell involving two pieces from $H_{\max}$ requires a third piece from a strictly shallower shell $e_{l_3} < e_{\max}$ to absorb their $\varpi$-adic residual, and when $e_{\max} - e_{l_3} \ge 2$, the two deepest pieces still satisfy the exact anti-alignment $\tau_{l_2}(x) = -\tau_{l_1}(x)$ even inside the 3-cell.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X4.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X4.md`): Wrong. Clause 3, second bullet is false: gap 1 gives $\pm i$, gap 2 gives $+1$. Explicit decompositions below. Clauses 1, 2, and 3 up to the $\delta\ge3$ bullet stand. |
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the second bullet of clause 3 is false (X4). True clauses are S2400(1),(2) and S2401(1),(2); all live users re-pointed.
