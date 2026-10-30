---
id: S3029
aliases: [S3029]
kind: theorem
title: Fixed-k (k = 3, 5, 7) super-quadratic Dicke rank reductions via recursive Ov3/Ov4 hub-absorption trees
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0303, S0623, S2140, S2345, S2803, S2805, S2880, S2887, S2889, S2890, S3020, S3021, S3023, S3024, S3025, S3026, S3027, S3028]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: []
tags: [dicke, fixed-k, k3, k5, k7, superquadratic-reduction, recursive-hub-tree, ov5-jump, round31]
superseded_by: S3891
statement_sha: c17912020a0fb831
---

## Statement

Fix $k \in \{3, 5, 7\}$, let $e_{\mathrm{sh}} = 0$, and set $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k\log n)$, so $D_k(T_*) = O_k((\log n)^{\lfloor k/2 \rfloor})$ ([[S2140]]). Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an optimal stabilizer decomposition of $D^n_k$ of size $M = \chi(D^n_k)$.
1. **(Multi-Level Additive Hub-Tree Criterion for $k \in \{3, 5, 7\}$):** If there exists a multi-level recursive hub-absorption tree $\mathcal{H}$ ([[S3026]]) of total hub node count $B_{\mathrm{tot}} = |\mathcal{V}(\mathcal{H}) \setminus \{\mathrm{root}\}| \le n^{k - 2 - \epsilon_0}$ ($\epsilon_0 > 0$; i.e. $B_{\mathrm{tot}} \le n^{1-\epsilon_0}$ at $k = 3$, $B_{\mathrm{tot}} \le n^{3-\epsilon_0}$ at $k = 5$, and $B_{\mathrm{tot}} \le n^{5-\epsilon_0}$ at $k = 7$) such that $\sum_{u \in \mathcal{V}(\mathcal{H})} (|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u)| + h_{\Delta_3^{\mathrm{out}}(F_u)}(k)) \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$, then
   $$\chi(D^n_k) = M \ge \frac{\delta \binom{n}{k}}{(B_{\mathrm{tot}} + 1) D_k(T_*)} = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^{\lfloor k/2 \rfloor}}\right).$$
2. **(Zero-Penalty Telescoping Hub-Tree Criterion for $k \in \{3, 5, 7\}$):** If there exists a recursive telescoping coset hub-elimination tree $\mathcal{T}$ ([[S3027]]) with $|\mathcal{L}_{\mathrm{term}}| \le n^{k - 2 - \epsilon_0}$ whose high leaves $v \in \mathcal{L}_{\mathrm{reg}}$ are phantom-regular ([[S3021]]) or incremental-block regular ([[S3024]]) at threshold $T_*$ and satisfy $\sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k) \le (1 - \delta)\binom{n}{k}$, then
   $$\chi(D^n_k) = M \ge \frac{\delta \binom{n}{k}}{|\mathcal{L}_{\mathrm{reg}}| \cdot D_k(T_*)} - \frac{|\mathcal{L}_{\mathrm{lo}}|}{|\mathcal{L}_{\mathrm{reg}}|} = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^{\lfloor k/2 \rfloor}}\right).$$
3. **(Complete Pair-Hub Absorption Jumping to $\operatorname{Ov}_5(H_{\mathrm{deep}})$ at $k = 7$ and Heavy Leader-Pair Absorption at $k = 5$):**
   - **At $k = 7$:** Let $\mathcal{P}_{\mathrm{hub}} \subseteq \binom{H_{\mathrm{deep}}}{2}$ be the family of all hub-regular deep pairs $A_{12}$ ($B_1 := |\mathcal{P}_{\mathrm{hub}}| \le \binom{M}{2}$). Applying [[S3025]](1) and [[S3026]](1) with Level-1 hubs $\{A_{12}\}_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hub}}}$ absorbs **both all 3-cells and all 4-cells** on every $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ into $\operatorname{Ov}_5(H_{\mathrm{deep}})$, giving
     $$\binom{n}{7} \le \left(1 + \binom{M}{2}\right) M \cdot D_7(T_*) + \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(\mathbb{F}_2^n)\big| + h_{\Delta_3^{\mathrm{out}}(\mathbb{F}_2^n)}(7) + \sum_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hub}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}))}(7),$$
     where every $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})) \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*}(A_{12})$. Whenever the residual non-hub / $\operatorname{Ov}_5$ terms sum to $\le (1 - \delta)\binom{n}{7}$, $\chi(D^n_7) = \Omega_\delta(n^{7/3} / \log n) = \omega(n^{2.33})$.
   - **At $k = 5$:** For any family $\mathcal{H}$ of $B_{\mathrm{tot}} \le c M^{3/2 - \epsilon_0}$ hub-regular pairs $A_{12}$ and triples $A_{123}$ whose residual discrepancy in (1) is $\le (1 - \delta)\binom{n}{5}$, $\chi(D^n_5) = \Omega_\delta(n^{2 + \frac{4\epsilon_0}{5 - 2\epsilon_0}} / (\log n)^{4/5}) \gg n^2$.
In each case, [[S0623]] implies $\chi(T^{\otimes m}) = \Omega(m^{2+\epsilon'})$ ([[S0023]]).

## Description

Upgrades [[S2890]] to fixed $k \in \{3, 5, 7\}$ using multi-level outer-branch-free hub trees ([[S3026]]), zero-penalty telescoping trees ([[S3027]]), and heavy pair/triple hub absorption ([[S3025]]). In particular, at $k = 7$, absorbing all $\le \binom{M}{2}$ hub-regular deep pairs $A_{12}$ costs only $(1 + \binom{M}{2}) M D_7(T_*) = O(M^3 (\log n)^3)$ while eliminating **both** $\operatorname{Ov}_3$ and $\operatorname{Ov}_4$ on every $A_{12}$ (jumping directly to $\operatorname{Ov}_5(H_{\mathrm{deep}})$ via pair exchange on $A_{12}$), yielding $\chi(D^n_7) = \Omega(n^{7/3}/\log n)$.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 6.1 (Theorem 6.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R13.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Wrong. Preamble $D_k(T_*)=O_k(\log^{\lfloor k/2\rfloor}n)$ false: $D_k=\sum_{j\le k}\binom dj$ gives $\Theta_k(\log^k n)$; S2140 irrelevant. Every stated rate inherits it. Inequalities hold; only polylog exp
- 2026-10-30 attacks/round35-repair/W2-F-report.md: Wrong; preamble $D_k(T_*)=O_k((\log n)^{\lfloor k/2\rfloor})$ false, it is $\Theta_k((\log n)^k)$; inequalities survive in S3891-S3894, only polylog exponents change, all conditional.
