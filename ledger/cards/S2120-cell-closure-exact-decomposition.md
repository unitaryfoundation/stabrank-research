---
id: S2120
aliases: [S2120]
kind: proposition
title: "Exact cell-closure decomposition of V^cell and L_{B^cell}"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S2100]
assumes: []
concludes: []
related: [S1902, S1903, S1901, S1908]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md, attacks/round36-referee/referee-N41.md]
superseded_by:
tags: [cell-closure, direct-sum-decomposition, boolean-mobius-inversion, local-rank]
statement_sha: 2d2c928bd4ca76cb
---

## Statement

Let $B = (s_1, \dots, s_M)$ be an $M$-tuple of unnormalized stabilizer pieces $s_l = \tau_l \mathbf{1}_{A_l}$ over $K = \mathbb{Q}(i)$ with $R = \mathbb{Z}[i]$. Let $\mathcal{T} = \{T \subseteq [M] : T \ne \emptyset,\ C_T \ne \emptyset\}$ be the set of non-empty realised atom cells $C_T = (\bigcap_{l \in T} A_l) \setminus (\bigcup_{m \notin T} A_m)$, and let $B^{\mathrm{cell}} = \{\tau_l \mathbf{1}_{A_S} : \emptyset \ne S \subseteq [M],\ l \in S,\ A_S = \bigcap_{m \in S} A_m \ne \emptyset\}$ be the cell closure (`S1901`), with $K$-span $V^{\mathrm{cell}}$ and $R$-span $L_{B^{\mathrm{cell}}}$. For each $T \in \mathcal{T}$, let $V(C_T) = \mathrm{span}_K \{\tau_l|_{C_T} : l \in T\}$, $\Lambda_T = \mathrm{span}_R \{\tau_l|_{C_T} : l \in T\}$, and $\rho_T = \dim_K V(C_T) \le \min(|T|, |C_T|)$. Then:

1. **(Cell-indicator refinement via Boolean Mobius inversion):** For every $T \in \mathcal{T}$ and $l \in T$, $\mathbf{1}_{C_T} = \sum_{T \subseteq S \subseteq [M]} (-1)^{|S \setminus T|} \mathbf{1}_{A_S}$, hence $\tau_l \mathbf{1}_{C_T} \in L_{B^{\mathrm{cell}}}$. Conversely, for every $\emptyset \ne S \subseteq [M]$ and $l \in S$, $\tau_l \mathbf{1}_{A_S} = \sum_{T \in \mathcal{T},\ T \supseteq S} \tau_l \mathbf{1}_{C_T}$.
2. **(Orthogonal direct-sum decomposition):** Both $V^{\mathrm{cell}}$ and $L_{B^{\mathrm{cell}}}$ split as exact direct sums over the disjoint cells $C_T$:
   $$V^{\mathrm{cell}} = \bigoplus_{T \in \mathcal{T}} \mathbf{1}_{C_T} V(C_T), \qquad L_{B^{\mathrm{cell}}} = \bigoplus_{T \in \mathcal{T}} \mathbf{1}_{C_T} \Lambda_T.$$
3. **(Exact dimension formula):** $\dim_K V^{\mathrm{cell}} = \sum_{T \in \mathcal{T}} \rho_T \le \sum_{T \in \mathcal{T}} |T| \le \mu |\mathcal{T}|$, where $\mu = \max_{x \in \mathbb{F}_2^n} |T(x)|$ is the overlap multiplicity.

## Notes

Proposition 1.1 of `attacks/round30-structure/23-cell-01-rank.md`. Refines the cell-closure dimension bound $\dim V^{\mathrm{cell}} \le M 2^{\mu - 1}$ of `S1901` to the exact sum of local cell ranks $\sum_{T \in \mathcal{T}} \rho_T$ and establishes that $V^{\mathrm{cell}}$ and $L_{B^{\mathrm{cell}}}$ decouple strictly across the partition $\{C_T\}_{T \in \mathcal{T}}$.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.1): Boolean Mobius inversion identity and direct-sum decomposition over disjoint realised cells verified. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Minor. All three clauses re-derived. Only slip: the sealed citation "(S1901)" is the tensor lemma, not the cell closure; the object is defined inline, so nothing depends on it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
