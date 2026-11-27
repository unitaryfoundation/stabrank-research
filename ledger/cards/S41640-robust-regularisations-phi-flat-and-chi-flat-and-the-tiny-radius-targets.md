---
id: S41640
aliases: [S41640]
kind: definition
title: robust regularisations phi^flat and chi~^flat (largest level that stays excluded on balls of radius 2^(-BN) around tensor powers) and the tiny-radius targets TR_phi, TR_chi
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S41561]
related: [S41575, S41583, S41565, S41568, S0040]
proofs: []
referees: []
superseded_by:
tags: [definition, asymptotic-spectrum, tensor, approximate-rank, robust-regularisation, round64]
lean:
statement_sha: 3310d20bce7383f7
---

## Statement

Throughout, $\hat\Psi=\Psi/\|\Psi\|$ for a nonzero vector $\Psi$, and tensor powers of a three-party tensor are regrouped party by party.

**Spectral side.** Let $\phi$ be a spectral point ([[S41561]]) on a party set containing $A,B,C$, with $\phi(0)=0$, and let $V=V_A\otimes V_B\otimes V_C$ be a format with its Hilbert norm. For a unit vector $\Psi\in V$, $b\ge0$ and $N\ge1$ put
$$d_N(\Psi,b)=\inf\{\|U-\Psi^{\otimes N}\|:\ U\in V^{\otimes N},\ \phi(U)\le b^N\}.$$
$\Psi$ is *exponentially robust at level $b$* if there is $B$ with $d_N(\Psi,b)>2^{-BN}$ for all $N\ge1$. For a nonzero $\Psi\in V$,
$$\phi^\flat(\Psi)=\sup\{b\ge0:\ \hat\Psi\text{ is exponentially robust at level }b\}.$$

**Stabilizer side.** For a unit vector $\Psi$ on $q$ qubits, $\rho\ge0$ and $N\ge1$ put $d^\chi_N(\Psi,\rho)=\inf\{\|U-\Psi^{\otimes N}\|:\ U\text{ on }qN\text{ qubits},\ \chi(U)\le\rho^N\}$ (with $\chi(0)=0$). For a nonzero $\Psi$,
$$\tilde\chi^\flat(\Psi)=\sup\{\rho\ge0:\ \text{there is }B\text{ with }d^\chi_N(\hat\Psi,\rho)>2^{-BN}\text{ for all }N\ge1\}.$$

**Targets.** Let $V_j$ be the format with $V_A=V_B=V_C=(\mathbb C^2)^{\otimes j}$ ($3j$ qubits).

- $\mathrm{TR}_\chi(\Psi)$, for a unit vector $\Psi$ on $q$ qubits: there are $B$ and $\rho>1$ such that for all $N\ge1$ every $U$ on $qN$ qubits with $\chi(U)<\rho^N$ has $\|U-\Psi^{\otimes N}\|>2^{-BN}$.
- $\mathrm{TR}_\phi(\Psi)$, for a unit vector $\Psi\in V_j$: there are $B$ and $b>2^j$ such that for all $N\ge1$ every $U\in V_{jN}$ with $\|U-\Psi^{\otimes N}\|\le2^{-BN}$ has $\phi(U)>b^N$.

## Description

$\phi^\flat(\Psi)$ is the largest level $b$ such that $\phi>b^N$ on a ball of radius $2^{-BN}$ around $\hat\Psi^{\otimes N}$ for some $B$; $\tilde\chi^\flat$ is the same for stabilizer rank. They were introduced in round 64 (line 12) to study the robust gap [[S41575]] at exponentially small instead of constant radius.

Basic facts (proved in the pointer). The set of robust levels is an interval starting at 0; $1\le\phi^\flat\le\phi$ and $1\le\tilde\chi^\flat\le\tilde\chi$ (regularised rank). Failure of robustness along a subsequence of $N$ at one level is failure for all large $N$ at every higher level (binomial transfer, Lemma 2.3 and Corollary 2.4), so there is no intermediate regime. $\phi^\flat=\phi$ at a tensor means that $\phi$ is *exponentially lower semicontinuous* there. Properties: [[S41643]] for $\phi^\flat$, [[S41647]] for $\tilde\chi^\flat$.

The targets in these terms. $\mathrm{TR}_\chi(\Psi)$ holds if and only if $\tilde\chi^\flat(\Psi)>1$, and $\mathrm{TR}_\chi(T)$ is the statement of the conjecture TE ([[S41583]]) with $c'=\log_2\rho$. For a spectral point with EPR values at most $2^{2/3}$, $\mathrm{TR}_\phi(\Psi)$ holds if and only if $\phi^\flat(\Psi)>2^j$, and it implies $\mathrm{TR}_\chi(\Psi)$ with the same $B$ and $\rho=b\,2^{-j}$ by the rank bound [[S41568]]. Both targets hold generically or nowhere, and either of them at one vector is equivalent to, respectively implies, TE ([[S41658]]).

$\mathrm{TR}_\phi$ is the weakening of [[S41575]] from a ball of constant radius to a ball of radius $2^{-BN}$. Whether it holds for a strict-gap point as in [[S41565]] is open; the pointer proposes it as a conjecture ($\phi^\flat(\Psi)>2^j$ for some $\Psi\in V_j$), not carded separately.

Explicit cases: gauge points, quantum functionals and support-determined functionals have $\phi^\flat=\phi$ with explicit rates ([[S41650]]); the two-party model has a sharp threshold in $B$ ([[S41648]]); near a stabilizer state the admissible pair $(B,\rho)$ of $\mathrm{TR}_\chi$ is bounded by binomial truncation ([[S41651]]).

The infimum in $d_N$ is attained (sublevel sets of a spectral point are closed, Proposition 4.1 of the pointer; the stabilizer set is a finite union of subspaces), but the definition does not need this.

## Evidence

`attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Section 1 (targets), Definitions 2.0, 2.5 and 2.9.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (round 64, wave 2, proposed id kept). The pointer writes "min"; the card writes "inf" so that the definition needs no closedness statement. The notion "sub-spectral functional" of the pointer is not included here.
