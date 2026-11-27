---
id: S4270
aliases: [S4270]
kind: lemma
title: Weyl action and three-regime Pauli postselection on full-support phases with the corrected scalar
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001]
assumes: []
concludes: []
related: [S2380, S3785, S1482, S1485, S2160]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md, attacks/round36-referee/referee-N79.md]
referees: [attacks/round36-referee/referee-N118.md]
superseded_by:
tags: [quadratic-phases, full-support, weyl-operators, Pauli-postselection, qup2, round36]
lean:
statement_sha: 5223ee090d4e5438
---

## Statement

Let $|\phi_1\rangle,|\phi_\ell\rangle$ be normalized full-support stabilizer states on $n$ qubits with amplitudes $2^{-n/2}i^{a_j(x)}$, where $a_j(x)=m_j\cdot x+2q_j(x)\pmod 4$, and symmetric $\mathbb F_2$-bilinear forms $B_j$ given by $a_j(x\oplus u)\equiv a_j(x)+a_j(u)-a_j(0)+2x^TB_ju\pmod 4$. Let $X^u|x\rangle=|x\oplus u\rangle$, $Z^v|x\rangle=(-1)^{v\cdot x}|x\rangle$. For $u\in\mathbb F_2^n$ let $g=g_1(u)=i^{-a_1(u)+a_1(0)+2u^TB_1u}X^uZ^{B_1u}\in H_{\phi_1}$ be the unique signed stabilizer element of $|\phi_1\rangle$ with $X$-part $u$, and set $v:=(B_\ell-B_1)u\in\mathbb F_2^n$, $R_\ell:=a_\ell-a_1$. Then:

1. $g$ acts on $|\phi_\ell\rangle$ as a scalar multiple of the pure-$Z$ Pauli operator $Z^v$:
   $$g|\phi_\ell\rangle=\zeta_{\ell,u}Z^v|\phi_\ell\rangle,\qquad\zeta_{\ell,u}:=i^{R_\ell(u)-R_\ell(0)}\in\{\pm1,\pm i\},\qquad\zeta_{\ell,u}^2=(-1)^{u^T(B_\ell-B_1)u}.$$
2. The projector $Q_g=\frac{I-g}2$ acts on $|\phi_\ell\rangle$ in three exact regimes, which are exhaustive:
   - **Regime I ($v=0$):** $\zeta_{\ell,u}\in\{\pm1\}$ and $Q_g|\phi_\ell\rangle=\frac{1-\zeta_{\ell,u}}2|\phi_\ell\rangle\in\{0,|\phi_\ell\rangle\}$ has computational support codimension $t=0$.
   - **Regime II ($u^T(B_\ell-B_1)u=1$):** $\zeta_{\ell,u}=\pm i$ and $Q_g|\phi_\ell\rangle=\frac{e^{\mp i\pi/4}}{\sqrt2}|\tilde\phi_\ell\rangle$, where $|\tilde\phi_\ell\rangle$ is a single normalized full-support quadratic phase ($t=0$) with $\tilde a_\ell(x)=a_\ell(x)\pm[v\cdot x]\pmod 4$, $[v\cdot x]\in\{0,1\}$ the lift of $v\cdot x\in\mathbb F_2$, and $\tilde B_\ell=B_\ell+vv^T\pmod 2$. The upper signs belong to $\zeta_{\ell,u}=+i$.
   - **Regime III ($v\ne0$ and $u^T(B_\ell-B_1)u=0$):** $\zeta_{\ell,u}=\pm1$ and $Q_g|\phi_\ell\rangle=\frac{I\mp Z^v}2|\phi_\ell\rangle=\frac12|\phi_\ell\rangle\mp\frac12Z^v|\phi_\ell\rangle$ is supported on the affine hyperplane $\{x:v\cdot x=(1+\zeta_{\ell,u})/2\}$, of codimension $t=1$. The upper sign belongs to $\zeta_{\ell,u}=+1$.

## Description

Successor of [[S2380]], which round 36 refuted (referee N79). What was wrong: the sealed scalar was $i^{R_\ell(u)-R_\ell(0)+2u^T(B_\ell-B_1)u}$, which carries a spurious factor $(-1)^{u\cdot v}$. The route misses a cancellation against $X^uZ^{B_\ell u}|\phi_\ell\rangle=i^{a_\ell(u)-a_\ell(0)+2u^TB_\ell u}|\phi_\ell\rangle$. Counterexample to the root: $n=1$, $\phi_1=|+\rangle$, $\phi_\ell=|{+i}\rangle$, $u=1$, $g=X$, $v=1$; $X|{+i}\rangle=iZ|{+i}\rangle$ while the root gives $-i$.

What changed: only the definition of $\zeta_{\ell,u}$. The factor is $1$ in Regimes I and III, so they are verbatim. In Regime II the displayed form is unchanged, with signs now keyed to the true $\zeta_{\ell,u}$. The defining identity of $B_j$, the lift $[v\cdot x]$, the sign conventions and the hyperplane in Regime III are written out; the root left them to route 05.

Proof. $X^uZ^{B_1u}=X^uZ^{B_\ell u}Z^v=(-1)^{u^Tv}Z^vX^uZ^{B_\ell u}$, and $X^uZ^{B_\ell u}|\phi_\ell\rangle=i^{a_\ell(u)-a_\ell(0)+2u^TB_\ell u}|\phi_\ell\rangle$. The exponent of $i$ in $g|\phi_\ell\rangle$ is $R_\ell(u)-R_\ell(0)+2u^TB_1u+2u^T(B_\ell-B_1)u+2u^TB_\ell u\equiv R_\ell(u)-R_\ell(0)$ mod $4$. Setting $x=u$ in the defining identity gives $a_j(u)-a_j(0)\equiv u^TB_ju$ mod $2$, hence $\zeta_{\ell,u}^2$. The regimes follow by evaluating $\frac12(1-\zeta_{\ell,u}(-1)^{v\cdot x})$ pointwise, as in route 05.

The same action, on a flat and in the form "$\tau_j$ times a character", is [[S3785]].

## Evidence

- `attacks/round31-argon/05-qup2-warning-sigma-clustering.md`, Section 1.2 (Lemma 1.1): regime computation.
- `attacks/round36-referee/referee-N79.md`, S2380: the cancellation, Checks 1 and 2, and the corrected hyperplane.

## History

- 2026-10-31 created in round 36 by agent Y11 as the successor of S2380.
- 2026-10-31 Created by Y11 as the successor of S2380. attacks/round36-referee/Y11-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N118.md`): Correct. Exponent recomputed: $\zeta=i^{R(u)-R(0)}$; parity from the defining identity at $x=u$. All regimes, signs, $\tilde B$, the hyperplane and exhaustiveness rederived pointwise. Checked on four small examples. |
