---
id: S35820
aliases: [S35820]
kind: lemma
title: non-aligned pieces are Fourier-spread - invariances grow at most by the codimension under restriction, the radical exceeds the invariances by at most one, and the Walsh transform of a phase on a subflat lives on a coset of the radical's annihilator
status: refereed
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S34250]
assumes: []
concludes: []
related: [S34253, S35611, S35660, S35822]
proofs: [attacks/round54-second-layer/02-exact-cancellation.md]
referees: [attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md, attacks/round56-milestone/10-referee-foundations.md]
superseded_by:
tags: [quadratic-phases, Fourier, invariance, radical, alignment]
lean:
statement_sha: dfdc90caef79dda0
---

## Statement

Let $\psi$ be a phase function (a stabilizer state restricted to its support, up to a constant) on a flat $F=y_0+V\subseteq\mathbb F_2^n$, with derivatives $D_v\psi(y_0+w)=\kappa_v(-1)^{\beta(v,w)}$, $\beta$ symmetric bilinear on $V$, $\mathrm{rad}\,\psi=\mathrm{rad}\,\beta$ and $\mathrm{Inv}\,\psi=\{v\in V:\psi(y+v)=\psi(y)\ \forall y\in F\}$.
(a) For every subflat $W\subseteq F$ of codimension $c$ in $F$, $\dim\mathrm{Inv}(\psi|_W)\le\dim\mathrm{Inv}\,\psi+c$.
(b) $v\mapsto\kappa_v$ is a homomorphism $\mathrm{rad}\,\psi\to\{\pm1\}$ with kernel $\mathrm{Inv}\,\psi$, so $\dim\mathrm{rad}\,\psi\le\dim\mathrm{Inv}\,\psi+1$.
(c) If $F$ is a subflat of a flat $W'$ identified affinely with $\mathbb F_2^D$, the Walsh transform $\xi\mapsto\sum_{z\in F}\psi(z)(-1)^{\xi\cdot z}$ is a stabilizer function whose support is a coset of $(\mathrm{rad}\,\psi)^\perp$, a flat of codimension $\dim\mathrm{rad}\,\psi$ in $\mathbb F_2^D$.

## Description

(a) is the lift step in the proof of [[S34253]](b) (the polar form maps invariances of the subflat into a $c$-dimensional annihilator). (b): $D_{u+v}\psi=\kappa_u\kappa_v$ on the radical. (c): $|\hat g(\xi)|^2=2^{\dim F}\sum_{v\in\mathrm{rad}}\kappa_v(-1)^{\xi\cdot v}$, and the Hadamard transform is Clifford.

Meaning: a piece $u/t$ that shares few stabilizers with the reference term $t$ ([[S34250]](a): common $X$-parts are $\mathrm{Inv}$) has a Walsh transform of nearly full support, so after a Fourier transform it is a combination of few full-support phases (expand the codimension, as in [[S35611]]'s route file Lemma 1.1(c)). Aligned pieces (staircase steps, padding halves: $\psi$ constant, $\mathrm{rad}=V$) are exactly the concentrated ones. This is the bridge that lets [[S2303]] act on partial terms: used in [[S35822]].

## Evidence

`attacks/round54-second-layer/02-exact-cancellation.md`, Section 1.3 (Lemma 3) and Section 1.1 (Lemma 1).

## History

- 2026-11-22 created in round 54 by line 02.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/06-referee-02.md, attacks/round54-second-layer/07-referee-02b.md, attacks/round56-milestone/10-referee-foundations.md (fixes listed there).
