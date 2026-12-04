---
id: S45980
aliases: [S45980]
kind: theorem
title: Stabilizer lists of geodesic width w (Lagrangians covered by w chains of the order "lies on a geodesic from a fixed Lagrangian") have frames of at most (k(n+1)/w)^w k (16 w^2 k^2)^(w-1) stabilizer states with Gram eigenvalues in (7/8, 9/8); stars of geodesics are covered, and lists of polylogarithmic width satisfy HF_qp^n
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S45301-geodesic-stars
uses: [S0001, S44620, S45180, S45220, S45300, S45420, S45860]
assumes: []
concludes: []
related: [S45301, S44101, S45700, S44100, S45940]
proofs: [attacks/auto-S45301-geodesic-stars/README.md#01-width]
referees: [attacks/auto-S45301-geodesic-stars/referees.md#02-referee-s45980]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry]
statement_sha: 5edb8f63ffecbb69
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its stabilizer group modulo phases ([[S44620]]), and put $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$ for Lagrangians. Fix a Lagrangian $\Lambda_0$. For Lagrangians $M,M'$ write $M\preceq M'$ if $D(\Lambda_0,M')=D(\Lambda_0,M)+D(M,M')$; a chain is a set of Lagrangians totally ordered by $\preceq$. For a list $X$ put $\mathcal L(X)=\{L_s:s\in X\}$. A frame of $X$ is a list $U$ of unit stabilizer states with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$.

1. $\preceq$ is a partial order on the Lagrangians of $\mathbb F_2^{2n}$.
2. If $X$ is a list of $k\ge1$ unit stabilizer states on $n$ qubits and $\mathcal L(X)$ is covered by $w\ge1$ chains, then $X$ has a frame $U$ with every eigenvalue of its Gram matrix in $(\frac78,\frac98)$ and $|U|\le(k(n+1)/w)^w\,k\,(16w^2k^2)^{w-1}$.
3. If instead every $s\in X$ has $D(L_s,\Lambda)\le d$ for some $\Lambda$ in a set $\mathcal M$ of Lagrangians covered by $w$ chains, then 2 holds with $k$ replaced by $k2^d$.
4. If in 2 $w\le\log_2^c(2nk)$ with $c\ge0$, then $\log_2|U|\le(8+2c)\log_2^{c+1}(2nk)$. So these lists satisfy the conclusion of [[S45700]] (HF_qp^n) with $(C,b)=(8+2c,c+1)$.

## Description

**Proof** (`attacks/auto-S45301-geodesic-stars/README.md#01-width`).
- Move $\Lambda_0$ to $\Lambda_Z=\langle Z_1,\dots,Z_n\rangle$. A chain is then, after one diagonal Clifford $\mathrm{diag}(i^{q(x)})$, a family of CSS Lagrangians $Z(W^\perp)\oplus X(W)$ with nested $W$ (Lemma 2, using the splitting lemma of [[S45220]]). So its states are $1_{c+W}(-1)^{\ell\cdot x}i^{q(x)}$ (Lemma 3).
- For each chain, the supports are cosets of one flag, a laminar family. A partition of $\mathbb F_2^n$ into at most $k_l(n+1)$ cosets refines them (Lemma 4).
- The common refinement over the $w$ chains has affine atoms, at most $(k(n+1)/w)^w$ of them. Each state is the orthogonal sum of its restrictions to atoms.
- Inside an atom, the restrictions are stabilizer states of a code ([[S45860]], Lemma 1(1)) with at most $w$ Lagrangians, one per chain. Encoding ([[S45300]], Lemma 2) and [[S45180]] frame them with window $(\frac78,\frac98)$. The atoms' codes are orthogonal, so the frames add.
- Item 3 is item 2 applied to the thickened list of [[S45420]](1).

**What it covers.** A list with $L$ distinct Lagrangians has width at most $L$, which recovers the shape of [[S45180]] up to a factor $(k(n+1)/w)^w$. A geodesic chain ([[S45220]]) has width $1$. The new case is a star of $r$ geodesics leaving one Lagrangian in unrelated directions, of width at most $r$. Its arms need not be far in the sense of [[S45300]], need not lie near few Lagrangians, and need not lie in one interval with a common adapted basis. Item 3 with $\mathcal M=\{\Lambda_Z\}$ also frames the barrier lists of [[S45940]], which lie within distance $t\le2\log_2k+1$ of $\Lambda_Z$.

**What it does not cover.** A chain has at most $n+1$ elements, so the width is at least $|\mathcal L(X)|/(n+1)$ for every $\Lambda_0$. Lists whose width is large for every $\Lambda_0$, such as long drifting chains of close Lagrangians (walks with steps of distance $1$ and length much larger than $n$). These remain the open core of [[S45301]] and [[S44101]].

## Evidence

Proof file above.

## History

- 2026-12-04 proved by agent E (claim S45301, run 77); awaiting a referee.
- 2026-12-04 refereed: fresh-context referee, verdict Correct with minor fixes (`attacks/auto-S45301-geodesic-stars/referees.md#02-referee-s45980`). The required fix was to the Description and the Remarks, not the Statement: the extra factor over S45180 is $(k(n+1)/w)^w$, not $(n+1)^w$. It is applied, along with the optional fixes: the bound is monotone in $w$, single-point atoms are handled, the encoding uses $|b\rangle$, chains have length at most $n+1$, and the S45940 radius was rechecked after the merge.
