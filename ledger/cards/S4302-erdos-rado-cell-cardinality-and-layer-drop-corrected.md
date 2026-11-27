---
id: S4302
aliases: [S4302]
kind: theorem
title: "Direct tower-free cell cardinality and layer-drop capacity bounds via Erdos-Rado, with the true chain in the weight-3 puncture bound"
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S2841, S3950, S3952, S3955, S4090]
assumes: []
concludes: []
related: [S3124, S3954, S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-51, attacks/round36-referee/referee-N122.md]
referees: [attacks/round36-referee/referee-N123.md]
superseded_by:
tags: [Dicke, erdos-rado-sunflower, cell-cardinality, layer-drop, tower-free, round36, successor]
lean:
statement_sha: 3bf721abf6b69e08
---

## Statement

Let $k\ge1$. For any realized cell $\Omega_T^\circ = C_T^H \setminus U_{\le T_*}$ (or $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$) with $E_T := \Omega_T^\circ \cap \Lambda_k \ne \emptyset$ and $F_T^{(k)} = \mathrm{aff}_{\mathbb{F}_2}(E_T)$ of dimension $d_T^{(k)}$, let $p_{\max}(T) \ge 1$ be the maximum integer $p$ such that $E_T$ contains a $p$-sunflower $\{x_1, \dots, x_p\} \subseteq E_T$ of some core size $r \in \{0, 1, \dots, k-1\}$, and let $f(k,s)$ be the largest size of a family of $k$-sets with no $s$-sunflower.

1. **(Erdos-Rado cardinality bound and hitting-set layer-drop bound.)** Because $E_T \subseteq \binom{[n]}{k}$ contains no $(p_{\max}(T) + 1)$-sunflower and has matching number $\nu(E_T) \le p_{\max}(T)$,
   $$|E_T| \le f\big(k,\, p_{\max}(T) + 1\big) \le k! \cdot \big(p_{\max}(T)\big)^k, \qquad h_{E_T}(k) \le k \cdot p_{\max}(T) \cdot D_{k-1}\!\big(d_T^{(k)}\big),$$
   $$\big|E_T\big| \le \min\!\Big(k!\, p_{\max}(T)^k,\;\; k\, p_{\max}(T)\, D_{k-1}\!\big(d_T^{(k)}\big),\;\; D_k\big(d_T^{(k)}\big)\Big).$$
   The bound $|E| \le k!\, p_{\max}(E)^k$ holds for every non-empty $E \subseteq \Lambda_k$ whose largest sunflower has size $p_{\max}(E)$.
2. **(Tripartite weight-3 puncture lower bound on $F_p$.)** For any $p$-sunflower $\{x_1, \dots, x_p\} \subseteq E_T$ ($p \ge 5$) with $\Omega_T^\circ \setminus \Lambda_k = \emptyset$, let $Y_3(F_p) := \{x_{i_1} + x_{i_2} + x_{i_3} : i_1 < i_2 < i_3\} \subseteq F_p \cap \Lambda_{3k - 2r}$. The number $N_{\mathrm{ext}}(F_p)$ of external flats in $L \cup (H \setminus T)$ intersecting $Y_3(F_p)$ satisfies
   $$N_{\mathrm{ext}}(F_p) \ge \Big\lceil \frac{\binom{p}{3}}{\max_{a+b+c=p} a b c} \Big\rceil \ge 3, \qquad \frac{\binom{p}{3}}{\max_{a+b+c=p} a b c} \ge \frac{9(p - 1)(p - 2)}{2 p^2}.$$
3. **(Conditional polynomial cell bound.)** Whenever $p_{\max}(T) \le P$, the cell satisfies $|E_T| \le k!\, P^k$, so $|E_T| = O_{\mu_0, k}(\log^k(n M))$ whenever $P = O_{\mu_0}(\log(n M))$, directly, without invoking $D_k(\dim A_T)$ or $a_2$.

## Description

Successor of S3124, refuted by `attacks/round36-referee/referee-N122.md`. What was wrong: clause 2's chain ended $9(p-1)(p-2)/(2p^2) \ge 3$, false for $p = 5, \dots, 8$. The values at $p = 5, \dots, 9$ are $2.16, 2.5, 2.76, 2.95, 3.11$. A legal instance exists: $n = 5$, $k = 1$, $T_* = 3$, $\mathbf{1}_{\Lambda_1} = \mathbf{1}_{\mathrm{Odd}} - \sum_{y \in \mathrm{Odd} \setminus \Lambda_1} \delta_y$, with the five $e_i$ as a sunflower of core 0, where the sealed middle term is $2.16$. The conclusion $N_{\mathrm{ext}} \ge 3$ survives by integrality, as the route's own proof shows ($\lceil 10/4 \rceil = 3$ and "$> 2.25$").

What changed.

- Clause 2: the two true inequalities are written apart. $\lceil\cdot\rceil \ge 3$ checks directly for $p = 5, 6, 7$ (ratios $5/2$, $5/2$, $35/12$), and for $p \ge 8$ the ratio exceeds 3. $\max abc \le (p/3)^3$ gives the second.
- Clause 3: $P_*(|T|)$ and the pointer to deprecated S3122(3) are gone, since $P_*$ was defined nowhere and occurs only in a hypothesis. It is now a plain substitution with an integer $P$.
- Clause 1: the last sentence records what the route's Erdos-Rado proof already gives, because S3366 and S3708 apply it to sets that are not cells. The list of the cases $k = 3, 5, 7$ is dropped; they are substitutions.
- $E_T \ne \emptyset$ and $k \ge 1$ are stated; $p_{\max}$ and $D_{k-1}$ need them.

Proof. Clause 1: Erdos-Rado induction in the route; a matching is a core-0 sunflower, so S3955 applies; S4090(1) gives the $D_k$ term. Clause 2: $Y_3 \cap \Lambda_k = \emptyset$ since $3k - 2r > k$. Each $y \in Y_3 \subseteq A_T$ lies outside $\Omega_T^\circ$, so in a piece of $L \cup (H \setminus T)$, or of $L \cup (H_{\mathrm{deep}} \setminus T)$ on the deep branch. Those pieces miss the petals (S3950), so S3952 bounds each by $\max abc$. A shallow piece meeting $Y_3$ only raises $N_{\mathrm{ext}}$.

Clause 3 stays conditional. No card proves $p_{\max}(T) = O(\log nM)$ in general: S3125(2) is refuted, and S3954 is a single step that does not iterate.

`uses`: S4156 is dropped, needed only by the unsealed last sentence of route clause 2. S3951 is reached through S3952.

## Evidence

- `attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md`, Section 5 (Theorem 5.1).
- `attacks/round36-referee/referee-N122.md`: table row, "Clauses that stand" and the note on S3124.
- `attacks/round35-repair/referee-R16.md`, which found the same link false and rated it Minor.

## History

- 2026-10-31 created in round 36 by agent Y14 as the successor of S3124 (`attacks/round36-referee/Y14-report.md`).
- 2026-10-31 Successor of S3124 with the true chain in clause 2; attacks/round36-referee/Y14-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N123.md`): Correct. The 'any subset' sentence is exactly the route's Erdos-Rado induction. Clause 2 covers $Y_3$ by $\mathcal E\subseteq L\cup(H\setminus T)$ on both branches, so S3952 applies; ceilings at $p=5,\dots,8$ rechecked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
