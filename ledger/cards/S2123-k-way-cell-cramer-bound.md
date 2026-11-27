---
id: S2123
aliases: [S2123]
kind: proposition
title: "k-way cell 0/1 Cramer cofactor valuation bound"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0420, S2100]
assumes: []
concludes: []
related: [S2122, S2124, S1040, S1901]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by:
tags: [zero-one-target, cramer-rule, hadamard-bound, local-rank, valuation-bound]
statement_sha: c137159c71f48dbb
---

## Statement

Let $T \in \mathcal{T}$ be a realised $k$-way cell with local rank $\rho_T = \dim_K V(C_T) \ge 1$. Choose a locally independent subset $I \subseteq T$ of size $\rho_T$ and a witness set $X_T = \{x_1, \dots, x_{\rho_T}\} \subseteq C_T$ such that $N'_T = (\tau_l(x_r))_{r \in [\rho_T], l \in I} \in \mu_4^{\rho_T \times \rho_T}$ is invertible. For $t|_{C_T} \in V(C_T) \cap \{0,1\}^{C_T}$, write $t|_{C_T} = \sum_{l \in I} c_l s_l|_{C_T}$, so $c_l = \Delta_l / \det(N'_T)$ where $\Delta_l$ is the determinant obtained by replacing column $l$ of $N'_T$ with $t|_{X_T} \in \{0,1\}^{\rho_T}$. Let $w = |\{r \in [\rho_T] : t(x_r) = 1\}|$ be the Hamming weight of $t|_{X_T}$.

1. If $w = 0$, then $c_l = 0$ for all $l \in I$ and $t|_{C_T} \equiv 0$.
2. If $w \ge 1$, then for every $l \in I$,
   $$v_\varpi(\Delta_l) \ge \max(\rho_T - 2,\ w - 1) \qquad (\text{resp. } v_\varpi(\Delta_l) \ge 2\max(\rho_T - 2,\ w - 1) \text{ when } N'_T \in \{\pm 1\}^{\rho_T \times \rho_T}),$$
   and $|\Delta_l| \le (\rho_T - 1)^{(\rho_T - 1)/2}$, hence
   $$-v_\varpi(c_l) = v_\varpi(\det N'_T) - v_\varpi(\Delta_l) \le v_\varpi(\det N'_T) - \max(\rho_T - 2,\ w - 1) \le s(\rho_T).$$

## Notes

Proposition 1.4 of `attacks/round30-structure/23-cell-01-rank.md`. Subtracting one row with $t(x_r) = 1$ from the other $w - 1$ rows with $t(x_{r'}) = 1$ clears the $0/1$ column to a single $1$ and creates $w - 1$ rows in $(1+i)\mathbb{Z}[i]$ (or $2\mathbb{Z}$ in the real case), sharpening the generic Cramer bound on $0/1$ targets.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.4): Cramer row-subtraction bound on the 0/1 target column verified. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
