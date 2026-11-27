---
id: S35000
aliases: [S35000]
kind: computation
title: exact computer verification of the explicit constructions of round 52 (hexad tile, W gadget family, h_2(6) hulls, robust W families, W_4 x W_b products, pure psi_(3,3), cleaning families, seven-family, six-Clifford relation, star)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34761, S34760, S33001, S33000, S34340, S34463, S34161, S34280, S33252, S34583, S34640, S34610, S34734]
assumes: []
concludes: []
related: [S33866, S34343, S34582, S34554, S35001, S35002]
proofs: [attacks/round52-first-rungs/numerics/NV-verification.md]
referees: [attacks/round52-first-rungs/numerics/NV-referee.md]
superseded_by:
tags: [computation, verification, exact, construction, upper-bound]
lean:
statement_sha: f0d1e2d45bff5cec
---

## Statement

Each of the following identities holds exactly (entrywise at every point of $\mathbb F_2^n$, over $\mathbb Q(i)$), and every vector on its right-hand side is a stabilizer state:
- (S34761) $\mathbf 1_{H_6}=\sum_{a=1}^6\big(\tfrac12\mathbf 1_{O_{B_a}}+\tfrac i2S^{\otimes21}\mathbf 1_{O_{B_a}}\big)-\mathbf 1_{\{j_1,j_2,j_3,\ell\}}-|j_4\rangle-|j_5\rangle-|j_6\rangle+|\ell\rangle$ on $21$ qubits, $14$ terms, $|H_6|=210$.
- (S34760) the two-cleaner identity for every zero-sum hexad of distinct points of $\mathbb F_2^4$, every sign vector and both signs at the link.
- (S33000) the decompositions of $W_m$, $m\in\{5^H,5^H+1\}$, $1\le H\le4$, given by Theorem B of [[S33001]] with the $(5,1,4)$-gadget: $\lceil m/2\rceil$ terms, $\frac{5^H-1}2$ of support dimension $4$, the last of dimension $0$ (resp. $1$).
- (S34340) $\delta_{6,2}=\sum_{j=1}^5t_j-5|1^6\rangle$ for each of the $6$ one-factorisations of $K_6$, hull directions all of weight $4$.
- (S34463) $\mathbf 1_{E_6}$, $\mathbf 1_{E_7}$ lie in the span of the stated $5$- and $6$-member families after deleting any one member.
- (S34161, S34280) $W_4\otimes W_b$ is a sum of $6,6,8,8$ products of stabilizer states for $b=5,6,7,8$.
- (S33252) $W_3\otimes W_3=-\frac12t_{\varpi_{\rm id}}+t_{\varpi_\sigma}+t_{\varpi_{\sigma^2}}+\frac32t^-$, four Schmidt-rank-$4$ terms of $\mathcal D(3,3)$; $\psi_{3,6}$, $\psi_{3,9}$ by $8$, $12$ such terms.
- (S34583) partitions of $J_\mu$ into $1,2,4,6,8,10,13$ unit-avoiding flats of $O_\mu$ for $\mu=3,\dots,9$.
- (S34640) seven stabilizer states spanning the hyperplane $\{S:(2,-1)Sh=0\}\supseteq(|0\rangle+2|1\rangle)\otimes\mathbb C^4$.
- (S34610) the six-Clifford identity for $h\delta_y^T$ for all four $y$, with $X_2\otimes X_2$ fixing the states of $X^y$ and $\mathrm{CNOT}_{1\to2}X^y$.
- (S34734) for $7\le n\le14$: the $C_P\cap M_n$ partition $E_n$, $\mathbf 1_{\rm Odd}-\sum_P\mathbf 1_{C_P}=\delta_{n,3}$ on $M_n$, and the sieved form is a decomposition of $D^n_3$ into $2\binom{n-3}4+2$ stabilizer states.

## Description

Task NV of round 52. Exact arithmetic only (Gaussian rationals as Python fractions, Gaussian integers for large ranks); the stabilizer test checks the Dehaene-De Moor form on the whole support and reproduces the counts $6,60,1080$ on $1,2,3$ qubits. All runs on the laptop, each under $40$ s. It confirms the constructions of the listed cards; it does not touch their lower-bound halves except where separate cards say so ([[S35001]], [[S35002]]). One Description imprecision found: in [[S34734]] the count "$\binom{n-1-D_1}4$ terms of dimension $\ge D_1$" counts the cells only and holds for $D_1\ge2$; with $\mathbf 1_{\rm Odd}$ the component has one more.

## Evidence

`attacks/round52-first-rungs/numerics/NV-verification.md` (Sections 1.1-1.10); scripts `numerics/nv_lib.py`, `nv_selftest.py`, `nv_hexad.py`, `nv_wgadget.py`, `nv_small.py`, `nv_rho.py`, `nv_clifford.py`, `nv_star.py`; logs in `numerics/logs/`.

## History

- 2026-11-22 created in round 52 by numerics task NV.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NV-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
