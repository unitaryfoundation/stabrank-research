---
id: S4162
aliases: [S4162]
kind: theorem
title: Greedy core-regular refinement of a heavy hub and leaf count of a telescoping coset tree
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S3797, S3880, S3887, S4040]
assumes: []
concludes: []
related: [S2888, S2883, S2887, S3022, S3784]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-5, attacks/round36-referee/referee-N14.md]
referees: [attacks/round37-referee/referee-R33.md]
superseded_by:
tags: [round36, Dicke, core-refinement, telescoping-tree, leaf-count]
lean:
statement_sha: bbee36f0792b6ff4
---

## Statement

In the setting and notation of [[S3797]]:
1. **(Greedy core-regular refinement of a heavy hub):** Let $F_0 = A_{T_0}$ ($T_0 \subseteq H_{\mathrm{deep}}$, $|T_0| = r_0 \ge 2$) be an intersection flat, fix $\mu_{\max} \ge r_0$, and set
   $$\mathrm{Codim}_{\max}(r_0, \mu_{\max}) := \sum_{s=r_0}^{\mu_{\max}-1} \big(3s + \lceil\log_2 M\rceil + 1\big) = \frac{3}{2}(\mu_{\max} - r_0)(\mu_{\max} + r_0 - 1) + (\mu_{\max} - r_0)\big(\lceil\log_2 M\rceil + 1\big).$$
   If $\dim F_0 > T_* + \mathrm{Codim}_{\max}(r_0, \mu_{\max}) + 3\mu_{\max} + \lceil\log_2 M\rceil + 1$, then repeatedly replacing $F_i$ by $F_{i+1} := F_i \cap A_{l'_{i+1}}$ while $B_{\mathrm{full}}^{\mathrm{bad}}(F_i) \ne \emptyset$ and $|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)| < \mu_{\max}$, where $l'_{i+1} \in F_{\mathrm{prop}}^{\mathrm{deep}}(F_i)$ has $\mathrm{codim}_{F_i}(F_{i+1}) \le 3|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)| + \lceil\log_2 M\rceil + 1$ (such a piece exists, by [[S3880]]), either:
   - terminates in $q \le \mu_{\max} - r_0$ steps at a core-regular flat $F^{\mathrm{core}} = F_q$ with $|F_{\mathrm{full}}^{\mathrm{deep}}(F^{\mathrm{core}})| \ge r_0 + q$, $\mathrm{codim}_{F_0}(F^{\mathrm{core}}) \le \mathrm{Codim}_{\max}(r_0, |F_{\mathrm{full}}^{\mathrm{deep}}(F^{\mathrm{core}})|)$, and $g_{\mathrm{full}, F^{\mathrm{core}}}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F^{\mathrm{core}}$; or
   - reaches a flat $F_q$ of dimension $\dim F_q \ge \dim F_0 - \mathrm{Codim}_{\max}(r_0, \mu_{\max})$ on which $|F_{\mathrm{full}}^{\mathrm{deep}}(F_q)| \ge \mu_{\max}$.
2. **(Leaf count of bounded-depth trees):** Any rooted telescoping coset decision tree $\mathcal{T}$ of [[S3887]] with $m_u \le m_*$ at every internal node, at most $D$ outer steps and at most $I_*$ inner steps along every root-to-leaf path satisfies
   $$|\mathcal{L}_{\mathrm{term}}| \le \sum_{j=0}^D \binom{j + I_*}{I_*} m_*^j \le \binom{D + I_* + 1}{I_* + 1} \max(1, m_*)^D.$$

## Description

Successor of S2888.

What was wrong: the closed form $(I_* + 1)(m_* + I_* + 1)^D$ of S2888(2). At $I_*=1$, $m_*=8$, $D=2$ the sum is $209 > 200$. Referee N14 also realises a tree with $I_*=2$, $m_*=28$, $D=3$ and $90217 > 89373$ leaves, so the end-to-end bound fails too.

What changed: the closed form is replaced by the hockey-stick sum, which is the replacement N14 gives. The setting no longer names the refuted S2883 and S2887: it is S3797, S4040, S3880 for clause 1 and the tree of S3887 for clause 2. S3880 takes over from S2142 and S2421. The loop now states its stopping rule $|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)| < \mu_{\max}$, which the existence of $l'_{i+1}$ needs.

Proof. (1) Put $s_i = |F_{\mathrm{full}}^{\mathrm{deep}}(F_i)|$. The $s_i$ strictly increase from $s_0 \ge r_0$, so the step codimensions are bounded by distinct terms of $\mathrm{Codim}_{\max}$. Hence $\dim F_i > T_* + 3\mu_{\max} + \lceil\log_2 M\rceil + 1$ at every step. While $s_i < \mu_{\max}$ this gives the first hypothesis of S3880, whose quantity $A$ is at most $3(s_i - 1)$. So $B_{\mathrm{full}}^{\mathrm{bad}}(F_i) \ne \emptyset$ forces a piece of $F_{\mathrm{prop}}^{\mathrm{deep}}(F_i)$ of codimension $\le A + \lceil\log_2 M\rceil$ in $F_i$.

(2) A leaf is fixed by its sequence of edge types and the labels of its outer edges. Pad a path with fewer than $I_*$ inner edges by trailing inner edges; for fixed $j$ this is injective, since leaves are prefix-free. That gives $\binom{j+I_*}{I_*} m_*^j$ for $j$ outer edges. The second inequality is $\sum_{j=0}^D \binom{j+I_*}{I_*} = \binom{D+I_*+1}{I_*+1}$.

## Evidence

- `attacks/round31-argon/30-telescoping-coset-hub-elimination.md`, Theorem 5.2 and its proof.
- `attacks/round36-referee/referee-N14.md`, S2888: counterexamples, padding, replacement form.

## History

- 2026-10-30 created in round 36 by agent Z9, successor of S2888.
- 2026-10-30 Created in round 36 by agent Z9, successor of S2888; see attacks/round36-referee/Z9-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R33.md`): Correct. $s_i$ strictly increase, so step costs are distinct terms; S3880's contrapositive gives each step. Padding is injective for fixed $j$; the hockey-stick identity gives the closed form. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
