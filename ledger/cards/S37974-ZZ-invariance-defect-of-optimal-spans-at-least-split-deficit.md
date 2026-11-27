---
id: S37974
aliases: [S37974]
kind: proposition
title: invariance defect - for every decomposition T of W_m (x) W_m (x) W_c with chi terms and every pair i,j of the third block, dim(span T + Z_iZ_j span T) - |T| is at least the split deficit chi(phi_(c-2)) + gamma(m,m) - chi(phi_c); so an optimal span is Z_iZ_j-invariant only when the split decomposition is optimal
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S4221]
assumes: []
concludes: []
related: [S37970, S37971, S37942, S37852]
proofs: [attacks/round57-layer-three/10-exchange-sharing.md]
referees: [attacks/round57-layer-three/14-referee-10.md]
superseded_by:
tags: [third-layer, W-state, exchange, projection, invariance]
lean:
statement_sha: 9c2d89e54abc737b
---

## Statement

Let $\phi_c=W_m\otimes W_m\otimes W_c$, $K_c=\chi(\phi_c)$, $\gamma=\chi(W_m\otimes W_m)$, $\{i,j\}$ two qubits of the third block, and $T$ any set of $K_c$ stabilizer states with $\phi_c\in V_T=\operatorname{span}T$. Then
$$\dim(V_T+Z_iZ_jV_T)-K_c\ \ge\ K_{c-2}+\gamma-K_c\ \ge0 .$$
In particular $V_T$ is $Z_iZ_j$-invariant only if $K_c=K_{c-2}+\gamma$ (the split decomposition is optimal).

## Description

Proof (`10-exchange-sharing.md` Section 2.1). $V'=V_T+Z_iZ_jV_T$ is invariant and spanned by stabilizer states, so $V'=\Pi_+V'\oplus\Pi_-V'$ with $\Pi_\pm=\frac12(I\pm Z_iZ_j)$, each spanned by stabilizer images. $\Pi_+\phi_c=\phi_{c-2}\otimes|00\rangle_{ij}$ and $\Pi_-\phi_c=W_m\otimes W_m\otimes|0^{c-2}\rangle\otimes(|01\rangle+|10\rangle)$ have ranks $K_{c-2}$ and $\gamma$, so $K_{c-2}+\gamma\le\dim V'$. (For $X_iX_j$ the same argument gives $\dim(V_T+X_iX_jV_T)\ge K_{c-2}+\chi(\Pi_{+X_iX_j}\phi_c)$, where $\Pi_{+X_iX_j}\phi_c$ is Clifford-equivalent to $W_m\otimes W_m\otimes(W_{c-2}\otimes|0\rangle+2|0^{c-2}\rangle\otimes|1\rangle)$ tensored with a fixed qubit, a weighted $W$; its rank is not determined here.)

Role: the projection exchange [[S4221]] (replace a $P$-invariant sub-web by eigen-pieces) can only be applied to the whole optimal span when the split is optimal; on proper sub-webs it produces a $Z_iZ_j$-antisymmetric optimal summand, i.e. an instance of [[S37971]](b). So projection exchange gives nothing beyond the symmetric-summand reformulation.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Section 2.1.

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
