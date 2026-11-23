---
id: S33622
aliases: [S33622]
kind: proposition
title: a decomposition of W_a (x) W_{m l} by Sym(m)^l-invariant stabilizer states (m odd) has sigma-parts spanning W_a (x) span{e_1..e_l}, so it has at least tau_a(l) terms; for m = 3 the class rank is an exact product-dictionary rank
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33621]
related: [S33620, S33623, S33625, S0318, S0319, S33342]
proofs: [attacks/round52-first-rungs/33-span-symmetrisation.md]
referees: [attacks/round52-first-rungs/38-referee-33.md]
superseded_by:
tags: [W-state, symmetry, structure, lower-bound]
lean:
statement_sha: 57da3358718860b4
---

## Statement

Let $m\ge3$ be odd, $a\ge1$, and let $T$ be a decomposition of $W_a\otimes W_{m\ell}$ whose terms are invariant under $\prod_{i\le\ell}\mathrm{Sym}(B_i)$ for a partition of the last $m\ell$ qubits into $m$-sets. Write each term as $\sigma_s\otimes\prod_i\eta_{s,i}$ as in [[S33621]], with $\sigma_s$ on the $a+\ell$ qubits $(x_L,\pi)$. Then for every $i$, $W_a\otimes|e_i\rangle_\pi$ lies in the span of $\{\sigma_s:\eta_{s,i}\ne\delta_0\}$. Hence $|T|\ge\tau_a(\ell)$, where $\tau_a(\ell)$ is the least number of stabilizer states on $a+\ell$ qubits whose span contains $W_a\otimes|e_i\rangle$ for every $i\le\ell$.

## Description

Proof: a weight-one string inside block $B_i$ has $\pi_i=1$ and $|e_i|=m-1$. Apply the product of the functionals $h\mapsto h(0)+t_ih(e^\star)$ ($|e^\star|=m-1$) on the blocks. The target becomes $W_a\otimes\sum_it_i|e_i\rangle_\pi$ and each term becomes $\prod_k(1+\epsilon_{s,k}t_k)\sigma_s$ with $\epsilon=0$ on local blocks; compare the coefficients of $t_i$. With free coordinates $F$ outside the blocks, also $W_a\otimes|0\rangle_\pi W_F$ lies in the span of the $\sigma_s$.

For $m=3$ the reduction is exact. The invariant functions of a block form a qubit $\kappa$ ($\delta_0=|0\rangle$, $\mathbf 1_{E\setminus0}=|1\rangle$, $\chi^\pm=|0\rangle\pm|1\rangle$). So the least size of a decomposition by $\mathrm{Sym}(3)^\ell$-invariant terms is the rank of $W_a\otimes\sum_i|e_i\rangle_\pi|e_i\rangle_\kappa$ over states $\sigma\otimes\bigotimes_i\eta_i$ with $\eta_i\in\{|0\rangle,|0\rangle\pm|1\rangle\}$.

Calibration. The class contains the block construction of [[S0319]] (slope $\frac56$; its $\sigma$-parts are $u\otimes e_j$, $v\otimes e_j$ and the $\lceil\ell/2\rceil$ pair terms $|111\rangle\otimes(e_j+e_{j'})$) and the optimal decompositions of $\psi_{3,3}$ ([[S0318]]) and $\psi_{3,6}$. For $W_{3\ell}$ alone the class costs nothing ($\ell+\lceil\ell/2\rceil$ terms). The bound feeds the reduction S33625. For $m=5$ it gives at most $\frac25b$, so blocks of size $5$ need the remaining identities.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Corollary 33.3 and the calibration paragraph.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/38-referee-33.md (fixes listed there).
