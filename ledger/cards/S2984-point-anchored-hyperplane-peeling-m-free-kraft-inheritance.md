---
id: S2984
title: Point-anchored hyperplane peeling inside the cell hull and M-free Multiplicity-Kraft inheritance
kind: theorem
status: refuted
priority: high
tags: [project-b, s0045, s0351, s2149, s2780, s2784, s2842, hyperplane-peeling, multiplicity-kraft, m-free]
uses: [S0001, S0004, S0041, S0420, S0425, S2100, S2142, S2240, S2484, S2620, S2780, S2784, S2801, S2825, S2842, S2980, S2982, S2983, S3760]
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S2985, S2986]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3868
statement_sha: 6f24f05846bdc8ab
---

## Statement

Let $F \subseteq F_*(T)$ be an in-layer hull or parity sub-hull of dimension $d = \dim_{\mathbb{F}_2} F \ge 2$ anchored at $x_0 \in F \cap \Omega_T^\circ$. For every external line $l' \in \mathcal{I}_H^*(F) = \{l' \in H \setminus T : F \cap A_{l'} \ne \emptyset\}$, let $c_{l'}(F) := \operatorname{codim}_F(F \cap A_{l'}) \ge 2$, and choose a pair of independent affine-linear equations $\alpha_{l',1}(x) = 1$, $\alpha_{l',2}(x) = 1$ on $F$ cutting out a codimension-2 envelope $B_{l'}(F) \supseteq F \cap A_{l'}$ inside $F$ with $\alpha_{l',1}(x_0) = \alpha_{l',2}(x_0) = 0$ (which exists by `S2980`(2)). Then:

1. **Point-Anchored Hyperplane Peeling Preserves Anchor Non-Vanishing and Codimension-1/2 Cuts:** For any $r$ external lines $l'_1, \dots, l'_r \in \mathcal{I}_H^*(F)$ and any choice of one anchor-vanishing linear form $\gamma_j \in \{\alpha_{l'_j,1},\, \alpha_{l'_j,2},\, \alpha_{l'_j,1} \oplus \alpha_{l'_j,2}\}$ per line ($1 \le j \le r$), the point-anchored slice
   $$
   F_J := \{x \in F : \gamma_1(x) = \dots = \gamma_r(x) = 0\} \ni x_0
   $$
   has $\dim F_J \ge d - r$, satisfies $P_T^{\ne 0}(x_0) = 1$ (so $P_T^{\ne 0}|_{F_J} \not\equiv 0$ with $\operatorname{deg}(P_T^{\ne 0}|_{F_J}) \le D_T(F)$), and completely misses the punctured subflats $F \cap A_{l'_1}, \dots, F \cap A_{l'_r}$:
   $$
   F_J \cap A_{l'_j} = \emptyset \qquad (\forall j \in \{1, \dots, r\}).
   $$
   Moreover, for every remaining line $l' \in \mathcal{I}_H^*(F) \setminus \{l'_1, \dots, l'_r\}$ with $F_J \cap A_{l'} \ne \emptyset$,
   $$
   \max(1,\; c_{l'}(F) - r) \le \operatorname{codim}_{F_J}(F_J \cap A_{l'}) \le c_{l'}(F),
   $$
   and passing to the sub-hull $F_*(T; F_J) := \operatorname{aff}_{\mathbb{F}_2}(F_J \cap \Omega_T^\circ) \subseteq F_J$ automatically restores $\operatorname{codim}_{F_*(T; F_J)}(F_*(T; F_J) \cap A_{l'}) \ge 2$ for all $l' \in (L \cup H) \setminus T$.

2. **Point-Anchored Multiplicity-Kraft Inheritance on $F_J$ ($M$-Free):** If $\dim F_J = d_J \ge d_0^*(D_T(F), k)$ and all deeper cells of multiplicity $\ge |T| + \mu + 1$ ($\mu \ge 1$) have already been pruned on $F_J$ (so $F_J \cap U_{\le T_*} = \emptyset$ and $F_J \cap \operatorname{Ov}_{|T|+\mu+1}(H) = \emptyset$), then every point $x \in \operatorname{supp}(P_T^{\ne 0}|_{F_J}) \setminus \Omega_T^\circ$ lies in at least $1$ and at most $\mu$ subflats $F_J \cap A_{l'}$ ($l' \in \mathcal{I}_H^*(F) \setminus \{l'_1, \dots, l'_r\}$), and
   $$
   \frac{2^{d_J - D_T(F)} - D_k(d_J)}{2^{d_J}} \le \beta(F_J) \le \sum_{l' \in \mathcal{I}_H^*(F) \setminus \{l'_1, \dots, l'_r\}} 2^{-\operatorname{codim}_{F_J}(F_J \cap A_{l'})} \le \mu \cdot \beta(F_J) \le \mu \left(1 - \frac{|F_J \cap \Omega_T^\circ|}{2^{d_J}}\right).
   $$
   In particular, the number of active external lines surviving on $F_J$ with codimension $\le c$ is bounded completely independently of $M = |H|$:
   $$
   \left|\{l' \in \mathcal{I}_H^*(F) \setminus \{l'_1, \dots, l'_r\} : F_J \cap A_{l'} \ne \emptyset,\; \operatorname{codim}_{F_J}(F_J \cap A_{l'}) \le c\}\right| \le \mu \cdot 2^c \left(1 - \frac{|F_J \cap \Omega_T^\circ|}{2^{d_J}}\right) < \mu \cdot 2^c.
   $$
   For $\mu = 1$ ($F_J \cap \operatorname{Ov}_{|T|+2}(H) = \emptyset$) and $c = 2$, at most $3$ external lines cut $F_J$ in codimension $2$; for $\mu = 2$ ($F_J \cap \operatorname{Ov}_{|T|+3}(H) = \emptyset$) and $c = 2$, at most $7$ external lines cut $F_J$ in codimension $2$.

## Proof summary

1. Since $x_0 \in F \cap \Omega_T^\circ$, $x_0 \notin A_{l'}$ for every $l' \in \mathcal{I}_H^*(F)$ and $c_{l'}(F) \ge 2$ by `S2980`(2). Thus $F \cap A_{l'}$ is contained in a codimension-2 subflat $B_{l'}(F) \subseteq F$ not containing $x_0$, defined by $\alpha_{l',1}(x) = \alpha_{l',2}(x) = 1$ with $\alpha_{l',1}(x_0) = \alpha_{l',2}(x_0) = 0$. Setting $\gamma_j(x) = 0$ keeps $x_0 \in F_J$ while forcing $F_J \cap B_{l'_j}(F) = \emptyset$, so $F_J \cap A_{l'_j} = \emptyset$. Because $x_0 \in F_J \cap \Omega_T^\circ$, $F_J \cap A_{l'} \ne F_J$ for all $l' \in (L \cup H) \setminus T$, giving $\operatorname{codim}_{F_J}(F_J \cap A_{l'}) \ge 1$, and restricting to $F_*(T; F_J) = \operatorname{aff}_{\mathbb{F}_2}(F_J \cap \Omega_T^\circ)$ restores codimension $\ge 2$ by `S2980`(2).
2. Under $F_J \cap \operatorname{Ov}_{|T|+\mu+1}(H) = \emptyset$, no point of $F_J$ can belong to $\mu + 1$ distinct external flats $A_{l'}$ ($l' \in H \setminus T$), since their intersection with $A_T$ would belong to $\operatorname{Ov}_{|T|+\mu+1}(H)$. Applying point-multiplicity double counting (`S2780`, `S2784`) on $F_J$ yields the two-sided Multiplicity-Kraft sandwich and the $M$-free cap $\le \mu \cdot 2^c (1 - |F_J \cap \Omega_T^\circ|/2^{d_J}) < \mu \cdot 2^c$.

Full details are given in Theorem 5.1 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R11.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Wrong. $\gamma=\alpha_{l',1}\oplus\alpha_{l',2}$ vanishes on the envelope, so $F_J\supseteq F\cap A_{l'}\ne\emptyset$, against the claimed $F_J\cap A_{l'}=\emptyset$. Everything else holds once that option i
- 2026-10-30 attacks/round35-repair/recard-35-report.md: notation only, route section 5 never cites S2981; own status governed by R11 Wrong.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong; third option $\gamma=\alpha_{l',1}\oplus\alpha_{l',2}$ vanishes on the envelope; S3868 keeps forms with value 1 on $F\cap A_{l'}$, S3869 is clause 2.
