---
id: S36750
aliases: [S36750]
kind: theorem
title: UC with nu(G) = Omega(G^2 / log G) - cancelling a nonzero constant on the weight-2 part of a flat by N stabilizer pieces of invariance codimension at least G forces G <= 8 + log2 N + 12 sqrt(28 N log2(56 N))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S2303, S35820]
assumes: []
concludes: []
related: [S36660, S36475, S36473, S36661, S35822]
proofs: [attacks/round55-beyond-linear/09-referee-UC.md]
referees: [attacks/round56-milestone/10-referee-foundations.md]
superseded_by:
tags: [W-state, product, cleaning, alignment, G1, G2, uncertainty-principle, random-restriction, NORM-BASED, second-layer]
lean:
statement_sha: caf6cefe29774da3
---

## Statement

Let $\Lambda^*(N)=8+\log_2N+12\sqrt{28N\log_2(56N)}$ for $N\ge1$. Let $C\subseteq\mathbb F_2^n$ be an affine subspace of dimension $D$, $I$ a set of coordinates with $\dim\pi_I(C)\ge2$, $G\ge1$ an integer, $\lambda\in\mathbb C\setminus\{0\}$, and for $1\le j\le N$ let $g_j=\psi_j\mathbf 1_{P_j}$ with $P_j\subseteq C$ a nonempty affine subspace and $\psi_j$ a stabilizer phase function on $P_j$ such that $\dim\{v\in V_{P_j}:\psi_j(x+v)=\psi_j(x)\ \forall x\in P_j\}\le D-G$. If $\lambda+\sum_{j=1}^Nc_jg_j=0$ at every point of $C$ with at least two ones in $I$, for some $c_j\in\mathbb C$, then $G\le\Lambda^*(N)$. Consequently $N\ge c\,G^2/\log_2G$ for an absolute constant $c>0$ and all $G\ge2$.

## Description

Sharpens S36660(a) (whose bound is $\Lambda(N)=N^{1/2}2^{\Theta(\sqrt{\log N})}$) to the order $\sqrt{N\log N}$ of S2303(3). Same proof as S36660 (codimension-2 face $W$, radicals of the restricted pieces of dimension $\le\dim W-G+5$ by S35820(a),(b); uniform random subflat $X\subseteq W$ of dimension $x=G-7-\lceil\log_2N\rceil$, which misses every radical with probability $\ge\frac34$), except for one step: instead of forcing every restricted radical below $r=O(\sqrt{\log N})$, bound the total number of full-support $\mathbb Z_4$-phases $s=\sum_j2^{\rho_j}$ needed after the Walsh transform (S35820(c),(d)). The isotropic-subspace count (Lemma R1(ii) of S36660, re-derived in the proof file) gives $\Pr[\rho_j\ge q$ and the radical is missed$]\le3.47\cdot2^{-\binom q2}$, hence $\mathbb E[2^{\rho_j}]<7$ on that event, and Markov gives some $X$ with every radical missed and $s\le28N$; S2303(2) applied to $\delta_0$ on $X$ gives $x\le12\sqrt{28N\log_2(56N)}$. Dual form: $\delta_0$ on $\mathbb F_2^n$ as a combination of $N$ stabilizer functions supported on flats of dimension $\ge g$ needs $N\ge c\,g^2/\log g$, which at $g=n$ is S2303(3) in order. Downstream (S36661, the ceiling about $m\log m$) nothing changes, since the factor $3^k$ of S36473 dominates; the sharper $\Lambda^*$ is for line 11 (polynomial gap). NORM-BASED via S2303(2).

## Evidence

`attacks/round55-beyond-linear/09-referee-UC.md`, Sections 1.1-1.4 (Lemma R1 re-derived, Theorem R re-derived, strengthening in 1.4); the unchanged parts of the proof are in `attacks/round55-beyond-linear/06-referee-01.md`, Section 1.6.

## History

- 2026-11-22 created in round 55 by referee 09 (independent referee of S36660).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round56-milestone/10-referee-foundations.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
