---
id: S46140
aliases: [S46140]
kind: theorem
title: Geodesic rotation trees of stabilizer states (psi_v = (I - i P_v) psi_parent / sqrt 2, all tree paths geodesic) have Gram matrix exactly 2^(-d_T(u,v)/2), the covariance of a tree-indexed Markov chain, so they are their own frames with smallest Gram eigenvalue at least 1/(2 Delta + 4), Delta the largest number of children - HF with C = 1 for such lists, and random rotation trees of diameter at most n - 2 log2 k - 4 qualify
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S43742-rotation-trees
uses: [S0001, S44620]
assumes: []
concludes: []
related: [S43742, S44101, S45301, S45300, S45220, S45180]
proofs: [attacks/auto-S43742-rotation-trees/README.md#01-trees]
referees: [attacks/auto-S43742-rotation-trees/referees.md#02-referee-s46140]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry]
statement_sha: 765de30ed93a2f89
---

## Statement

Notation:
- For $a,b\in\mathbb F_2^n$ let $W(a,b)=i^{a\cdot b}Z(a)X(b)$, with $a\cdot b\in\mathbb Z$ the number of common ones. A signed Pauli is $P=\pm W(p)$, with vector $p$; put $R_P=(I-iP)/\sqrt2$.
- For a unit stabilizer state $\psi$, $L_\psi$ is its stabilizer group modulo phases ([[S44620]]), and $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$.
- A rotation tree is a finite rooted tree $T$ on $k$ vertices, with root $r$ and parent map $p$, a unit stabilizer state $\psi_r$, and signed Paulis $P_v$ ($v\ne r$) with $\psi_v=R_{P_v}\psi_{p(v)}$. Write $L_v=L_{\psi_v}$, $p_e$ for the vector of $P_x$ on the edge $e=\{x,p(x)\}$, $d_T$ for the tree distance, $\Delta$ for the largest number of children, and $G_{uv}=\langle\psi_u,\psi_v\rangle$.

1. For all $u,v$, $D(L_u,L_v)\le d_T(u,v)$, and if equality holds, $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$. Let $w$ be the lowest common ancestor of $u$ and $v$. If no nonempty set $S$ of edges on the tree path from $u$ to $v$ has $\sum_{e\in S}p_e\in L_w$, then also $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$.
2. Suppose $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$ for all $u,v$, for instance if $D(L_u,L_v)=d_T(u,v)$ for all $u,v$. Then $\lambda_{\min}(G)\ge\frac1{2(1+\sqrt{\Delta/2})^2}\ge\frac1{2\Delta+4}$ and $\lambda_{\max}(G)\le\max_u\sum_v2^{-d_T(u,v)/2}$, and the same lower bound holds for every sublist.
3. Let unit stabilizer states $\phi_v$, indexed by the vertices of a rooted tree, satisfy:
   - $D(L_{\phi_v},L_{\phi_{p(v)}})=1$ and $\langle\phi_{p(v)},\phi_v\rangle\ne0$ for every $v\ne r$;
   - $D(L_{\phi_u},L_{\phi_v})=d_T(u,v)$ for all $u,v$.

   Then the Gram matrix of $(\phi_v)$ obeys the bounds of item 2. In particular $(\phi_v)$ is its own frame, of $k$ states with smallest Gram eigenvalue at least $1/(2k+2)$: the conclusion of HF ([[S43742]]) with $A=4$, $C=1$.
4. Let $T$ have diameter $h$, let $\psi_r$ be fixed, and let the $P_v$ be independent and uniform over the $2\cdot4^n$ signed Paulis. If $n\ge h+2\log_2k+4$, then with probability at least $\frac{31}{32}$ the hypothesis of item 2 holds.

## Description

**Proof** (`attacks/auto-S43742-rotation-trees/README.md#01-trees`).
- *Paths.* The tree path from $u$ to $v$ is a rotation walk: going up uses $R_P^\dagger=R_{-P}$. Expanding the product of rotations in the eigenbasis of the first state gives the path lemma. This is item 1 of the pending S46060 (pull request 182), reproved there.
- *Lowest common ancestor.* The criterion relative to $L_w$ comes from expanding $\langle\psi_w,R_\alpha^\dagger R_\beta\psi_w\rangle$ and killing every nonempty term by an anticommuting stabilizer.
- *Gram floor.* For $M_{uv}=\rho^{d_T(u,v)}$ and $N=I-\rho\,\Pi$, with $\Pi$ the parent matrix, $NMN^{\mathsf T}=\mathrm{diag}(1,1-\rho^2,\dots)$. This is the Markov property along tree paths. Since $\|\Pi\|^2$ is the largest number of children, $\lambda_{\min}(M)\ge(1-\rho^2)/(1+\rho\sqrt\Delta)^2$.
- *Item 3.* A step with Lagrangian distance $1$ and nonzero overlap is $e^{i\alpha}R_P$ for a signed Pauli $P$. Of the $2$ states with that Lagrangian that overlap $\psi$, $R_{\pm P}\psi$ are both. So such trees are rotation trees up to phases.
- *Item 4.* Union bound over pairs and edge sets, using independence from $L_w$.

**What it covers.** The list is its own frame, independent of $n$, for every branching pattern. The floor for a path is $3-2\sqrt2$, the Kac–Murdock–Szegő value. A star of $r$ geodesic arms in independent directions has floor at least $1/(2r+4)$. The pending S45980 (pull request 180) frames stars by atoms, at size $(kn)^{O(r)}$. The lists also appear to be $\tau$-cohesive ([[S45300]]) for every $\tau>1$; the referee did not check this remark, so do not cite it. By [[S44620]], an overlap of $2^{-d/2}$ forces $D=d_T$, so for rotation trees the hypothesis of item 2 is equivalent to every tree path being geodesic.

**What it does not cover.**
- Adjacent states with zero overlap, that is Pauli corrections.
- Families whose Lagrangian distances do not form a tree metric.
- General lists.

## Evidence

Proof file above.

## History

- 2026-12-04 proved by agent E (claim S43742, run 79); awaiting a referee.
- 2026-12-04 refereed Correct by a fresh-context referee (`attacks/auto-S43742-rotation-trees/referees.md#02-referee-s46140`); its optional clarifications were added to the proof file. The τ-cohesion remark was not checked.
