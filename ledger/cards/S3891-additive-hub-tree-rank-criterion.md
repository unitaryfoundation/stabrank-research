---
id: S3891
aliases: [S3891]
kind: theorem
title: Additive hub-tree rank criterion for fixed k in 3, 5, 7 with polylog exponent k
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
tags: [round35, Dicke, fixed-k, superquadratic-reduction, recursive-hub-tree]
lean:
statement_sha: 3b446dac7b2becd0
---

## Statement

Fix $k \in \{3, 5, 7\}$, let $e_{\mathrm{sh}} = 0$, $T_* = a_N - 1 + \lceil 5k/2 \rceil$ ($a_N = \lceil\log_2\binom{n}{k}\rceil$), and let $D_k(d) = \sum_{j \le k} \binom{d}{j}$ ([[S2420]]). Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be a $\varpi^3$-normalized decomposition ([[S2880]]) with $M = \chi(D^n_k)$. If $\mathcal{H}$ is a tree as in [[S3883]] with $B_{\mathrm{tot}}$ non-root nodes and, for some $\delta \in (0, 1]$,
$$\sum_{u \in \mathcal{V}} \Big(\big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u)\big| + h_{\Delta_3^{\mathrm{out}}(F_u)}(k)\Big) \le (1 - \delta)\binom{n}{k},$$
then
$$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{(B_{\mathrm{tot}} + 1) D_k(T_*)}.$$
In particular, if $B_{\mathrm{tot}} \le n^{k - 2 - \epsilon_0}$ with $0 < \epsilon_0 \le k - 2$, then $\chi(D^n_k) = \Omega_{k, \delta}(n^{2 + \epsilon_0} / (\log n)^k)$.

## Description

Successor of clause (1) of S3029. The inequality is unchanged. The rate is corrected: the sealed card has $D_k(T_*) = O_k((\log n)^{\lfloor k/2 \rfloor})$, citing S2140, which says nothing about slices. With S2420's $D_k$ one has $D_k(T_*) = \Theta_k((\log n)^k)$ (R13). The exponent $n^{2 + \epsilon_0}$ survives; only the polylog worsens. The range $\epsilon_0 \le k - 2$ is added, as $B_{\mathrm{tot}} + 1 \le 2 n^{k - 2 - \epsilon_0}$ needs it. The tree's nodes need satisfy only the slicing inequality of S3883; S3885 and S3886 give proved sufficient conditions.

By S0623, if the hypothesis holds for all large $n$ with fixed $\epsilon_0$, then $\chi(T^{\otimes m}) \ge m^{2 + \epsilon'}$ for every $\epsilon' < \epsilon_0$. The existence of such a tree is open.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 5.
- `attacks/round35-repair/referee-R13.md`, S3029 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3029(1).
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2420 gives only the definition of $D_k$; the sealed citation means S4090, same definition.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R02.md`): Correct. Second inequality of S3883 plus the hypothesis gives $\delta\binom nk \le (B_{\mathrm{tot}}+1)MD_k(T_*)$. Rate follows from $T_* \le k\log_2 n + O_k(1)$ and $B_{\mathrm{tot}}+1 \le 2n^{k-2-\epsilon_0}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
