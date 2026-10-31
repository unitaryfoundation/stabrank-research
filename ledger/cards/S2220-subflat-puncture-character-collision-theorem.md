---
id: S2220
aliases: [S2220]
kind: theorem
title: "Subflat-Puncture Character-Collision Theorem for Thin-Cell Gram Inversion"
status: refuted
priority: normal
date: 2026-10-14
round: attacks/round30-structure
uses: [S4192]
assumes: []
concludes: []
related: [S2108, S1908]
proofs: [attacks/round30-structure/28-referee25-general-mu-cells.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: S4312
tags: [cell-closure, thin-cells, character-gram-matrix, subflat-puncture, walsh-hadamard, woodbury-identity]
lean:
statement_sha: bab63fe5afcd77de
---

## Statement

Let $T \subseteq B_S$ be a cell of size $r = |T| \ge 1$ on a single affine-phase ray, with character matrix $M_{C_T} \in \{\pm 1\}^{C_T \times T}$ on $C_T = A_T \setminus H_1$. Suppose $A_T$ contains an affine subflat $F \subseteq A_T$ of dimension $k$ ($|F| = 2^k$) whose restricted characters $\tau_l|_F$ ($l \in T$) are pairwise distinct on $F$, and suppose the puncture $S := F \cap H_1 \subsetneq F$ is an affine subflat of codimension $c := \mathrm{codim}_F(S) \ge 1$ ($s = |S| = 2^{k-c}$), with direction subspace $U_S = \mathrm{dir}(S) \cong \mathbb{F}_2^{k-c}$ and basepoint $x_0 \in S$.

For each character $\psi \in \widehat{U_S}$, define the **character-collision multiplicity** on $S$:
$$m_S(\psi) := \#\bigl\{l \in T : \psi_l = \psi\bigr\}, \qquad \psi_l(u) := \tau_l(x_0)\tau_l(x_0 + u) \quad (u \in U_S).$$
Then:
1. **(Walsh-Hadamard Diagonalization of $G_S$):** For each $\psi \in \widehat{U_S}$, let $v_\psi \in \{\pm 1\}^S$ be the Fourier mode $(v_\psi)_{x_0 + u} = \psi(u)$. Then $v_\psi$ is an eigenvector of the puncture Gram matrix $G_S = M_S^\top M_S \in \mathbb{Z}^{s \times s}$ with exact eigenvalue
   $$G_S v_\psi = 2^{k-c} m_S(\psi)\, v_\psi, \qquad (2^k I_s - G_S)v_\psi = 2^{k-c}\bigl(2^c - m_S(\psi)\bigr)v_\psi.$$
2. **(Exact Mode-by-Mode Cancellation Formula):** If $m_S(\psi) < 2^c$ for all $\psi \in \widehat{U_S}$ (equivalently, $T$ contains no full $U_S^\perp$-coset of $2^c$ characters on $F$), then $2^k I_s - G_S$ is invertible over $\mathbb{Q}$, $M_{F \setminus S}$ has full column rank $r = |T|$, and for every $y_{F \setminus S} = M_{F \setminus S} c$ with $\widehat{y}_0 = M_{F \setminus S}^\top y_{F \setminus S}$, every $l \in T$ satisfies
   $$2^k\bigl(2^c - m_S(\psi_l)\bigr) c_l = \bigl(2^c - m_S(\psi_l)\bigr)(\widehat{y}_0)_l + \tau_l(x_0)\,(v_{\psi_l}^\top M_S^\top \widehat{y}_0).$$
   Consequently,
   $$\epsilon_T(V) \le \epsilon_T \le 2k + 2\max_{l \in T} v_2\bigl(2^c - m_S(\psi_l)\bigr).$$
3. **(Zero-Loss Puncture Criterion):** If $m_S(\psi_l)$ is odd for every $l \in T$ — in particular, if $m_S(\psi) \le 1$ for all $\psi \in \widehat{U_S}$ (meaning the restricted characters $\tau_l|_S$ are still pairwise distinct on $S$ up to sign) — then $v_2(2^c - m_S(\psi_l)) = 0$ for all $l \in T$, so the puncture loses zero powers of $\varpi$:
   $$\epsilon_T(V) \le \epsilon_T \le 2k.$$

## Description

Generalizes `S2165` from singleton punctures ($|S| = 1$, $c = k$) to arbitrary affine subflat punctures $S = F \cap H_1$ of any codimension $c \ge 1$ ($|S| = 2^{k-c}$). Because $S = x_0 + U_S$ is an affine subflat of $F$, the puncture Gram matrix $G_S = M_S^\top M_S$ is a $U_S$-group-convolution matrix that diagonalizes completely in the Walsh-Hadamard basis $\{v_\psi\}_{\psi \in \widehat{U_S}}$ of $S$, and the subflat size factor $2^{k-c}$ cancels identically between the orthogonal projector $2^{-(k-c)}v_\psi v_\psi^\top$ and the eigenvalue $2^{k-c}(2^c - m_S(\psi))$.

## Proof

Write $S = x_0 + U_S$ where $U_S = \mathrm{dir}(S) \subseteq \mathrm{dir}(F) \cong \mathbb{F}_2^k$ has dimension $k - c$. For each $l \in T$, since $\tau_l|_F$ is an affine $\{\pm 1\}$-character on $F$, its restriction to $S$ satisfies $\tau_l(x_0 + u) = \sigma_l \psi_l(u)$ for all $u \in U_S$, where $\sigma_l = \tau_l(x_0) \in \{\pm 1\}$ and $\psi_l \in \widehat{U_S}$ is a group character of $U_S$.

**(1)** Fix $\psi \in \widehat{U_S}$ and consider $v_\psi \in \{\pm 1\}^S$ with $(v_\psi)_{x_0+u} = \psi(u)$. For each $l \in T$, the $l$-th entry of $M_S^\top v_\psi \in \mathbb{Z}^T$ is
$$(M_S^\top v_\psi)_l = \sum_{u \in U_S} \sigma_l \psi_l(u)\psi(u) = \begin{cases} 2^{k-c}\sigma_l & \text{if } \psi_l = \psi, \\ 0 & \text{if } \psi_l \ne \psi, \end{cases}$$
by character orthogonality on $U_S$ ($|U_S| = 2^{k-c}$). Applying $M_S$ (whose $(x_0+u, l)$ entry is $\sigma_l \psi_l(u)$) gives, for each $u \in U_S$,
$$(G_S v_\psi)_{x_0+u} = (M_S M_S^\top v_\psi)_{x_0+u} = \sum_{l \in T : \psi_l = \psi} \sigma_l \psi_l(u) \cdot 2^{k-c}\sigma_l = 2^{k-c} m_S(\psi)\psi(u) = 2^{k-c} m_S(\psi)(v_\psi)_{x_0+u},$$
using $\sigma_l^2 = 1$ and $\psi_l(u) = \psi(u)$ whenever $\psi_l = \psi$. Notice that in the notation of `S2164`, $M_S \in \{\pm 1\}^{S \times T}$ has rows indexed by $S$ and columns by $T$, so $G_S = M_S M_S^\top \in \mathbb{Z}^{S \times S}$ acts on $\mathbb{Q}^S$ with eigenvector $v_\psi$ and eigenvalue $2^{k-c}m_S(\psi)$. (Equivalently, writing $N_S = M_S^\top \in \{\pm 1\}^{T \times S}$ as in `S2164`, $G_S = N_S^\top N_S$.)

**(2)** Since $\{2^{-(k-c)/2} v_\psi\}_{\psi \in \widehat{U_S}}$ is an orthonormal eigenbasis of $\mathbb{Q}^S$, the spectral decomposition of $(2^k I_s - G_S)^{-1}$ is
$$(2^k I_s - G_S)^{-1} = \sum_{\psi \in \widehat{U_S}} \frac{1}{2^{k-c}(2^c - m_S(\psi))} \cdot \frac{v_\psi v_\psi^\top}{2^{k-c}}.$$
By `S2164`(2), for any $y_{F \setminus S} = M_{F \setminus S}c$ and $\widehat{y}_0 = M_{F \setminus S}^\top y_{F \setminus S}$,
$$2^k c = \widehat{y}_0 + M_S^\top (2^k I_s - G_S)^{-1} M_S \widehat{y}_0.$$
Look at the $l$-th coordinate ($l \in T$). Since $(M_S^\top v_\psi)_l = 2^{k-c}\sigma_l \delta_{\psi, \psi_l}$, only the $\psi = \psi_l$ mode contributes to row $l$ of $M_S^\top (2^k I_s - G_S)^{-1} M_S$:
$$\bigl(M_S^\top (2^k I_s - G_S)^{-1} M_S \widehat{y}_0\bigr)_l = \frac{2^{k-c}\sigma_l}{2^{k-c}(2^c - m_S(\psi_l)) \cdot 2^{k-c}} (v_{\psi_l}^\top M_S \widehat{y}_0).$$
Wait: let us check the factor of $2^{k-c}$ in $v_{\psi_l}^\top M_S \widehat{y}_0$! Since $\widehat{y}_0 = M_{F \setminus S}^\top y_{F \setminus S}$ and $M_S^\top v_{\psi_l}$ has entries $2^{k-c}\sigma_{l'}$ for $\psi_{l'} = \psi_l$ and $0$ otherwise, we have
$$v_{\psi_l}^\top M_S \widehat{y}_0 = (M_S^\top v_{\psi_l})^\top \widehat{y}_0 = 2^{k-c} \sum_{l' \in T : \psi_{l'} = \psi_l} \sigma_{l'} (\widehat{y}_0)_{l'}!$$
Therefore **both** factors of $2^{k-c}$ in the denominator cancel against $(M_S^\top v_{\psi_l})_l = 2^{k-c}\sigma_l$ and $v_{\psi_l}^\top M_S \widehat{y}_0 = 2^{k-c}\sum_{\psi_{l'}=\psi_l} \sigma_{l'}(\widehat{y}_0)_{l'}$, yielding the exact identity
$$2^k\bigl(2^c - m_S(\psi_l)\bigr)c_l = \bigl(2^c - m_S(\psi_l)\bigr)(\widehat{y}_0)_l + \sigma_l \sum_{l' \in T : \psi_{l'} = \psi_l} \sigma_{l'} (\widehat{y}_0)_{l'}.$$
If $y_{F \setminus S} \equiv 0 \pmod{\varpi^e}$, then $\widehat{y}_0 \equiv 0 \pmod{\varpi^e}$, so the right-hand side lies in $\varpi^e R$. Dividing by $2^k(2^c - m_S(\psi_l))$ loses at most $2k + 2v_2(2^c - m_S(\psi_l))$ powers of $\varpi$, giving $\epsilon_T(V) \le \epsilon_T \le 2k + 2\max_{l \in T} v_2(2^c - m_S(\psi_l))$.

**(3)** When $m_S(\psi_l)$ is odd for every $l \in T$, since $c \ge 1$ we have $2^c$ even, so $2^c - m_S(\psi_l)$ is odd and $v_2(2^c - m_S(\psi_l)) = 0$. $\square$

## Evidence

Refuted in round 37: the counterexample is in `attacks/round37-referee/Y15-report.md`, under this card.

## History

- 2026-04-16: Created in Round 30 Route 28 (`attacks/round30-structure/28-referee25-general-mu-cells.md`).
- 2026-10-30 Needs the Gram identity, cited as S2164(2), which S2164 does not contain; S4192(2) states it exactly. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Sealed identity is off by $2^{k-c}$ ($4=6$ at $n=2$), and $\tau,-\tau$ break full column rank; attacks/round37-referee/Y15-note.md N1. Corrected in S4312; see attacks/round37-referee/Y15-report.md.
