---
id: S2482
aliases: [S2482]
kind: theorem
title: Multi-subflat block-Walsh puncture theorem and transverse odd-coset zero-loss law
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S0423, S2100, S2220, S4192]
assumes: []
concludes: []
related: [S1908, S2108, S2480, S2481, S2483]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: []
superseded_by: S4313
tags: [cells, punctured-flat, character-gram-matrix, walsh-hadamard, woodbury-identity, S2108, round31]
statement_sha: a279be74ff475591
---

## Statement

Let $F \subseteq A_T$ ($|F| = 2^k$) be an affine subflat on which the restricted phases $\tau_j|_F$ ($j \in T$, $|T| = r$) are pairwise distinct affine $\{\pm 1\}$-characters, and let $S := F \setminus \Omega_T \subsetneq F$ be the puncture locus on $F$.
1. **(Block-Walsh Diagonalization for $q$ Cosets of a Common Subspace $U_0$):** Suppose $S = \bigsqcup_{p=1}^q (x_p + U_0)$ is a disjoint union of $q$ affine cosets of a linear subspace $U_0 \le \mathrm{dir}(F)$ of codimension $c = k - \dim U_0 \ge 1$ ($1 \le q < 2^c$, $s = |S| = q 2^{k-c}$). For each character $\psi \in \widehat{U_0}$, let $T_\psi := \{j \in T : \tau_j(x_1)\tau_j(x_1 + u) = \psi(u) \ \forall u \in U_0\}$, $m_{U_0}(\psi) := |T_\psi|$, $A_\psi := (\tau_j(x_p))_{1 \le p \le q, j \in T_\psi} \in \{\pm 1\}^{q \times m_{U_0}(\psi)}$, and $G_\psi := A_\psi A_\psi^\top \in \mathbb{Z}^{q \times q}$. Then the puncture Gram matrix $G_S = M_S M_S^\top \in \mathbb{Z}^{s \times s}$ block-diagonalizes in the Walsh-Hadamard basis of $U_0$ into the orthogonal direct sum of $2^{k-c} G_\psi$ ($\psi \in \widehat{U_0}$), the factor $2^{k-c}$ cancels identically in the Woodbury inversion on every mode $\psi$, and whenever $\det(2^c I_q - G_\psi) \ne 0$ for all $\psi \in \widehat{U_0}$, every $y_{F \setminus S} = M_{F \setminus S} c \in R^{F \setminus S}$ with $\widehat{y}_0 = M_{F \setminus S}^\top y_{F \setminus S}$ satisfies
   $$2^k c_{T_\psi} = (\widehat{y}_0)_{T_\psi} + A_\psi^\top (2^c I_q - G_\psi)^{-1} A_\psi (\widehat{y}_0)_{T_\psi},$$
   $$\epsilon_T(V) \le \epsilon_T \le 2k + \max_{\psi \in \widehat{U_0}} v_\varpi\Big(d_{\min(q, m_{U_0}(\psi))}\big(2^c I_q - G_\psi\big)\Big).$$
2. **(Separating $U_0$ with $q$ Parallel Cosets — Odd-$q$ Zero-Loss Law):** If $U_0$ separates $T$ ($m_{U_0}(\psi) \le 1$ for all $\psi \in \widehat{U_0}$), then $2^{k-c}(2^c - q) c_j \in R$ for all $j \in T$, so
   $$\epsilon_T(V) \le \epsilon_T \le 2(k - c) + 2 v_2(2^c - q) \le 2k + 2 v_2(2^c - q).$$
   In particular, whenever $q$ is odd ($q \in \{1, 3, 5, \dots\}$), $2^c - q$ is odd and $\epsilon_T(V) \le \epsilon_T \le 2(k - c) < 2k$ with zero $\varpi$-adic loss.
3. **(Two Parallel Subflats $q = 2$):** If $q = 2$, then for each $\psi \in \widehat{U_0}$, $2^c I_2 - G_\psi$ has exact eigenvalues $2(2^{c-1} - m_+(\psi))$ and $2(2^{c-1} - m_-(\psi))$ where $m_\pm(\psi) = \#\{j \in T_\psi : \tau_j(x_1)\tau_j(x_2) = \pm 1\} \le 2^{c-1}$, giving $\epsilon_T \le 2k + 2 + 2\max_{\psi, \sigma} v_2(2^{c-1} - m_\sigma(\psi))$ whenever $m_\pm(\psi) < 2^{c-1}$.
4. **(Transverse Multi-Subflat Punctures — Universal Odd-Coset Zero-Loss Law):** If $S = \bigcup_{i=1}^m S_i$ where $S_1, \dots, S_m \subset F$ are affine subflats of codimensions $c_1, \dots, c_m \ge 1$ in general position ($\mathrm{codim}_F(\bigcap_{i=1}^m S_i) = \sum_{i=1}^m c_i =: c \le k$) and $U_0 := \bigcap_{i=1}^m \mathrm{dir}(S_i)$ separates $T$, then $S$ is a union of $q = 2^c - \prod_{i=1}^m (2^{c_i} - 1)$ cosets of $U_0$ with $2^c - q = \prod_{i=1}^m (2^{c_i} - 1)$ odd, so
   $$\epsilon_T(V) \le \epsilon_T \le 2\Big(k - \sum_{i=1}^m c_i\Big) \le 2k.$$

## Description

Generalizes `S2220` from a single subflat puncture ($q = 1$) to arbitrary multi-subflat punctures $S = \bigsqcup_{p=1}^q (x_p + U_0)$ formed by $q$ cosets of a common direction subspace $U_0 \le \mathrm{dir}(F)$. Because the multiplicative derivative $\psi_j \in \widehat{U_0}$ of an affine character $\tau_j|_F$ along $U_0$ is independent of the coset representative $x_p$, the $q 2^{k-c} \times q 2^{k-c}$ Gram matrix $G_S$ decouples across $\psi \in \widehat{U_0}$ into $q \times q$ collision blocks $2^{k-c} G_\psi$, and the factor $2^{k-c}$ cancels identically. When $S_1, \dots, S_m \subset F$ are transverse subflats whose intersection separates $T$, the surviving complement $F \setminus \bigcup_{i=1}^m S_i$ consists of $\prod_{i=1}^m (2^{c_i} - 1)$ (odd!) cosets of $U_0$, yielding zero $\varpi$-adic loss.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 2 (Theorem 2.1).
- Verified computationally in `scripts/r31_10_kraft_slicing_verify.py`.

Refuted in round 37: the counterexample is in `attacks/round37-referee/referee-R10.md`, under this card.

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 Needs the Gram identity, cited as S2164(2), which S2164 does not contain; S4192(2) states it exactly. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R10.md`): Wrong. Card drops the route's orthogonality. $\tau,-\tau$ are distinct characters: with $k=1$, $|T|=3$, clause 1's identity fails and its bound gives $\epsilon_T\le2$ against true $3$. End bound with $d_{\min(q,m)}$ is also unp
- 2026-10-31 Orthogonality dropped: $\tau,-\tau$ give a failing identity and bound (referee R10). End bound with $d_{\min(q,m)}$ unproved at $1<m<q$. Replaced in S4313; see attacks/round37-referee/Y15-report.md.
