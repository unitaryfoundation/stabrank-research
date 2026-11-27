---
id: S3894
aliases: [S3894]
kind: theorem
title: Conditional rank bound at k = 5 for a hub tree of budget M^(3/2 - eps)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2342, S2880, S3883, S4090]
assumes: []
concludes: []
related: [S3029, S0622, S0623, S3885]
proofs: [attacks/round35-repair/W2-F-note.md#sec-5]
referees: [attacks/round37-referee/referee-R02.md]
superseded_by:
tags: [round35, Dicke, k5, recursive-hub-tree, superquadratic-reduction]
lean:
statement_sha: 5846c522f0704cca
---

## Statement

Let $k = 5$, $e_{\mathrm{sh}} = 0$, $T_* = a_N - 1 + \lceil 25/2 \rceil$, $D_5$ as in [[S2420]], and let $\mathbf{1}_{\Lambda_5} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be a $\varpi^3$-normalized decomposition ([[S2880]]) with $M = \chi(D^n_5)$. Let $\mathcal{H}$ be a tree as in [[S3883]] with $B_{\mathrm{tot}} \le c M^{3/2 - \epsilon_0}$ non-root nodes, $c > 0$, $0 < \epsilon_0 \le 3/2$, such that $\sum_{u \in \mathcal{V}} (|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u)| + h_{\Delta_3^{\mathrm{out}}(F_u)}(5)) \le (1 - \delta)\binom{n}{5}$ for some $\delta \in (0, 1]$. Then
$$\chi(D^n_5) = \Omega_{\delta, c}\!\left(\Big(\frac{n}{\log n}\Big)^{10/(5 - 2\epsilon_0)}\right).$$

## Description

Successor of the $k = 5$ bullet of S3029(3). The exponent of $n$ is the sealed $2 + \frac{4\epsilon_0}{5 - 2\epsilon_0} = \frac{10}{5 - 2\epsilon_0}$. The polylog is corrected: with S2420's $D_5$, $D_5(T_*) = \Theta((\log n)^5)$, and inverting gives $(\log n)^{10/(5 - 2\epsilon_0)}$. Even with the sealed $D_5$ the stated $(\log n)^{4/5}$ was wrong (R13). The range $\epsilon_0 \le 3/2$ is added, as $B_{\mathrm{tot}} + 1 \le (c + 1) M^{3/2 - \epsilon_0}$ needs it.

The sealed card restricted the tree to pairs and triples; the proof does not use that.

By S0623, if the hypothesis holds for all large $n$ with fixed $\epsilon_0$, then $\chi(T^{\otimes m}) \ge m^{2 + \epsilon'}$ for every $\epsilon' < 4\epsilon_0 / (5 - 2\epsilon_0)$. The hypothesis is open.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 5.
- `attacks/round35-repair/referee-R13.md`, S3029 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3029(3), k = 5.
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2420 gives only the definition of $D_5$; the sealed citation means S4090, same definition.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R02.md`): Correct. S3883 with $B_{\mathrm{tot}}+1 \le (c+1)M^{3/2-\epsilon_0}$ gives $\delta\binom n5 \le (c+1)M^{5/2-\epsilon_0}D_5(T_*)$. Inversion gives exponent $10/(5-2\epsilon_0)$, constant uniform in $\epsilon_0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
