---
id: S2380
aliases: [S2380]
kind: lemma
title: Explicit Weyl action and three-regime Pauli postselection on full-support quadratic phases
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S1482, S1485, S2160]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md]
referees: []
superseded_by: S4270
tags: [quadratic-phases, full-support, weyl-operators, Pauli-postselection, qup2, round31]
statement_sha: 47029a93befc2b05
---

## Statement

Let $|\phi_1\rangle, |\phi_\ell\rangle$ be normalized full-support stabilizer states on $n$ qubits with amplitudes $2^{-n/2} i^{a_j(x)}$ ($a_j(x) = m_j \cdot x + 2q_j(x) \pmod 4$) and symmetric $\mathbb{F}_2$-bilinear forms $B_1, B_\ell$. For every $u \in \mathbb{F}_2^n$, let $g = g_1(u) = i^{-a_1(u)+a_1(0)+2u^T B_1 u} X^u Z^{B_1 u} \in H_{\phi_1}$ be the unique signed stabilizer element of $|\phi_1\rangle$ with $X$-part $u$, and set $v := (B_\ell - B_1)u \in \mathbb{F}_2^n$ and $R_\ell := a_\ell - a_1$. Then:
1. $g$ acts diagonally on $|\phi_\ell\rangle$ as a scalar multiple of the pure-$Z$ Pauli operator $Z^v$:
   $$g |\phi_\ell\rangle = \zeta_{\ell, u} Z^v |\phi_\ell\rangle, \qquad \zeta_{\ell, u} := i^{R_\ell(u) - R_\ell(0) + 2u^T(B_\ell - B_1)u} \in \{\pm 1, \pm i\}, \qquad \zeta_{\ell, u}^2 = (-1)^{u^T(B_\ell - B_1)u}.$$
2. The Pauli postselection projector $Q_g = \frac{I - g}{2}$ acts on $|\phi_\ell\rangle$ in three exact regimes:
   - **Regime I ($v = 0$):** $\zeta_{\ell, u} \in \{\pm 1\}$ and $Q_g |\phi_\ell\rangle = \frac{1 - \zeta_{\ell, u}}{2} |\phi_\ell\rangle \in \{0, |\phi_\ell\rangle\}$ has computational support codimension $t = 0$.
   - **Regime II ($u^T(B_\ell - B_1)u = 1$):** $\zeta_{\ell, u} = \pm i$ and $Q_g |\phi_\ell\rangle = \frac{e^{\mp i\pi/4}}{\sqrt{2}} |\tilde{\phi}_\ell\rangle$, where $|\tilde{\phi}_\ell\rangle$ is a single normalized full-support quadratic phase ($t = 0$) with $\tilde{a}_\ell(x) = a_\ell(x) \pm (v \cdot x) \pmod 4$ and $\tilde{B}_\ell = B_\ell + v v^T \pmod 2$.
   - **Regime III ($v \ne 0$ and $u^T(B_\ell - B_1)u = 0$):** $\zeta_{\ell, u} = \pm 1$ and $Q_g |\phi_\ell\rangle = \frac{I \mp Z^v}{2} |\phi_\ell\rangle = \frac{1}{2}|\phi_\ell\rangle \mp \frac{1}{2} Z^v |\phi_\ell\rangle$ is supported on an affine hyperplane of codimension $t = 1$.

## Description

Computes the exact action of any stabilizer element $g \in H_{\phi_1}$ of a full-support quadratic phase $|\phi_1\rangle$ on any other full-support quadratic phase $|\phi_\ell\rangle$. Because $X^u Z^{B_\ell u}$ fixes $|\phi_\ell\rangle$ up to a scalar in $\mu_4$, the Weyl operator $X^u Z^{B_1 u} = (-1)^{u^T(B_\ell - B_1)u} Z^{(B_\ell - B_1)u} X^u Z^{B_\ell u}$ acts on $|\phi_\ell\rangle$ as a pure-$Z$ character twist $Z^v$ ($v = (B_\ell - B_1)u$). Crucially, when $u^T(B_\ell - B_1)u = 1$ (Regime II, where $X^u Z^{B_1 u}$ and $X^u Z^{B_\ell u}$ anticommute), the projector $\frac{I \mp i Z^v}{2}$ multiplies amplitudes by $\frac{1 \mp i(-1)^{v \cdot x}}{2} = 2^{-1/2} e^{\mp i\pi/4} i^{\pm (v \cdot x)}$, which has constant modulus $2^{-1/2}$ on all of $\mathbb{F}_2^n$ and preserves full support ($\Delta t = 0$).

## Evidence

Proved in `attacks/round31-argon/05-qup2-warning-sigma-clustering.md` Section 1.2 (Lemma 1.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N79.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N79.md`): Wrong. Sealed $\zeta$ has a spurious factor $(-1)^{u\cdot v}$. $n=1$, $\phi_1=\lvert+\rangle$, $\phi_\ell=\lvert{+i}\rangle$, $u=1$: $X\lvert{+i}\rangle=iZ\lvert{+i}\rangle$, sealed gives $-i$. Fix: $\zeta=i^{R(u)-R(0)}$. |
- 2026-10-31 Sealed $\zeta$ has a spurious factor $(-1)^{u\cdot v}$: $n=1$, $|+\rangle$, $|{+i}\rangle$, $u=1$ (attacks/round36-referee/referee-N79.md); successor S4270; attacks/round36-referee/Y11-report.md.
