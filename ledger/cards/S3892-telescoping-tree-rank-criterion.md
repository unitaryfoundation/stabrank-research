---
id: S3892
aliases: [S3892]
kind: theorem
title: Telescoping-tree rank criterion for fixed k in 3, 5, 7 with polylog exponent k
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2342, S2880, S3887, S4090]
assumes: []
concludes: []
related: [S3029, S0622, S0623, S3885, S3886]
proofs: [attacks/round35-repair/W2-F-note.md#sec-5]
referees: [attacks/round37-referee/referee-R02.md]
superseded_by:
tags: [round35, Dicke, fixed-k, superquadratic-reduction, telescoping-tree]
lean:
statement_sha: 7575a80e958bfef3
---

## Statement

Fix $k \in \{3, 5, 7\}$, let $e_{\mathrm{sh}} = 0$, $T_* = a_N - 1 + \lceil 5k/2 \rceil$, $D_k$ as in [[S2420]], and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be a $\varpi^3$-normalized decomposition ([[S2880]]) with $M = \chi(D^n_k)$. If $\mathcal{T}$ is a tree as in [[S3887]], every $v \in \mathcal{L}_{\mathrm{reg}}$ satisfies the slicing hypothesis of [[S3887]], and $\sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k) \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$, then
$$\delta \binom{n}{k} \le \big(|\mathcal{L}_{\mathrm{lo}}| + \chi(D^n_k)\, |\mathcal{L}_{\mathrm{reg}}|\big) D_k(T_*).$$
In particular, if $|\mathcal{L}_{\mathrm{term}}| \le n^{k - 2 - \epsilon_0}$ with $0 < \epsilon_0 \le k - 2$, then $\chi(D^n_k) = \Omega_{k, \delta}(n^{2 + \epsilon_0} / (\log n)^k)$.

## Description

Successor of clause (2) of S3029, with the rate corrected as in S3891. The inequality is put in undivided form to avoid dividing by $|\mathcal{L}_{\mathrm{reg}}|$, which may vanish. The rate follows from $|\mathcal{L}_{\mathrm{lo}}| + M |\mathcal{L}_{\mathrm{reg}}| \le M |\mathcal{L}_{\mathrm{term}}|$.

By S0623, if the hypothesis holds for all large $n$ with fixed $\epsilon_0$, then $\chi(T^{\otimes m}) \ge m^{2 + \epsilon'}$ for every $\epsilon' < \epsilon_0$. The existence of such a tree is open.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 5.
- `attacks/round35-repair/referee-R13.md`, S3029 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3029(2).
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2420 gives only the definition of $D_k$; the sealed citation means S4090, same definition.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R02.md`): Correct. S3887 with $s_{\mathrm{full}}^H \ge 0$ gives the undivided inequality. $M \ge 1$ gives the $|\mathcal{L}_{\mathrm{term}}|$ form, then the rate as in S3891. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
