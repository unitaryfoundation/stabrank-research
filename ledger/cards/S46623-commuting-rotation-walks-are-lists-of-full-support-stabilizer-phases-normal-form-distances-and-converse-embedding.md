---
id: S46623
aliases: [S46623]
kind: theorem
title: commuting rotation walks are lists of full-support phases - up to a Clifford and a stabilizer ancilla, the states of a commuting Pauli-rotation walk are i^(sum_{u<t} eps_u [a_u.y]) on r qubits, at distance rank of sum a_u a_u^T; conversely k full-support stabilizer states on r qubits lie on a commuting walk of length at most 1+(k-1)(2r+2); general lists are not of this kind
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42226-walk-reduction
uses: [S0001, S46060, S41400, S46620]
related: [S4580, S40641, S42820, S42226, S44940]
proofs: [attacks/auto-S42226-walk-reduction/README.md#01-agent-walks]
referees: [attacks/auto-S42226-walk-reduction/referees.md#04-referee-s46623]
superseded_by:
tags: [stabilizer-renyi, rotation-walks, full-support, NORM-BASED]
lean:
statement_sha: afbb576725a11d10
---

## Statement

Use the rotation walks of [[S46620]]. A stabilizer state is full-support if all its computational-basis amplitudes are nonzero; for $y\in\mathbb F_2^r$ and $a\in\mathbb F_2^r$, $[a\cdot y]\in\{0,1\}$ is read as an integer.
1. **Normal form.** Let $\psi_0,\dots,\psi_{L-1}$ be a commuting rotation walk on $m$ qubits with no lazy steps (no $P_t$ fixing $\psi_t$ up to sign). There are:
   - an integer $r\le L-1$, a Clifford $U$, and a stabilizer state $\eta$ on $m-r$ qubits;
   - unit scalars $\omega_t$, signs $\epsilon_u\in\{\pm1\}$, and nonzero $a_0,\dots,a_{L-2}\in\mathbb F_2^r$ spanning $\mathbb F_2^r$;

   such that
   $$U\psi_t=\omega_t\,g_t\otimes\eta,\qquad g_t(y)=2^{-r/2}\,i^{\sum_{u<t}\epsilon_u[a_u\cdot y]}.$$
   In particular every $g_t$ is full-support, and $\Psi_2(\sum_tc_t\psi_t)=\Psi_2(\sum_tc_t\omega_tg_t)$ for all coefficients $c_t$.
2. **Distances.** $L_{g_t}=\{(M_tx,x)\}$ with $M_t=\sum_{u<t}a_ua_u^T$ over $\mathbb F_2$. So $d(\psi_s,\psi_t)=\mathrm{rank}\sum_{s\le u<t}a_ua_u^T$. The segment from $s$ to $t$ is geodesic, meaning $d(\psi_i,\psi_j)=|i-j|$ for $s\le i,j\le t$ as in [[S46060]](1), iff $a_s,\dots,a_{t-1}$ are linearly independent.
3. **Converse.** Every symmetric $M$ over $\mathbb F_2$ of rank $\rho$ is a sum of at most $2\rho$ matrices $aa^T$. Every list of $k$ full-support stabilizer states on $r$ qubits is, up to phases, a sublist of a commuting walk with $Z$-type steps of length at most $1+(k-1)(2r+2)$.
4. **Strictness.** For every $a\ge0$ and every Clifford $U$ on $1+a$ qubits, the states $U(|0\rangle|0^a\rangle)$, $U(|+\rangle|0^a\rangle)$ and $U(|{+i}\rangle|0^a\rangle)$ are not all full-support.

## Description

**What it shows.** The commuting case of WALK_qp (S46621) is the same as SRE on spans of lists of full-support phases, measured in $k$ and $r$: the setting of [[S4580]]. By part 4, this is a strict subclass of all stabilizer lists. The chain $\prod_{j\le k}i^{\ell_j}$ of [[S40641]] and [[S42820]] is a commuting walk in this normal form.

**Proof** (`README.md#01-agent-walks`, Theorem B, Lemma S and Remark B4; NORM-BASED).
- *Part 1:* the subgroup of $S_{\psi_0}$ commuting with all steps fixes every $\psi_t$; split it off as $\eta$. On the rest, the steps span a Lagrangian transversal to $L_{\psi_0}$, which a Clifford maps to the $Z$ and $X$ Lagrangians.
- *Part 2:* a step $Z^a$ sends $(Mx,x)$ to $((M+aa^T)x,x)$.
- *Part 3:* peel off one rank at a time, at most two terms per unit of rank; finish with $R_{Z^c}^2=-iZ^c$.
- *Part 4:* the three Lagrangians together span a subspace of dimension $a+2$. A Lagrangian on $a+1$ qubits, of dimension $a+1$ in a space of dimension $2a+2$, must meet that subspace in a nonzero vector. That vector lies in one of the three, because their union is all of the subspace.

[[S44940]] already has the dictionary between full-support phases and Lagrangians, and the distance $\mathrm{rank}(B+B')$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42226, run 95, PR 196).
- 2026-12-07 refereed by a fresh-context referee (`04-referee-S46623.md`): Correct, no required fixes. The referee re-derived every step, including dependent and repeated step vectors ($r=\dim\bar A\le L-1$), Lemma S in the alternating case, and part 4.
  - Optional fixes applied: "geodesic" defined, [[S44940]] added to `related`, and the wording of part 4 in the Description.
  - Part 4 covers full support on all qubits; the referee's report writes out the one extra line for the form with an ancilla.

  Status refereed.
