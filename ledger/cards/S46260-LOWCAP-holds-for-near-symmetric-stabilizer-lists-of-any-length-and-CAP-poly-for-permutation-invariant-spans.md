---
id: S46260
aliases: [S46260]
kind: theorem
title: LOWCAP holds for near-symmetric stabilizer lists of any length, and CAP_poly with exponent 9 holds for every permutation-invariant stabilizer span
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S44260-lowcap
uses: [S0040, S43700, S43701]
related: [S44260, S42940, S43703, S41673]
proofs: [attacks/auto-S44260-lowcap/03-agent-enumerators.md#34-symmetrization-a-proof-for-near-symmetric-lists-of-any-length]
referees: [attacks/auto-S44260-lowcap/04-referee-S46260.md]
superseded_by:
tags: [T-state, capture, approximate-rank, symmetric-subspace, lower-bound]
lean:
statement_sha: 41c91731eb4ebd08
---

## Statement

Let $F=\cos^2(\pi/8)$, $\beta=\log_2(1/F)$, $t_n=|T\rangle^{\otimes n}$, and let $E_j$ ($0\le j\le n/2$) be the subspace of total spin $n/2-j$, as in [[S43700]]. For a subspace $V$ write $\mathrm{cap}_V=\|P_Vt_n\|^2$.

1. **Near-symmetric lists.** Let $n\ge300$, $0\le J\le n/80$, $r=8J$, and let $s_1,\dots,s_d$ be stabilizer states, with $d$ arbitrary, each lying in $\bigoplus_{j\le J}E_j$. Then $V=\mathrm{span}\{s_1,\dots,s_d\}$ has
$$\mathrm{cap}_V\le9(r+1)\tbinom nrF^n.$$
In particular, if $J\le n/240$ then $\mathrm{cap}_V\le9(\frac n{30}+1)\,2^{-(\beta-H(1/30))n}$, where $H$ is the binary entropy and $\beta-H(1/30)>0.0175$.
2. **Permutation-invariant spans.** For every $n\ge1$ and every subspace $W$ that is invariant under qubit permutations and spanned by stabilizer states, with $D=\dim W$,
$$\mathrm{cap}_W\le2^{70}D^9F^n.$$

## Description

Part 1 is LOWCAP ([[S44260]]) for lists of stabilizer states of total-spin defect at most $n/240$, with no bound on the length of the list. Part 2 is CAP_poly ([[S42940]]) with $A=2^{70}$, $C=9$ on permutation-invariant spans. It extends [[S43701]] from the orbit of one state to any sum of orbits.

**Proof** (`03-agent-enumerators.md`, section 3.4).
- *Symmetrisation (Lemma 3.4).* $\mathrm{cap}_V\le\mathrm{cap}_{\Pi V}$ with $\Pi$ the symmetriser, since $\langle w|t_n\rangle=\langle\Pi w|t_n\rangle$ and $\|\Pi w\|\le\|w\|$.
- *Three Dicke families.* By [[S43700]](3), each $s_i$ is a $\sigma_i$-basis GHZ block on all but $r$ qubits. So $\Pi s_i$ lies in the span of the $\sigma_i$-basis Dicke states of weight in $[0,r]\cup[n-r,n]$, for some $\sigma_i\in\{X,Y,Z\}$.
- *Gram floor.* These at most $6(r+1)$ Dicke states are orthonormal within one basis. Across two mutually unbiased bases they overlap by at most $\binom nr2^{-n/2}$, so Gershgorin gives a Gram floor of at least $0.7$ for $n\ge300$.
- *Overlaps.* Each Dicke state has $|\langle D^\sigma_k|t_n\rangle|^2\le\binom nrF^n$.
- *Part 2.* If the largest defect $J$ in a spanning list exceeds $n/80$, then $D\ge\binom nJ/(n+1)\ge2^{0.079n}/(n+1)$ by Schur–Weyl (Lemma 3 of `attacks/auto-S42940-symmetric-capture/README.md`: $W$ contains a copy of the Specht module of shape $(n-J,J)$), and the bound is trivial. Otherwise apply part 1 with $\binom n{8J}\le\binom nJ^8\le(2D)^8$, as in [[S43701]].

**Limits.** Symmetrisation loses exactly $\binom nk$ on a single X-basis string of defect $k$ (Prop. 3.8 of the proof file). It is useless for states of defect about $0.146n$ or more, and typical stabilizer states have defect near $n/2$. General lists stay open.

## Evidence

Proof file above, by a fresh-context agent, checked line by line by agent B.

## History

- 2026-12-04 proved by agent B (claim S44260, run 88, PR 187, ids S46260-S46299).
- 2026-12-04 refereed by a fresh-context referee (`04-referee-S46260.md`): Correct. The required fixes are all wording:
  - R1: the explicit $9(r+1)$ in Theorem 3.5 and Corollary 3.6 of the proof file. Applied.
  - R2: $J$ is an integer. The defects are integers, so the Statement's real bound $J\le n/80$ may be replaced by $\lfloor J\rfloor$; the Statement is immutable and is read that way. Noted in the proof file.
  - R3: $F^{-299}=2^{68.31}$. Applied.
  - R4 (optional): the loose count in $\epsilon$. Noted.
  - R5 (optional): cite the Schur–Weyl lemma. Applied in the Description.

  Status refereed.
