---
id: S40882
aliases: [S40882]
kind: lemma
title: Multilinear non-abelian quadratic-phase Pauli average lemma - E_{x in V}[(-1)^Q(x) pi_1(x)...pi_t(x)] = 2^(-s/2) W Pi_M with s >= (1/2) rank(B_{R_P}) independent of Q
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2301, S40880]
assumes: []
concludes: []
related: [S40644, S40760, S40883]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: [attacks/round62-dicke-beyond-32-25/16-referee-13.md]
superseded_by:
tags: [pauli-average, non-abelian, quadratic-form, Clifford, extent, NORM-BASED, round62]
lean:
statement_sha: 44819fbe59ab7dfc
---

## Statement

Let $t\ge1$, let $H_1,\dots,H_t$ be abelian groups of Hermitian signed Paulis on $n$ qubits with $-I\notin H_a$, let $V$ be a finite elementary abelian $2$-group ($|V|=2^k$), let $\pi_a:V\to H_a$ ($1\le a\le t$) be group homomorphisms, and let $Q:V\to\mathbb F_2$ be a quadratic form with polar form $B_Q(x,y)=Q(x+y)+Q(x)+Q(y)+Q(0)$. Put $P(x):=\pi_1(x)\cdots\pi_t(x)$, $T:=\mathbb E_{x\in V}[(-1)^{Q(x)}P(x)]$,
$$\Psi(x,z):=B_Q(x,z)+\sum_{1\le a<b\le t}\langle\overline{\pi_b(x)},\overline{\pi_a(z)}\rangle_s,\qquad R_P(x):=\sum_{1\le a<b\le t}\langle\overline{\pi_a(x)},\overline{\pi_b(x)}\rangle_s,$$
$N_P:=\{x\in V:\sum_{a=1}^t\overline{\pi_a(x)}=0\in\mathbb F_2^{2n}\}$, $D_{\mathrm{eff}}:=2^{n-k+\dim N_P}$, and $s:=\mathrm{rank}_{\mathbb F_2}(\Psi)$. Then:

1. $\Psi(x,z)+\Psi(z,x)=B_{R_P}(x,z)$ (independent of $Q$), so $s\ge\frac12\mathrm{rank}_{\mathbb F_2}(B_{R_P})$.
2. Either $T=0$, or $T^\dagger T=2^{-s}\Pi_{\mathcal M}$ and $TT^\dagger=2^{-s}\Pi_{\mathcal M'}$ where $\mathcal M,\mathcal M'\subseteq(\mathbb C^2)^{\otimes n}$ are stabilizer codes of dimension $\dim\mathcal M=\dim\mathcal M'\le2^s D_{\mathrm{eff}}$, and $T=2^{-s/2}W\Pi_{\mathcal M}$ for a Clifford isometry $W:\mathcal M\to\mathcal M'$ (extending to $U\in\mathrm{Cliff}_n$).
3. Consequently, in all cases $\|T\|_{\mathrm{op}}\le2^{-s/2}\le2^{-\mathrm{rank}(B_{R_P})/4}$, $\chi(Tv)\le\chi(v)$ for every $v\in(\mathbb C^2)^{\otimes n}$, and $\Lambda_S(Tv)\le\sqrt{D_{\mathrm{eff}}}\,\|\Pi_{\mathcal M}v\|\le\sqrt{D_{\mathrm{eff}}}\,\|v\|$ unconditionally in $s$.

## Description

NORM-BASED. Generalizes the abelian quadratic-phase Pauli average lemma [[S40644]] ($t=1$) to arbitrary multilinear non-abelian products $P(x)=\pi_1(x)\cdots\pi_t(x)$ of $t\ge1$ abelian stabilizer homomorphisms. Crucial engine behind the $(2d-1)$-cluster elimination hierarchy [[S40883]]: because $B_Q$ is symmetric over $\mathbb F_2$, the antisymmetrization $\Psi+\Psi^T=B_{R_P}$ is completely independent of $Q$, forcing $\|T\|_{\mathrm{op}}\le2^{-\mathrm{rank}(B_{R_P})/4}$ simultaneously for **every** quadratic character $(-1)^Q$ (including $Q=0$!), while the $2^{s/2}$ growth of $\sqrt{\dim\mathcal M'}$ cancels $2^{-s/2}$ identically to give an $s$-independent extent bound $\Lambda_S(Tv)\le\sqrt{D_{\mathrm{eff}}}\|v\|$.

Proof idea: Direct coordinate-free expansion of $T^\dagger T$ substitutes $y=x+z$, reducing the inner sum over $x\in V$ to $\mathbf 1[z\in K_R]$ ($K_R=\ker_R\Psi$, $\dim K_R=k-s$); on $K_R$, $h(z)=(-1)^{Q(z)+Q(0)}P(z)$ is an abelian Hermitian Pauli homomorphism, giving $T^\dagger T=2^{-s}\Pi_{\mathcal M}$ (or $0$). Postselecting a $(2n+k)$-qubit stabilizer state on $\langle+_V|$ shows the Choi state $|\Psi_T\rangle$ is a $2n$-qubit stabilizer state, so $W=2^{s/2}T$ is a Clifford isometry.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.3 (Lemma 3).

## History

- 2026-11-25 created in round 62 by line 13.
