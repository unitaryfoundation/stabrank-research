---
id: S46620
aliases: [S46620]
kind: theorem
title: rotation-walk embedding - non-orthogonal stabilizer states at Lagrangian distance d are joined by a commuting Pauli-rotation walk of d steps, so every unit step with nonzero overlap is a rotation R_Q up to phase, and every list of k stabilizer states on m qubits is a sublist of one rotation walk of length at most 1 + (k-1)(m+1) made of at most 2k-2 commuting segments
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42226-walk-reduction
uses: [S0001, S46060, S44620, S42229]
related: [S42226, S45220, S42125, S46582]
proofs: [attacks/auto-S42226-walk-reduction/README.md#01-agent-walks]
referees: [attacks/auto-S42226-walk-reduction/referees.md#02-referee-s46620]
superseded_by:
tags: [stabilizer-renyi, rotation-walks, NORM-BASED]
lean:
statement_sha: d9643b835cb2820e
---

## Statement

For stabilizer states $\psi,\phi$ on $m$ qubits let $d(\psi,\phi)=m-\dim(L_\psi\cap L_\phi)$, with $L$ the Lagrangian ([[S42229]]). For a Hermitian signed Pauli $P$ let $R_P=(I-iP)/\sqrt2$. A rotation walk is a list with $\psi_{t+1}=R_{P_t}\psi_t$ ([[S46060]]); its length is the number of states. It is commuting if the $P_t$ pairwise commute, and a commuting segment is a run of consecutive steps whose $P_t$ pairwise commute.
1. If $\langle\psi|\phi\rangle\ne0$ and $d=d(\psi,\phi)$, there is a commuting rotation walk $\psi=\chi_0,\chi_1,\dots,\chi_d$ with $\chi_d=e^{i\theta}\phi$. Every step has distance $1$ and overlap $2^{-1/2}$. In particular, every $\phi$ with $d(\psi,\phi)=1$ and $\langle\psi|\phi\rangle\ne0$ is $e^{i\theta}R_Q\psi$ for some signed Pauli $Q$.
2. If $\langle\psi|\phi\rangle=0$, there is a signed Pauli $P$ with $\langle R_P\psi|\phi\rangle\ne0$ and $d(R_P\psi,\phi)\le\min(m,d(\psi,\phi)+1)$.
3. Every list $\phi_1,\dots,\phi_k$ of stabilizer states on $m$ qubits is, up to a phase on each state, a sublist of one rotation walk starting at $\phi_1$ (consecutive members equal up to phase may occupy the same position), made of at most $2k-2$ commuting segments, with length $L\le1+(k-1)(m+1)$. Also $L\le1+(k-1)(D+2)$, with $D$ the largest distance between consecutive members of the list.

## Description

**Relation to other cards.** Part 3 strengthens [[S46582]]: the walk is a true rotation walk without Pauli corrections, and its segments commute. The Pauli corrections of [[S46060]]'s remark are needed only for orthogonal steps, and part 2 avoids them with one extra step. Part 1 is a rotation form of the geodesic interpolation behind [[S45220]].

**Proof** (`README.md#01-agent-walks`, rotation lemma (R) and Theorem 1; NORM-BASED).
- *Lemma (R):* $R_P\psi$ for $p\notin L_\psi$ has stabilizer group $\langle T,-iPg\rangle$, with $T$ the part of $S_\psi$ commuting with $P$.
- *Part 1:* take dual bases $g_j\in S_\psi$, $g'_j\in S_\phi$ modulo the common signed subgroup, and put $Q_j=ig'_jg_j$. The $Q_j$ commute, and the rotation by $Q_j$ swaps $g_j$ for $g'_j$.
- *Part 2:* expand $\phi$ in the basis $W(x)\psi$.
- *Part 3:* concatenate parts 1 and 2.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42226, run 95, PR 196, ids S46620-S46659).
- 2026-12-07 refereed by a fresh-context referee (`02-referee-S46620.md`): Correct. The referee re-derived every step and checked small cases by hand; the bound $1+(k-1)(m+1)$ is attained at $|0\rangle\to|1\rangle$. Required fixes, all applied:
  - in the Statement: $L$ counts states, "commuting segment" is defined, and "sublist" allows coinciding positions;
  - in the proof file: a one-line proof of the sign-agreement overlap rule, which the Statement of [[S44620]] does not contain;
  - the `proofs` anchor resolves after folding.

  No existing card states this. The $d=1$ case is likely folklore (Garcia, Markov and Cross); the referee did not check that paper. Status refereed.
