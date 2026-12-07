---
id: S47022
aliases: [S47022]
kind: theorem
title: Commuting corrections are free - Pauli-corrected rotation walks whose corrections lie in an isotropic H commuting with every rotation axis are convex mixes of rotation walks with the reduced Lagrangians (L cap H-perp) + H, so they keep the Kac-Murdock-Szego window of S46060 computed from the reduced Lagrangians; reduction by H is 1-Lipschitz
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S45301-drifting-chains
uses: [S0001, S44620, S46060]
assumes: []
concludes: []
related: [S45301, S44101, S47024, S47021, S47023, S45860, S46620]
proofs: [attacks/auto-S45301-drifting-chains/README.md#01-agent-walks]
referees: [attacks/auto-S45301-drifting-chains/referees.md#03-referee-s47022]
superseded_by:
tags: [conditioning, gram, superspace, stabilizer-geometry, rotation-walk]
lean:
statement_sha: a62fbc0b77e57779
---

## Statement

Notation of [[S46060]]: $W(a,b)=i^{a\cdot b}Z(a)X(b)$, signed Paulis $P=\pm W(p)$, $R_P=(I-iP)/\sqrt2$, rotation walks $\phi_{t+1}=R_{P_t}\phi_t$ from a unit stabilizer state $\phi_0$, $L_t$ the Lagrangian of $\phi_t$ ([[S44620]]), $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$, $\omega$ the symplectic form. For an isotropic subspace $H\le\mathbb F_2^{2n}$ and a Lagrangian $L$ put $\bar L=(L\cap H^\perp)+H$.
1. $\bar L$ is a Lagrangian, and $D(\bar L,\bar L')\le D(L,L')$ for all Lagrangians $L,L'$.
2. Let $\phi_0,\dots,\phi_k$ be a rotation walk with vectors $p_t$, let $H$ be isotropic with $p_t\in H^\perp$ for all $t$, and let $\psi_t=c_tW(r_t)\phi_t$ with $r_t\in H$ and $|c_t|=1$. (Every walk $\psi_{t+1}=Q_tR_{P_t}\psi_t$ with Paulis $Q_t$ whose vectors lie in such an $H$ has this form.) Let $a=\dim H-\dim(L_0\cap H)$. There are $2^a$ rotation walks $\hat\phi^{(\chi)}_0,\dots,\hat\phi^{(\chi)}_k$, each with steps $R_{P_t}$ and Lagrangians $\bar L_0,\dots,\bar L_k$, and diagonal unitaries $D_\chi$, with $G^\psi=2^{-a}\sum_\chi D_\chi^*\hat G^{(\chi)}D_\chi$, where $G^\psi$, $\hat G^{(\chi)}$ are the Gram matrices. Hence every eigenvalue of $G^\psi$ lies between $\min_\chi\lambda_{\min}(\hat G^{(\chi)})$ and $\max_\chi\lambda_{\max}(\hat G^{(\chi)})$.
3. If moreover $\tau\ge0$ and $D(\bar L_i,\bar L_j)=|i-j|$ whenever $|i-j|\le\tau$, then every eigenvalue of $G^\psi$ lies in $[3-2\sqrt2-\bar\varepsilon,\,3+2\sqrt2+\bar\varepsilon]$ with $\bar\varepsilon=(4+2\sqrt2)2^{-(\tau+1)/2}+\max_i\sum_{|j-i|>\tau}2^{-D(\bar L_i,\bar L_j)/2}$.

## Description

What it says. Pauli corrections that commute with every rotation axis cost nothing: the corrected walk is a convex mix of $2^a$ uncorrected walks on the reduced Lagrangians, and the Kac–Murdock–Szegő window of [[S46060]](2) holds with the reduced distances. The list is its own frame, with no factor $2^{\dim H}$. Since reduction by $H$ can only shorten distances (item 1), the geodesicity hypothesis of item 3 on the $\bar L_t$ is stronger than the same hypothesis on the $L_t$.

Proof sketch. The sector projections $\Pi_\chi$ of $H$ commute with every $R_{P_t}$, have constant weight $2^{-a}$ or $0$ along the walk, and turn each $\phi_t$ into a stabilizer state with Lagrangian $\bar L_t$; the corrections act on sector $\chi$ as the signs $\chi(r_t)$. Item 3 is [[S46060]](2) (row-sum form) applied in each sector.

What it does not say. The hypothesis $p_t\in H^\perp$ cannot be dropped, even for isotropic $H$ on one geodesic chain ([[S47023]]). By [[S46620]](3) and [[S47024]], walks in general are as hard as HF_qp, so this covers a special class only.

Remarks of the referee. In item 2's parenthetical, $\psi_0$ is a unit stabilizer state and $\phi_0=\psi_0$; the diagonal unitaries are $D_\chi=\mathrm{diag}(c_t\chi(g_t))$ (proof file, Section 2); the clause naming the symplectic form $\omega$ in the notation is unused (in [[S44620]] $\omega$ denotes $e^{i\pi/4}$). Hand check by the referee at $n=2$, $H=\langle z_2\rangle$, with nontrivial corrections and $\bar L_t\ne L_t$: the sector formula reproduces the Gram matrix.

## Evidence

`attacks/auto-S45301-drifting-chains/README.md#01-agent-walks`, Section 2 (Lemma 4a, Theorem 4) and Section 4.

## History

- 2026-12-07 created by agent B (claim PR 206) from the round's agent file 01.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`03-referee-S47022.md`): all three items re-derived; the 1-Lipschitz bound holds for all pairs; sector weights $2^{-a}$ or $0$ confirmed. Remarks recorded in the Description, none touching the Statement. Reference to the deprecated [[S47021]] replaced by [[S46620]] and [[S47024]].
