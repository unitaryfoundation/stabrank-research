---
id: S3808
aliases: [S3808]
kind: theorem
title: two-atom pinning on a 3-cell via F2-residue differences
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2120, S2500]
assumes: []
concludes: []
related: [S2502, S2503, S2510, S3809]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round36-referee/referee-N29.md]
superseded_by:
tags: [three-way-cell, two-atom-pinning, phase-atom, f2-residue, round35]
lean:
statement_sha: 14ef69f961e596ef
---

## Statement

Let $t=\sum_{l=1}^Mc_ls_l\in R^{2^n}$ with depths $e_l=-v_\varpi(c_l)$, and let $T=\{i,j,k\}\in\mathcal T$ be a realised 3-cell with $e_i\ge e_j\ge e_k$ and $e_i\ge1$, so that $e_i=e_j\ge e_k+1$ by [[S2500]]. Let $\Theta_{ij}(T):=\{\tau_i(x)/\tau_j(x):x\in\Omega_T\}$ and suppose $\zeta_1\ne\zeta_2$ lie in $\Theta_{ij}(T)$. Then:

1. $e_i\le\max(e_k,0)+v_\varpi(\zeta_1-\zeta_2)\le\max(e_k,0)+2$.
2. If $e_k\ge1$, then $e_i-e_k\le v_\varpi(\zeta_1-\zeta_2)-1$; consequently $\zeta_2=-\zeta_1$, $\Theta_{ij}(T)=\{\zeta_1,-\zeta_1\}$ and $e_i=e_j=e_k+1$.
3. If $e_k\ge2$, then $\tau_k/\tau_j$ takes two values $\omega_1,\omega_2$ on $\Omega_T$ with $\omega_2=\pm i\omega_1$.

## Description

Clause 1 of the refuted [[S2502]], true as sealed; only clause 2 of the root contains a false disjunct, see [[S3809]]. This is Theorem 2.2(1) of route 11 with its proof.

Proof sketch. Dividing the cell equation at $x_r$ by $\tau_j(x_r)$ gives $A_r:=c_i\zeta_r+c_j=-c_k\omega_r+t(x_r)\tau_j(x_r)^{-1}$. For clause 1, $v_\varpi(A_r)\ge-\max(e_k,0)$ and $A_1-A_2=c_i(\zeta_1-\zeta_2)$. For clause 2, $e_k\ge1$ makes $v_\varpi(A_1)=v_\varpi(A_2)=-e_k$ exact, and $R/\varpi R=\mathbb F_2$ forces $v_\varpi(A_1-A_2)\ge-e_k+1$; since $e_i>e_k$ this excludes $\zeta_2=\pm i\zeta_1$. For clause 3, $2c_j=A_1+A_2$ has valuation $1-e_k$; if $\omega_2=\pm\omega_1$ the right side has valuation at least $\min(2-e_k,0)>1-e_k$, a contradiction when $e_k\ge2$. At $e_k=1$ that last inequality fails, which is why the root's real-phase disjunct fails there.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Section 2.1, Lemma 2.1, Theorem 2.2(1) and proof.
- `attacks/round35-repair/referee-R04.md`, S2502: clause 1 rechecked true.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2502, clause 1.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N29.md`): Correct. All three clauses re-derived from the cell equation, Lemma 2.1 and S2500. Clause 3 is existential, which is what the proof gives; "exactly two values" would fail at $e_k=2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
