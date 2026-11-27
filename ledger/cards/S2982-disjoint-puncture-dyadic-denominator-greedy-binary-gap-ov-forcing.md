---
id: S2982
title: Disjoint-puncture dyadic denominator law and greedy binary gap under overlap cap
kind: theorem
status: refereed
priority: archived
tags: [project-b, s0045, s0351, s2149, s2842, s2801, kraft-inequality, dyadic-fractions, overlap-pruning, codim-2]
uses: [S0001, S0004, S2100, S2142, S2240, S2780, S4156]
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S2981, S2983, S2984, S2985, S2986, S2801]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md]
created: 2026-10-22
date: 2026-10-22
referees: [attacks/round35-repair/referee-R11.md]
statement_sha: 0bd35ddddb0ec746
---

## Statement

Let $F = \operatorname{aff}_{\mathbb{F}_2}(E) \subseteq F_*(T)$ be the affine hull of any nonempty subset $\emptyset \ne E \subseteq \Omega_T^\circ$ with $\dim F = d \ge 2$, and let

$$
\mathcal{I}_H^*(F) := \{l' \in H \setminus T : F \cap A_{l'} \ne \emptyset\} = \{l'_1, \dots, l'_q\}
$$

be the active external punctures on $F$, with codimensions $c_j := \operatorname{codim}_F(F \cap A_{l'_j})$ ordered so that $2 \le c_1 \le c_2 \le \dots \le c_q \le d$. Set $c_{\max} := \max_{1 \le j \le q} c_j$ (with $c_{\max} = 0$ if $q = 0$), and define the union-cover density and Kraft sum

$$
\beta(F) := \frac{|U_T^{H,*}(F)|}{2^d} = \frac{\left|\bigcup_{j=1}^q (F \cap A_{l'_j})\right|}{2^d}, \qquad \mathcal{K}_H(F) := \sum_{j=1}^q 2^{-c_j}.
$$

Then:

1. **Quadrupled Codimension-2 Kraft Floor:** Every $l'_j \in \mathcal{I}_H^*(F)$ satisfies $c_j \ge 2$, so $2^{-c_j} \le 1/4$ and
   $$
   q = |\mathcal{I}_H^*(F)| \ge 4 \mathcal{K}_H(F) \ge 4 \beta(F).
   $$
   In particular, if $\beta(F) > 3/4$, then $q \ge 4$; and if $\beta(F) = 1 - \varepsilon$, then $q \ge \lceil 4(1 - \varepsilon) \rceil$.

2. **Pairwise-Disjoint Puncture Regime ($F \cap \operatorname{Ov}_{|T|+2}(H) = \emptyset$):** Suppose no two distinct external lines $l'_i \ne l'_j \in \mathcal{I}_H^*(F)$ intersect inside $F$ (equivalently, $F \cap \operatorname{Ov}_{|T|+2}(H) = \emptyset$). Then the punctured subflats $F \cap A_{l'_1}, \dots, F \cap A_{l'_q}$ are pairwise disjoint inside $F$, and:
   - **(a) Exact Additivity and Quarter-Space Cap on Codimension-2 Punctures:**
     $$
     \beta(F) = \mathcal{K}_H(F) = \sum_{j=1}^q 2^{-c_j} \le 1 - \frac{|E|}{2^d} < 1,
     $$
     and at most **three** external lines can cut $F$ in codimension $2$:
     $$
     |\{l' \in \mathcal{I}_H^*(F) : \operatorname{codim}_F(F \cap A_{l'}) = 2\}| \le 3.
     $$
     In particular, if $q \ge 4$, then $c_j \ge 3$ for all $j \ge 4$.
   - **(b) Parallel-Translation Exclusion:** For every $j \in \{1, \dots, q\}$, the linear subspace $V_j \subseteq \mathbb{F}_2^d$ parallel to $F \cap A_{l'_j}$ has $\dim(V_i \cap V_j) \ge 1$ whenever $c_i + c_j \le d - 1$. In particular, for any two punctures with $c_i = c_j = 2$ and $d \ge 5$, $\dim(V_i \cap V_j) \ge d - 4 \ge 1$, so $F \cap A_{l'_i}$ and $F \cap A_{l'_j}$ share a common non-zero parallel direction and are separated by a non-zero translation vector in $F / (V_i + V_j)$.
   - **(c) Dyadic Denominator Law:** Because $\beta(F) = \sum_{j=1}^q 2^{-c_j} < 1$ is an integer multiple of $2^{-c_{\max}}$,
     $$
     \beta(F) \le 1 - 2^{-c_{\max}}, \qquad |F \setminus U_T^{H,*}(F)| \ge \max\!\left(2^{d - c_{\max}},\; |E|\right).
     $$
   - **(d) Greedy Binary-Expansion Gap in $q$:** For every $q \ge 1$ with $F \cap \operatorname{Ov}_{|T|+2}(H) = \emptyset$,
     $$
     \beta(F) = \sum_{j=1}^q 2^{-c_j} \le \begin{cases}
     q / 4, & \text{if } 1 \le q \le 3, \\
     1 - 2^{-(q-1)}, & \text{if } q \ge 3,
     \end{cases}
     $$
     with equality for $q \ge 3$ if and only if $(c_1, c_2, c_3, c_4, \dots, c_q) = (2, 2, 2, 3, 4, \dots, q-1)$. Consequently,
     $$
     |F \setminus U_T^{H,*}(F)| \ge \max\!\left(2^{d - (q-1)},\; 2^{d - c_{\max}},\; |E|\right) \qquad (\forall q \ge 3).
     $$

3. **Unconditional Deeper-Overlap Forcing Criterion:** Whenever the active puncture budget on $F = \operatorname{aff}_{\mathbb{F}_2}(E)$ satisfies either
   $$
   \mathcal{K}_H(F) > 1 - \frac{|E|}{2^d} \qquad \text{or} \qquad \beta(F) > 1 - 2^{-\min(q-1,\, c_{\max})} \quad (q \ge 3),
   $$
   there exist distinct $l'_i \ne l'_j \in \mathcal{I}_H^*(F)$ such that
   $$
   F \cap A_{l'_i} \cap A_{l'_j} \ne \emptyset \implies F \cap \operatorname{Ov}_{|T|+2}(H) \ne \emptyset,
   $$
   yielding a deeper cell $T' \supseteq T \cup \{l'_i, l'_j\}$ with $|T' \cap H| \ge |T \cap H| + 2$ meeting $F$ in codimension $\operatorname{codim}_F(F \cap A_{T'}) \ge 2$.

## Proof summary

1. By `S2801`(1)--(2) and `S2842`(1) applied to $E \subseteq \Omega_T^\circ$, no external line meets $E$, so $c_j = \operatorname{codim}_F(F \cap A_{l'_j}) \ge 2$ for all $1 \le j \le q$, giving $2^{-c_j} \le 1/4$ and $\beta(F) \le \mathcal{K}_H(F) \le q/4$.
2. When $F \cap \operatorname{Ov}_{|T|+2}(H) = \emptyset$, the sets $F \cap A_{l'_j}$ are pairwise disjoint inside $F \setminus E$, so $\sum_{j=1}^q 2^{d - c_j} = |U_T^{H,*}(F)| \le 2^d - |E| < 2^d$. Dividing by $2^d$ gives $\beta(F) = \mathcal{K}_H(F) \le 1 - |E|/2^d < 1$. Four punctures of codimension $2$ would give $\sum_{j=1}^4 2^{-c_j} = 1$, impossible. Multiplying $\sum_{j=1}^q 2^{-c_j} < 1$ by $2^{c_{\max}}$ yields an integer $\le 2^{c_{\max}} - 1$, proving $\beta(F) \le 1 - 2^{-c_{\max}}$. By induction on $q \ge 3$, if $S_q = \sum_{j=1}^q 2^{-c_j} < 1$ with $c_1 \ge 2$, then $S_{q-1} = S_q - 2^{-c_q} < 1$; if $c_q \ge q$ then $S_q \le (1 - 2^{-(q-1)}) + 2^{-q} = 1 - 2^{-q} < 1 - 2^{-(q-1)}$ unless $c_q \le q-1$, in which case $S_{q-1} < 1 - 2^{-c_q} \le 1 - 2^{-(q-1)}$ has denominator dividing $2^{c_q} \le 2^{q-1}$, so $S_{q-1} \le 1 - 2 \cdot 2^{-c_q}$ and $S_q = S_{q-1} + 2^{-c_q} \le 1 - 2^{-c_q} \le 1 - 2^{-(q-1)}$.
3. Contrapositive of (2a), (2c), and (2d).

Full details are given in Theorem 3.1 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Minor. Thm 3.1 proves 1, 2a, 2c, 2d. Clauses 2b and 3 are not in the route but follow in two lines. "Equivalently" needs $T\subseteq H$. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route Thm 3.1 takes $c_j\ge2$ from S2842(2), S2801(1).
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2980 entry dropped; text never cites S2980, its codimension input is S2842(2).
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; $c_j\ge2$ is S2842(2) for $E$ in layer, as route Thm 3.1 has it; clause 2 is a disjoint count.
- 2026-10-30 attacks/round36-referee/Z7-report.md: route 35 never names S2784; $c_j\ge2$ comes from the hull law, S2842(2) or its successor.
- 2026-10-30 Its $c_j\ge2$ is S2842(2) for $E$ in the layer, unchanged in S4156(2); attacks/round36-referee/Z8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
