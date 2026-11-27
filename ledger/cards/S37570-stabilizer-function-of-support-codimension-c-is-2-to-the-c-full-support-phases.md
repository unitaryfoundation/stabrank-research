---
id: S37570
aliases: [S37570]
kind: lemma
title: a stabilizer function whose support has codimension c is a combination of 2^c full-support Z4-quadratic phases; Walsh transforms of phases on flats have constant modulus on a coset of the radical's annihilator; dual radical identity
status: proved
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001, S2303, S35820]
assumes: []
concludes: []
related: [S36660, S36750, S36820, S36900, S35822, S37571]
proofs: [attacks/round56-milestone/10-referee-foundations.md, attacks/round54-second-layer/02-exact-cancellation.md]
referees: []
superseded_by:
tags: [quadratic-phases, Fourier, radical, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 23bace26836c1ca4
---

## Statement

Identify a flat with $\mathbb F_2^D$ affinely and write $\hat g(\xi)=\sum_{z\in\mathbb F_2^D}g(z)(-1)^{\xi\cdot z}$. (a) Let $P\subseteq\mathbb F_2^D$ be a flat and $\psi$ a phase function on $P$ with symmetric form $\beta$, radical $\mathrm{rad}\,\psi=\mathrm{rad}\,\beta$ and constants $\kappa_v$ as in S35820. Then there is $\xi_0\in\mathbb F_2^D$ with $|\widehat{\psi\mathbf 1_P}(\xi)|^2=2^{\dim P+\dim\mathrm{rad}\,\psi}$ for $\xi\in\xi_0+(\mathrm{rad}\,\psi)^\perp$ and $\widehat{\psi\mathbf 1_P}(\xi)=0$ otherwise; $\widehat{\psi\mathbf 1_P}$ is a stabilizer function. (b) If $h$ is a stabilizer function on $\mathbb F_2^D$ with support $U$, the phase of $\hat h$ on its support has radical of dimension exactly $D-\dim U$. (c) A stabilizer function on $\mathbb F_2^D$ whose support has codimension $c$ is a linear combination of exactly $2^c$ distinct full-support $\mathbb Z_4$-quadratic phases $i^{m\cdot z+2q(z)}$ (the class of [[S2303]](2)), each with a nonzero coefficient.

## Description

Records part (d) of the round-54 Lemma 3 (file `02-exact-cancellation.md` §1.3), which the card [[S35820]] does not contain in its Statement although S36660, S36750, S36820 and S36900 cite "S35820(c),(d)". (a) sharpens S35820(c) by the exact modulus: $|\hat g(\xi)|^2=2^{\dim P}\sum_{v\in\mathrm{rad}}\kappa_v(-1)^{\xi\cdot v}$, and $\kappa$ is a $\pm1$ character of the radical. (b) follows by applying (a) to $\hat h$ and using $\hat{\hat h}=2^Dh$; it is what the dual form of UC uses ($\delta_0$ through stabilizer functions on flats of dimension $\ge g$ becomes $\mathbf 1$ through pieces of radical $\le D-g$). (c): in affine coordinates $(u,w)$, $w\in\mathbb F_2^c$, with support $\{w=0\}$, the function is $\kappa'i^{m\cdot u+2q(u)}\mathbf 1_{w=0}$ and $\mathbf 1_{w=0}=2^{-c}\sum_b(-1)^{b\cdot w}$; affine changes of coordinates keep the class of $\mathbb Z_4$-quadratic phases up to scalars because $i^{a\oplus b}=i^ai^b(-1)^{ab}$. These phases are diagonals of products of $S,Z,CZ$, exactly those of S2303(2). Combined with S2303(2): pieces of radical $\rho$ cost $2^\rho$ phases after the Walsh transform. Remark: $\mathrm{fs}(|0^c\rangle)\le2^c$ phases also suffice, since the function is $\phi(u)\delta_0(w)$.

## Evidence

`attacks/round56-milestone/10-referee-foundations.md`, Section 1.1 (re-derivations and hand checks: $i^{y_1\oplus y_2}$, $(-1)^{y_1}$, $(-1)^{y_1y_2}$ on $\mathbb F_2^2$); `attacks/round54-second-layer/02-exact-cancellation.md`, Section 1.3, Lemma 3(c),(d).

## History

- 2026-11-23 created in round 56 by referee 10 (foundations), to give S35820(d) a card Statement; content of (c) first proved in round 54 line 02.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
