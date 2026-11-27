---
id: S1680
aliases: [S1680]
kind: lemma
title: Walsh form of lifts in V - a k-ancilla 0/1 lift whose contracted decomposition is a ray basis of V is a family of stabilizer states with slice 0 equal to the rays, and every Walsh slice is c mod 2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373, S1320, S1540]
assumes: []
concludes: []
related: [S1546, S1321, S1330, S1542, S1544, S1681, S1683]
proofs: [attacks/round30-structure/04-mixed-lifts.md]
referees: [attacks/round30-structure/19-referee-04.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [contraction, lift, slice-and-lift, 0/1-target, round30]
statement_sha: 8dd17b2646c6de87
---

## Statement

Let $(r_l)_{l\le M}$ be linearly independent stabilizer states on $n$ qubits with span $V$, $c=\sum_lx_lr_l$ integral, and $\varphi\in\mu_4^{2^k}$ a full-support stabilizer state on $k$ qubits. Put $\varphi_z(y)=\varphi(y)(-1)^{z\cdot y}$ and $(W\tilde t)(x,z)=\sum_y\varphi_z(y)\tilde t(x,y)$ for $z\in\mathbb F_2^k$. (1) There is $\tilde t\in\{0,1\}^{2^{n+k}}$ with $\tilde t=\sum_l\gamma_l\tilde s_l$, $\tilde s_l$ stabilizer states, $\Phi_\varphi\tilde s_l=\sigma_lr_l$ ($\sigma_l\ne0$) and $\Phi_\varphi\tilde t=c$, if and only if there are stabilizer states $s'_l$ on $n+k$ qubits with entries in $\{0\}\cup\mu_4$ and $s'_l(\cdot,0)=r_l$ such that $W^{-1}\big(\sum_lx_ls'_l\big)\in\{0,1\}^{2^{n+k}}$; then $\chi(\tilde t)\le M$. (2) In that case each slice $s'_l(\cdot,z)$ is $0$ or $\mu Pr_l$ ($\mu\in\mu_4$, $P$ a Pauli operator), and for every $z$ the vector $b_z=\sum_lx_ls'_l(\cdot,z)=\Phi_{\varphi_z}\tilde t$ satisfies $b_z\equiv c\pmod{2\mathbb Z[i]^{2^n}}$ and $b_z(x)\in B_z(c(x)):=\{\sum_y\varphi_z(y)\beta_y:\beta\in\{0,1\}^{2^k},\ \sum_y\varphi(y)\beta_y=c(x)\}$, the column $(b_z(x))_z$ being $W$ of a $0/1$ column.

## Description

Turns the search for mixed lifts ([[S1546]]) into a finite problem with $1+4\cdot2^n$ options per slice and per ray, independent of the lift type (graph, unit-scalar, product, cancelling fibres, $\sigma_l\ne1$). $W$ is $2^{k/2}$ times a Clifford unitary on the ancillas composed with $\mathrm{diag}\,\varphi$, so it maps stabilizer states to scalar multiples of stabilizer states; $W\tilde s_l$ has slice $0$ equal to $\Phi_\varphi\tilde s_l=\sigma_lr_l$, and constant modulus on its support with $r_l$ having $\mu_4$ entries forces $W\tilde s_l=\sigma_ls'_l$ with $s'_l$ as stated; independence of the $r_l$ gives $\gamma_l\sigma_l=x_l$. The congruence: $b_z-c=-2\sum_{z\cdot y=1}\varphi(y)\tilde t(\cdot,y)$. Slices: [[S0373]](1),(2). A non-full-support $\varphi$ reduces to this case by restricting $\tilde t$ to $\mathbb F_2^n\times\mathrm{supp}\,\varphi$ (round 29 route 50, Lemma 0.1(b)). Every lossless lift ([[S1321]]) of a $c$ whose unique rank-attaining span is $V$ is of this form by [[S1320]](3). For $\varphi=\mathbf 1$, $k=2$: $B_z(0)=B_z(4)=\{0\}$, $B_z(1)=B_z(3)=\{\pm1\}$, $B_z(2)=\{0,\pm2\}$; for $\varphi=\mathbf 1$ and any $k$, $B_z(c_0)=\{b\equiv c_0\ (2):|b|\le\min(c_0,2^k-c_0)\}$ for $z\ne0$.

## Evidence

- `attacks/round30-structure/04-mixed-lifts.md` Lemmas 0.1, 0.2.
- Implemented in `scripts/r30_04_zsearch.py`, `scripts/r30_04_mixed.py`, `scripts/r30_04_fast.py`; validation: the lift $c\otimes\delta_0$ of $0/1$ chain vectors is found.

## History

- 2026-10-10 created in round 30 by route 04.
- 2026-10-10 refereed Correct by round 30 route 19 (`attacks/round30-structure/19-referee-04.md` Section 2: (1), (2), the congruence, the $B_z$ sets and the $\varphi=\mathbf 1$ formula re-derived; $129$ options per slice and the stabilizer counts checked by independent code `scripts/r30_19_lib.py`, `scripts/r30_19_test.py`). Statement unchanged. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Correct. Both directions of (1), the $\mu_4$ scalar argument, iterated slice claim, congruence and $B_z$ all check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
