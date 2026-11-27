---
id: S3979
aliases: [S3979]
kind: lemma
title: Two-circle classification of three-term phantom relations on an affine flat with corrected coefficient lock
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620]
assumes: []
concludes: []
related: [S3162, S3522, S2342]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#lem-31]
referees: [attacks/round36-referee/referee-N95.md]
superseded_by:
tags: [round35, Dicke, phantom-cluster, two-circle-geometry, 3-cells]
lean:
statement_sha: 0a3d3f752a9cb722
---

## Statement

Let $A\subseteq\mathbb F_2^n$ be a non-empty affine flat, $\tau_1,\tau_2,\tau_3:A\to\mu_4$ Clifford phases and $c_1,c_2,c_3\in\mathbb C\setminus\{0\}$ with $c_1\tau_1+c_2\tau_2+c_3\tau_3\equiv0$ on $A$. Put $\psi_1:=\overline{\tau_3}\tau_1$, $\psi_2:=\overline{\tau_3}\tau_2$, $\rho:=\dim_{\mathbb C}\mathrm{span}\{\tau_1,\tau_2,\tau_3\}$, $\varpi=1+i$. Then $|\mathrm{im}\,\psi_1|=|\mathrm{im}\,\psi_2|\le2$, $\rho\in\{1,2\}$, and exactly one of the following holds.

- Regime I: $\rho=1$, and $\psi_1\equiv\zeta_1$, $\psi_2\equiv\zeta_2$ are constants in $\mu_4$ with $c_1\zeta_1+c_2\zeta_2+c_3=0$.
- Regime II: $\rho=2$, and after a permutation of $(1,2,3)$ there are $\eta_1,\eta_2\in\mu_4$ and a non-constant affine form $\ell:A\to\mathbb F_2$ with $\psi_1=\eta_1(-1)^\ell$, $\psi_2=\eta_2i^\ell$ on $A$, and
$$c_1=\varpi^{-1}\big(-\bar\eta_1\eta_2\big)c_2,\qquad c_3=\varpi^{-1}\big(-i\eta_2\big)c_2,\qquad\frac{c_1}{c_3}=-i\bar\eta_1.$$
Hence $|c_1|=|c_3|=|c_2|/\sqrt2$, and if $c_j\in\mathbb Q(i)^\times$ with $e_j=-v_\varpi(c_j)$, then $e_1=e_3=e_2+1$.

## Description

[[S3162]] with the Regime II display repaired. The sealed card reads $c_1=-\frac{1-i}2\bar\eta_1\eta_2c_2=\varpi^{-1}(-i\bar\eta_1\eta_2)c_2$ and $c_3=-\frac{1+i}2\eta_2c_2=\varpi^{-1}(\eta_2)c_2$. The first equalities are right, the second are false for $\varpi=1+i$, off by the unit $-i$; referee R18 gives the example $A=\mathbb F_2$, $\tau_3=1$, $\tau_1=(-1)^x$, $\tau_2=i^x$, $c_2=1$. Since $\varpi^{-1}=\frac{1-i}2$, the correct $\varpi^{-1}$ forms are as above. Everything else in S3162 is proved by the route.

Each relative phase of the three is a function of $\ell$ in Regime II and constant in Regime I. This is what S3162 calls $r_{ij}(A)=0$; that symbol is defined in no card used by S3162, so the concrete form is stated here.

The depth pattern gives $\delta=1$ for every non-colinear triple in $\mathbb Q(i)$, so S3522's "$\delta\in\{1,2\}$" is never attained at $2$.

## Evidence

Route 44 Lemma 3.1 and proof, which derives $2c_1\eta_1=-(1-i)c_2\eta_2$ and $-2c_3=(1+i)c_2\eta_2$. All steps checked by referee R18.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of S3162.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N95.md`): Minor. Route's two linear equations give the sealed lock, re-derived and tested on an example; base point $x_0$ of $\ell$ must satisfy $\psi_2(x_0)=\eta_2$, and the route's own $\varpi^{-1}$ forms are false, as the card says. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
