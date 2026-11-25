---
id: S40642
aliases: [S40642]
kind: theorem
title: SDP relaxation tau_sdp of tau - exact duality, equivalence to extent up to dim V, and impossibility of black-box rounding to tau
status: refereed
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2301, S2303, S4271, S4394, S4547]
assumes: []
concludes: []
related: [S4580, S39565]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [conditioning, extent, sdp, duality, superspace, barrier, NORM-BASED, round62]
lean:
statement_sha: caee6804692c632e
---

## Statement

For any nonzero subspace $V\subseteq(\mathbb C^2)^{\otimes n}$ of dimension $s=\dim V$, define the full-support phase-domination SDP value
$$\tau_{\mathrm{sdp}}(V):=\min\Big\{\sum_{\psi\in\mathrm{Stab}_n^{\mathrm{fs}}}w_\psi:\ w_\psi\ge0,\ P_V\preceq\sum_{\psi\in\mathrm{Stab}_n^{\mathrm{fs}}}w_\psi|\psi\rangle\langle\psi|\Big\},$$
and $\tau_{\mathrm{sdp}}^{\mathrm{stab}}(V)$ analogously over all normalized stabilizer states $\mathrm{Stab}_n$. Put $\xi_{\mathrm{fs}}(V)=\sup_{0\ne v\in V}\Lambda_{\mathrm{fs}}(v)^2/\|v\|^2$ and $\xi_V=\sup_{0\ne v\in V}\xi(v)/\|v\|^2$. Then:

1. Strong SDP duality holds: $\tau_{\mathrm{sdp}}(V)=\max_{Y\succeq0}\{\mathrm{Tr}(P_VY):\langle\psi|Y|\psi\rangle\le1\ \forall\psi\in\mathrm{Stab}_n^{\mathrm{fs}}\}$, whereas $\xi_{\mathrm{fs}}(V)$ equals the exact same maximum restricted to $\mathrm{rank}(Y)\le1$ (and analogously for $\tau_{\mathrm{sdp}}^{\mathrm{stab}}(V)$ vs $\xi_V$ over $\mathrm{Stab}_n$).
2. $\xi_{\mathrm{fs}}(V)\le\tau_{\mathrm{sdp}}(V)\le\min_{\mathrm{ONB}\,(e_i)}\sum_{i=1}^s\xi_{\mathrm{fs}}(e_i)\le s\,\xi_{\mathrm{fs}}(V)$ and $\tau_{\mathrm{sdp}}(V)\le\tau(V)$; likewise $\xi_V\le\tau_{\mathrm{sdp}}^{\mathrm{stab}}(V)\le s\,\xi_V\le s\,\tau_{\mathrm{sdp}}(V)\le s\,\tau(V)$. In particular, every span $V$ of $s\ge1$ full-support phases satisfies $\tau_{\mathrm{sdp}}(V)\le s\,2^{4\sqrt{s\log_2(2s)}}$.
3. Black-box rounding from $\tau_{\mathrm{sdp}}$ to $\tau$ is impossible even at $\dim V=1$: for $v_n=|+^n\rangle+2^{-n/2}|0^n\rangle$, $\tau_{\mathrm{sdp}}(\mathbb Cv_n)<4$ while $\tau(\mathbb Cv_n)\ge\mathrm{fs}(|0^n\rangle)-1\ge\frac{n^2}{288\log_2 n+O(1)}-1$; and there exists a unit vector $|\psi\rangle$ with $\mathrm{Re}\langle+^n|\psi\rangle\ge0$ such that $w_n=|+^n\rangle+2^{-n/2}|\psi\rangle$ satisfies $\tau_{\mathrm{sdp}}(\mathbb Cw_n)<4$ while $\tau(\mathbb Cw_n)\ge2^n-1$.

## Description

NORM-BASED. Clarifies the structural gap between the superspace conditioning number $\tau(V)$ ([[S4547]], [[S4580]]) and the span extent $\xi_{\mathrm{fs}}(V)$. Any phase basis $P$ of a superspace $W\supseteq V$ gives $P_V\preceq P_W\preceq\lambda_{\min}(G(P))^{-1}\sum_{\psi\in P}|\psi\rangle\langle\psi|$, so $\tau_{\mathrm{sdp}}(V)$ is the natural SDP relaxation of $\tau(V)$. Surprisingly, $\tau_{\mathrm{sdp}}(V)$ is tight to $\xi_{\mathrm{fs}}(V)$ within a factor $\dim V$ (via operator Cauchy-Schwarz on an orthonormal basis of $V$), hence is already bounded by $s\,2^{4\sqrt{s\log_2(2s)}}$ on $s$-phase spans (via [[S4394]](A)), whereas the best known $n$-independent bound on $\tau(V)$ itself remains $s(16s)^{s-1}$ ([[S4462]]). Clause (3) shows that any rounding from $\tau_{\mathrm{sdp}}$ to $\tau$ must genuinely use the fact that $V$ is spanned by $s$ phases, since for general $1$-dimensional subspaces $\tau/\tau_{\mathrm{sdp}}$ can be exponential in $n$.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.3 (Theorem 3).

## History

- 2026-11-25 created in round 62 by line 07.
