---
id: S3953
aliases: [S3953]
kind: theorem
title: Support of the cell polynomial on a sunflower subflat and on its codimension-2 outside subflats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2303, S2620, S2621, S2822, S2824, S2841, S3360, S3950, S3951]
assumes: []
concludes: []
related: [S3122, S3365, S3954]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-31]
referees: [attacks/round36-referee/referee-N91.md]
superseded_by:
tags: [round35, Dicke, sunflower-subflat, maximal-monomial, kraft-inequality, sinha-lovitz]
lean:
statement_sha: ed1d02dc03c34525
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 2$), fix $T_* \ge 1$, let $L, H, U_{\le T_*}$ be as in `S2621`, let $\emptyset \ne T \subseteq H$, $m := |T|$, and let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ be a $p$-sunflower ($p \ge 3$) with $\iota$, $F_p$ as in `S3360`. Put $g := \sum_{l \in T} c_l \tau_l$ on $F_p$, $P := \mathbf{1}_{g \ne 0}$, $r := \deg_{\mathbb{F}_2} P \le 3(m - 1)$, and $\psi_*(m) := \min\big(3(m - 1),\, \lceil 12\sqrt{m \log_2(2m)} \rceil\big)$.

1. $2^{p - 1 - \psi_*(m)} \le |\mathrm{supp}\, P| \le p + |(F_p \setminus \Lambda_k) \cap U_{\le T_*}| + \sum_{l' \in H \setminus T,\ F_p \cap A_{l'} \ne \emptyset} 2^{p - 1 - \rho_{l'}}$, where $\rho_{l'} = \mathrm{codim}_{F_p}(F_p \cap A_{l'}) \ge 2$.
2. Suppose $p - 1 \ge r + 2$. Parametrize $\mathrm{Odd}(\mathbb{F}_2^p)$ by $(c_1, \dots, c_{p-1})$ and let $\prod_{j \in S_*} c_j$ be a monomial of degree $r$ of $P \circ \iota$. For every pair $\{i_1, i_2\} \subseteq [p - 1] \setminus S_*$, the flat $G := \iota(\{c \in \mathrm{Odd}(\mathbb{F}_2^p) : c_{i_1} = c_{i_2} = 1\})$ has dimension $p - 3$, $G \cap \Lambda_k = \emptyset$, $P|_G$ is non-zero of degree $r$, and $|\mathrm{supp}\, P \cap G| \ge 2^{p - 3 - \psi_*(m)}$. Consequently
$$\sum_{l' \in H \setminus T,\ G \cap A_{l'} \ne \emptyset} 2^{-\mathrm{codim}_G(G \cap A_{l'})} \ge 2^{-\psi_*(m)} - |L|\, 2^{T_* - (p - 3)}.$$

## Description

Clauses (1), (2) of S3122, which are correct as sealed; S3122 itself is deprecated because of clause (3), see S3954. They are kept in one card because both are the same count, on $F_p$ and on a codimension-2 subflat that avoids the layer. Pinning two petal coordinates to 1 forces $|c| \ge 3$, so $G$ misses $\Lambda_k$ at codimension 2 instead of the $k + 1$ of S2824. Maximality of $\deg$ keeps the coefficient of the monomial after pinning.

Only the high-cell branch $C_T^H$ is treated, as in the route.

## Evidence

Route 42 Theorem 3.1(1), (2), read with S3951 for $\rho_{l'}$ and S3950 for the hypothesis of S3951. Referee: `attacks/round35-repair/referee-R16.md`, S3122: (1), (2) Correct; the bound $2^{d - 12\sqrt{\cdot}}$ of S2303 needs no side condition.

## History

- 2026-10-30 created in round 35 by agent W2-I from clauses (1), (2) of S3122.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N91.md`): Correct. Both clauses rechecked: S2620(3) and S2303(2) on $F_p$ and $G$, S2621(1) for the covering, S3951 for $\rho_{l'}\ge2$, top monomial survives pinning, division by $2^{p-3}$ gives the display. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
