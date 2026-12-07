---
id: S46541
aliases: [S46541]
kind: theorem
title: variable-radius centre frames - expanding each full-support phase in the basis of a centre class gives a phase frame with Gram eigenvalues in [1-eta,1+eta] when the Schur-Gershgorin row sums are at most eta < 1, so tau <= (1-eta)^(-1) sum_i 2^(d_i)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S4580-multiscale-frames
uses: [S44620, S44940, S45420, S45860, S4547]
related: [S4580, S46542, S44860]
proofs: [attacks/auto-S4580-multiscale-frames/README.md#01-agent-multiscale]
referees: [attacks/auto-S4580-multiscale-frames/referees.md#03-referee-s46541]
superseded_by:
tags: [conditioning, full-support, NORM-BASED]
lean:
statement_sha: 1989049ed434caea
---

## Statement

Let $y_1,\dots,y_k$ be phases on $\mathbb F_2^n$ with classes $E_{y_i}$. Let $C_1,\dots,C_q$ be distinct classes with Lagrangians $\Lambda_j=L_{C_j}$ and orthonormal phase bases $\mathcal B(\Lambda_j)$, and let $c:[k]\to[q]$. Put:
- $d_i=\mathrm{rank}(E_{y_i}+C_{c(i)})$;
- $U_j=\bigcup_{c(i)=j}\{u\in\mathcal B(\Lambda_j):\langle u,y_i\rangle\ne0\}$ and $N_j=|U_j|$;
- $D_{jj'}=\mathrm{rank}(C_j+C_{j'})$;
- $\rho_j=\sum_{j'\ne j}\sqrt{\min(N_j,2^{D_{jj'}})\min(N_{j'},2^{D_{jj'}})}\,2^{-D_{jj'}/2}$.

If $\rho_j\le\eta<1$ for every $j$, then $U=\bigcup_jU_j$ is a list of phases whose span contains every $y_i$, with Gram eigenvalues in $[1-\eta,1+\eta]$. Hence $\tau(\mathrm{span}\{y_i\})\le(1-\eta)^{-1}\sum_i2^{d_i}$, with $\tau$ as in [[S4547]].

## Description

This generalises separated-cluster frames to radii that vary from term to term, for phases. The one-radius case with $\eta=\frac12$ is the separated-clusters lemma S46501 (PR 193, not yet on `main`). The referee did not check that identification.

The barrier [[S46542]] shows that frames certified this way lose a factor $2^{\Omega(s)}$ on connected configurations.

**Proof** (`README.md#01-agent-multiscale`, Theorem A; NORM-BASED).
- Each $U_j$ is an orthonormal set of phases, and $y_i$ lies in the span of $U_{c(i)}$.
- Cross overlaps are $0$ or $2^{-D_{jj'}/2}$ ([[S44620]](1)), at most $\min(N_{j'},2^{D_{jj'}})$ per row.
- The Schur test and block Gershgorin, as in the proof of [[S45860]], finish the proof.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S4580, run 93, PR 194).
- 2026-12-07 refereed by a fresh-context referee (`03-referee-S46541.md`): Correct. The referee checked that the frame is admissible for $\tau$ ([[S4547]]). Fix applied: add [[S44940]] to `uses`. Status refereed.
