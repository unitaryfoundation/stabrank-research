---
id: S2888
aliases: [S2888]
kind: theorem
title: Greedy maximal-core hub refinement and polynomial-in-codimension leaf bound for telescoping hub trees
status: refuted
priority: normal
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2881, S3797, S3880, S3887, S4040]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2422]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-5, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, core-refinement, telescoping-tree, leaf-count, codimension-bound, round31]
superseded_by: S4162
statement_sha: d9f3e6866b0f5da6
---

## Statement

In the setting of [[S2883]] and [[S2887]]:
1. **(Greedy Core-Regular Refinement of Any Heavy Hub):** Let $F_0 = A_{T_0}$ ($T_0 \subseteq H_{\mathrm{deep}}$, $|T_0| = r_0 \ge 2$) be an intersection flat, fix $\mu_{\max} \ge r_0$, and set
   $$\mathrm{Codim}_{\max}(r_0, \mu_{\max}) := \sum_{s=r_0}^{\mu_{\max}-1} \big(3s + \lceil\log_2 M\rceil + 1\big) = \frac{3}{2}(\mu_{\max} - r_0)(\mu_{\max} + r_0 - 1) + (\mu_{\max} - r_0)\big(\lceil\log_2 M\rceil + 1\big).$$
   If $\dim F_0 > T_* + \mathrm{Codim}_{\max}(r_0, \mu_{\max}) + 3\mu_{\max} + \lceil\log_2 M\rceil + 1$, then repeatedly replacing $F_i$ by $F_{i+1} := F_i \cap A_{l'_{i+1}}$ whenever $B_{\mathrm{full}}^{\mathrm{bad}}(F_i) \ne \emptyset$ (where $l'_{i+1} \in F_{\mathrm{prop}}^{\mathrm{deep}}(F_i)$ has $\mathrm{codim}_{F_i}(F_{i+1}) \le 3|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)| + \lceil\log_2 M\rceil + 1$ by [[S2883]](1)) either:
   - terminates in $q \le \mu_{\max} - r_0$ steps at a core-regular flat $F^{\mathrm{core}} = F_q$ with $|F_{\mathrm{full}}^{\mathrm{deep}}(F^{\mathrm{core}})| \ge r_0 + q$, $\mathrm{codim}_{F_0}(F^{\mathrm{core}}) \le \mathrm{Codim}_{\max}(r_0, |F_{\mathrm{full}}^{\mathrm{deep}}(F^{\mathrm{core}})|)$, and $g_{\mathrm{full}, F^{\mathrm{core}}}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F^{\mathrm{core}}$; or
   - reaches a flat $F_q$ of dimension $\dim F_q \ge \dim F_0 - \mathrm{Codim}_{\max}(r_0, \mu_{\max})$ on which $|F_{\mathrm{full}}^{\mathrm{deep}}(F_q)| \ge \mu_{\max}$.
2. **(Polynomial-in-Codimension Leaf Bound for Bounded-Depth Hub Trees):** Any telescoping hub-elimination tree $\mathcal{T}$ with maximum outer-branching codimension $m_u \le m_*$, at most $D$ outer steps, and at most $I_*$ inner hub steps along every root-to-leaf path satisfies
   $$|\mathcal{L}_{\mathrm{term}}| \le \sum_{j=0}^D \binom{j + I_*}{I_*} m_*^j \le (I_* + 1)(m_* + I_* + 1)^D.$$

## Description

Proves that any high-dimensional intersection flat $A_{T_0}$ can be greedily refined by bounded-codimension steps until it is either core-regular ($g_{\mathrm{full}}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$ everywhere on $F^{\mathrm{core}}$, enabling [[S2883]](2)) or accumulates $\ge \mu_{\max}$ full-support deep pieces, and bounds the leaf count of any telescoping hub tree polynomially in $m_*$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 5.2 (Theorem 5.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N14.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 attacks/round35-repair/W2-A-report.md: needs S2883(1) only, now S3797, S3880; (2) is a path count of its own.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: only the tree definition of S2887, now S3887; (1) also needs the inclusion of S2883(1), which S3880 does not state, now S4040.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Wrong. Clause 2 closed form is false: $I_*=1$, $m_*=8$, $D=2$ gives $209>200$; a realised tree with $I_*=2$, $m_*=28$, $D=3$ has $90217>89373$ leaves. Clause 1 and the sum bound stand. |
- 2026-10-30 Closed form of clause 2 false: $I_*=1$, $m_*=8$, $D=2$ gives $209>200$ (attacks/round36-referee/referee-N14.md); the rest stands as S4162, attacks/round36-referee/Z9-report.md.
