---
id: S34645
aliases: [S34645]
kind: question
title: DP_l - do the weight-4 Pauli projections of the tau_3 pencil, tensored with a magic qubit, keep excess at least tau_3(l-1) - (l-1); first instance chi_sub(phi tensor C[plane + point]) = 9
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33623, S34430]
related: [S34640, S34641, S34646, S34647]
proofs: []
referees: []
superseded_by:
tags: [pencil, W-state, question, subspace-rank]
lean:
statement_sha: 664359799fafba87
---

## Statement

Let $\ell\ge4$, $\phi\in\{|0\rangle+2|1\rangle,\ |0\rangle+(-1+i)|1\rangle\}$, and $Q=X^vZ^w$ a Hermitian Pauli on $\ell$ qubits with $|v|\ge4$ even. Is $\chi_{\rm sub}\big(\phi\otimes\Pi^\pm_Q\mathbb C^\ell_{(1)}\big)-\ell\ \ge\ \tau_3(\ell-1)-(\ell-1)$? The first open instance ($\ell=5$): with $\Pi_0\subset\mathbb F_2^3$ an affine plane and $p\notin\Pi_0$, is $\chi_{\rm sub}(\phi\otimes\mathbb C[\Pi_0\cup\{p\}])=9$?

## Description

At $\ell=4$ this is $\chi_{\rm sub}(\phi\otimes\mathbb C^4)\ge7$, proved in [[S34640]]; there $\Pi_Q\mathbb C^4_{(1)}$ is a whole $4$-dimensional code. For $|v|\ge4$, $\Pi_Q$ is injective on the pencil, and its image is $\mathbb C[E']$ for the image $E'$ of the weight-one strings in $\mathbb F_2^{\ell-1}/\langle v\rangle$; at $\ell=5$, $E'$ is an affine plane plus one point. Known at $\ell=5$: $8\le\chi_{\rm sub}\le9$ (restriction to $\Pi_0$ and [[S34640]]; upper bound $7+\chi(\phi)$), and $9$ as soon as some term of a minimal family has support in $\Pi_0^c$. A yes at $\ell$ means: at a $+1$ step of $\tau_3$ at $\ell$, no term has a stabilizer element whose $P$-part has $X$-weight $\ge4$ unless its $L$-part is $Z$-type, and then every term is of kind $L_{ab}$ or $H_{abc}$ ([[S34646]]). Monotonicity ([[S34430]](a)) passes the bound from $\phi$ to $W_3$, so the local ($L$-trivial) case is included.

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, 65.7 and Section 2 item 1.

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
