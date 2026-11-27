---
id: S41561
aliases: [S41561]
kind: definition
title: spectral points on a party set, spectral distance d_phi, the tensors E_ab and G, the spaces V_j, asymptotic rank
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: []
related: [S0001]
proofs: []
referees: []
superseded_by:
tags: [definition, asymptotic-spectrum, tensor, round64]
lean:
statement_sha: 0ef6c3c5fca997cb
---

## Statement

Let $S$ be a finite set of parties, $|S|\ge2$. A tensor on $S$ is a vector in $\bigotimes_{a\in S}V_a$ with finite-dimensional complex spaces $V_a$. The direct sum $U\oplus V\in\bigotimes_a(V_a\oplus W_a)$ and the tensor product $U\otimes V\in\bigotimes_a(V_a\otimes W_a)$ are taken party by party, and $U$ is a restriction of $V$ if $U=(\bigotimes_aL_a)V$ for linear maps $L_a$. A spectral point on $S$ is a function $\phi$ from tensors on $S$ to $\mathbb R_{\ge0}$ that is monotone under restriction and satisfies $\phi(0)=0$, $\phi(1)=1$ for the scalar tensor $1$ (all $V_a=\mathbb C$), $\phi(U\oplus V)=\phi(U)+\phi(V)$ and $\phi(U\otimes V)=\phi(U)\phi(V)$. For distinct $a,b\in S$, $E_{ab}=|00\rangle+|11\rangle$ on the parties $a,b$ with one-dimensional factors at the other parties, and the spectral distance is $d_\phi(a,b)=\log_2\phi(E_{ab})$, with $d_\phi(a,a)=0$. For parties $A,B,C\in S$, $G=|000\rangle+|111\rangle$ on $A,B,C$ with one-dimensional factors elsewhere. An $n$-qubit vector whose qubits are split into registers of $n_A,n_B,n_C$ qubits is read as the tensor on $S$ with $V_A=(\mathbb C^2)^{\otimes n_A}$, $V_B=(\mathbb C^2)^{\otimes n_B}$, $V_C=(\mathbb C^2)^{\otimes n_C}$ and one-dimensional factors at the other parties; $V_j$ is the space of such tensors with $n_A=n_B=n_C=j$. The rank $R(U)$ of a tensor is the least number of product vectors summing to $U$, and its asymptotic rank is $\tilde R(U)=\lim_NR(U^{\otimes N})^{1/N}$.

## Description

Strassen's asymptotic spectrum of tensors, in the normalisation of Liu and Zhou (`hexagon:2611.01073v1`): $\phi$ is $1$ on the scalar tensor, hence $r$ on the unit tensor of level $r$ over all of $S$. Facts used by the cards that cite this one, proved in `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 1: $\phi$ is invariant under nonzero scalars and invertible local maps and equals $1$ on nonzero product vectors; $\phi(U+V)\le\phi(U)+\phi(V)$; $d_\phi$ is a pseudometric.

A point on a set $S$ with more than three parties, restricted to tensors that are one-dimensional outside $A,B,C$, is only subadditive under the three-party direct sum. It need not be a three-party spectral point; this is what [[S41565]] exploits.

This is the asymptotic spectrum of *tensors*. The asymptotic spectrum of the stabilizer preorder itself (round 48, `attacks/round48-ideas/07-asymptotic-spectrum.md`, not carded) is a different object.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 1. Literature: Strassen, J. reine angew. Math. 384 (1988); Liu and Zhou, Section 2.

## History

- 2026-11-26 created while carding Liu–Zhou `hexagon:2611.01073v1`; id taken as the next free above S41560 (no brief).
