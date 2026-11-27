---
id: S34074
aliases: [S34074]
kind: lemma
title: a two-qubit Clifford D with D - lambda 1 of rank one is lambda (1 + kappa v v^dagger) with v a stabilizer state; a rank-one combination of two Cliffords has stabilizer column and row vectors
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S34072, S33926, S33923]
proofs: [attacks/round52-first-rungs/48-referee-43.md]
referees: [attacks/round52-first-rungs/54-referee-S34072.md]
superseded_by:
tags: [structure, Clifford, exact-values]
lean:
statement_sha: e8e1e00ad3cadbba
---

## Statement

Let $D$ be a two-qubit Clifford unitary and $\lambda\in\mathbb C$ with $\mathrm{rank}(D-\lambda\mathbb 1)=1$. Then $D=\lambda(\mathbb 1+\kappa vv^\dagger)$ for a stabilizer state $v$ and a scalar $\kappa\ne0$. Consequently, if $M_1,M_2$ are two-qubit Cliffords and $aM_1+bM_2=uw^T\ne0$, then $a,b\ne0$ and $u$ and $w$ are multiples of stabilizer states.

## Description

Proof by the symplectic action. Every Pauli with $v$ as an eigenvector is fixed by conjugation with $D$. Every other Pauli $P$ is sent to $RP$ with $R$ a Pauli having $v$ as a $(-1)$-eigenvector, because the image of $DPD^\dagger-P$ lies in $\mathrm{span}(v,Pv)$ and equals $E_{-1}(R)$. So the isotropic space $S_v$ of Paulis with eigenvector $v$ is both the kernel and a superset of the image of $m_D-1$. Rank–nullity gives $\dim S_v=2$, so $v$ is a stabilizer state. The argument should extend to $n$ qubits ($n-k\le k$ still forces $k=n$), but only $n=2$ is checked here. Use: degenerate triples never satisfy NC3 (so [[S33926]] is well posed without an independence clause), and the two-term case of [[S34072]].

## Evidence

`attacks/round52-first-rungs/48-referee-43.md`, Section 1.6, Lemma A and Corollary A.

## History

- 2026-11-22 created by referee line 48 of round 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/54-referee-S34072.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
