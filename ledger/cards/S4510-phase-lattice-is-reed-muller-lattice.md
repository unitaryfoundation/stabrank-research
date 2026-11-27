---
id: S4510
aliases: [S4510]
kind: lemma
title: The R-span of all full-support Clifford phases is the lattice of functions with v(f_T) >= |T|
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0100]
assumes: []
concludes: []
related: [S1481, S3506, S4374]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T13.md]
superseded_by:
tags: [full-support, lattice, reed-muller, depth, flattening, round39]
lean:
statement_sha: 7ba397084fac404a
---

## Statement

Let $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$. For $f:\{0,1\}^n\to\mathbb Q(i)$ write $f=\sum_{T\subseteq[n]}f_Tx^T$ in multilinear form, and put $L_n=\{f:\ v(f_T)\ge|T|\ \text{for all }T\}$. Then $L_n$ is a ring under pointwise product, it is invariant under translations of $\mathbb F_2^n$ and under $GL_n(\mathbb F_2)$, and it equals the $R$-span of all phases $\lambda i^{x^TSx}$ with $\lambda\in\mu_4$ and $S$ an integer symmetric matrix. Consequently, if $t=\sum_jc_j\phi_j$ with $c_j\in\mathbb Q(i)$ and $D=\max(0,-\min_jv(c_j))$, then $\varpi^Dt\in L_n$.

## Description

The exact lattice in which every full-support decomposition lives, so depth is bounded below by $\min\{D:\varpi^Dt\in L_n\}$, which is $\max(0,\max_T(|T|-v(t_T)))$. This contains the full-support case of S1481 and sharpens it to an equality at lattice level. For $\delta_0$ the value is $n$.

Proof: the ring property is $|T|+|U|\ge|T\cup U|$. Generators $i^{x_k}=1+i\varpi x_k$ and $(-1)^{x_kx_l}=1-2x_kx_l$ lie in $L_n$. Conversely $\prod_{k\in T}(1-i^{x_k})$ is a unit times $\varpi^{|T|}x^T$ and is a $\mathbb Z$-combination of phases.

This is the local form of the Reed-Muller description of the Barnes-Wall lattice.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Lemma 1.1.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T13.md`): Correct. Ring, generators, the converse $\prod_{k\in T}(1-i^{x_k})=(-i\pi)^{\lvert T\rvert}x^T$, invariance and $\pi^Dt\in L_n$ all rechecked. Linear substitution needs $\phi\circ P=i^{x^TP^TSPx}$, which the shift-law proof conta
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L07-report.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
