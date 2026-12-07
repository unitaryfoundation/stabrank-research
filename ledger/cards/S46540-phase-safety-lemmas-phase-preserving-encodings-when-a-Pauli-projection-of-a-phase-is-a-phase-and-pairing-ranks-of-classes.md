---
id: S46540
aliases: [S46540]
kind: lemma
title: phase safety - encodings along isotropic K with K cap Z = 0 preserve phases; a Pauli projection of a phase of class E by p = (a,b) is a phase iff a.(Ea+b) = 1; pairing ranks of common intersections of phase Lagrangians are ranks of E_q + E_q' on Y_Q x Y_Q'
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S4580-multiscale-frames
uses: [S4490, S44620, S44940, S45300, S45860, S3505]
related: [S4580, S41161, S46543]
proofs: [attacks/auto-S4580-multiscale-frames/README.md#01-agent-multiscale]
referees: [attacks/auto-S4580-multiscale-frames/referees.md#02-referee-s46540]
superseded_by:
tags: [conditioning, full-support, NORM-BASED]
lean:
statement_sha: f85873e4dbb21cb3
---

## Statement

Phases on $\mathbb F_2^n$ are the full-support stabilizer states ([[S4490]]). A phase of class $B$ ($B$ symmetric over $\mathbb F_2$) has Lagrangian $L_B=\{(y,By)\}$. Write $Z=\{(0,z)\}\subset\mathbb F_2^{2n}$.
1. Let $K$ be isotropic of dimension $d$ with $K\cap Z=0$, and let $\mathcal C$ be a $K$-sector. There is a Clifford encoding $J$ of $(\mathbb C^2)^{\otimes(n-d)}$ onto $\mathcal C$, of the kind (E) of [[S45300]], such that $g$ is a phase if and only if $Jg$ is a phase.
2. Let $p=(a,b)$ with $a\ne0$, and let $y$ be a phase of class $E$ with $Ea\ne b$. Then the projections $\frac{I\pm P}2y$ of $y$ by the Hermitian Pauli $P$ of $p$ are, up to normalisation, phases if and only if $a\cdot(Ea+b)=1$. For $p=(a,E_ha)$ the condition is $\mathrm{diag}(E+E_h)\cdot a=1$.
3. For sets $Q,Q'$ of classes, let $Y_Q=\bigcap_{E\in Q}\ker(E+E_q)$ and $K_Q=\bigcap_{E\in Q}L_E$. The rank of the symplectic pairing $K_Q\times K_{Q'}\to\mathbb F_2$ equals the rank of $(y,y')\mapsto y^T(E_q+E_{q'})y'$ on $Y_Q\times Y_{Q'}$, for any $q\in Q$, $q'\in Q'$.

## Description

**What it shows.** In the recursion of [[S45860]] run on a list of phases, every step except the heavy split (S) stays inside phases.
- By part 2, the heavy split sends a state it does not fix to a non-phase exactly when $\mathrm{diag}(E_y+E_h)\cdot a=0$.
- For real phases $(-1)^{q(x)}$ every class has zero diagonal, so every state the split does not fix leaves the phases.
- This is the precise form of the support-codimension obstruction noted on [[S4580]] (S41161).

**Relation to other cards.**
- Part 2 is the $|J|=1$ case of [[S3505]], moved over by a phase-preserving map.
- Part 3 extends $D=\mathrm{rank}(B+B')$ of [[S44940]] to common intersections.

**Proof** (`README.md#01-agent-multiscale`, Lemmas 1-3; NORM-BASED).
- Part 1: multiply by a phase of a suitable class and change variables linearly. This sends $K$ to $\{(y,0):y\in Y_0\}$; then tensor with a character.
- Part 2: compute $(L_y\cap p^\perp+\langle p\rangle)\cap Z$, using [[S45860]], Lemma 1(1).
- Part 3: evaluate the symplectic form on the two parametrisations.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S4580, run 93, PR 194, ids S46540-S46579).
- 2026-12-07 refereed by a fresh-context referee (`02-referee-S46540.md`): Correct. The referee checked part 2 against [[S3505]]. Fixes applied:
  - $J$ is "a Clifford encoding of the kind (E)";
  - cite [[S3505]].

  None of the parts is already a card. Status refereed.
