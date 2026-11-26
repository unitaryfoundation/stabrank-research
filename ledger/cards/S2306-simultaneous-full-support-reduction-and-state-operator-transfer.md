---
id: S2306
aliases: [S2306]
kind: proposition
title: simultaneous full-support reduction F V subseteq span(D_j |+^n>) with r <= 2k - 1 and linear-overhead operator-to-state extent transfer
status: refereed
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2302]
assumes: []
concludes: []
related: [S2301, S2303, S1421]
proofs: [attacks/round31-argon/01-sinha-lovitz-mod3-lit.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by:
tags: [full-support, Clifford-rank, extent, reduction, Sinha-Lovitz, round31]
lean:
statement_sha: 7a353fb0b885e434
---

## Statement

(1) For every normalized $n$-qubit stabilizer state $|s\rangle$ whose computational support has codimension $t(|s\rangle)=\log_2|G_s\cap\mathcal Z_n|$, a uniformly random Clifford $F\in\mathrm{Cliff}_n$ satisfies $\mathbb E_F[2^{t(F|s\rangle)}]=\frac{2^{n+1}}{2^n+1}<2$. Consequently, for every subspace $V\subseteq(\mathbb C^2)^{\otimes n}$ spanned by $k\ge1$ stabilizer states, there exist $F\in\mathrm{Cliff}_n$ and diagonal Cliffords $D_1,\dots,D_r$ with $r\le 2k-1$ such that $FV\subseteq\mathrm{span}\{D_j|+^n\rangle:1\le j\le r\}$. (2) If a nondecreasing function $B$ satisfies $\Lambda_C(A)^2\le B(r)2^{-n}\|A\|_F^2$ whenever $\chi_C(A)\le r$, then every vector $|v\rangle$ with $\chi(|v\rangle)\le k$ satisfies $\xi(|v\rangle)\le B(2k-1)\||v\rangle\|^2$.

## Description

Sinha and Lovitz (`arXiv:2610.06819v1`, Lemma A.1, Lemma A.2, Proposition B.1, and Theorem B.2). (1) By transitivity of $\mathrm{Cliff}_n$ on the $4^n-1$ nonidentity phase-free Paulis, each nonidentity element of $\mathcal Z_n$ lies in $FG_sF^\dagger$ with probability $(2^n-1)/(4^n-1)=1/(2^n+1)$, so $\mathbb E_F|G_{F|s\rangle}\cap\mathcal Z_n|=1+\frac{2^n-1}{2^n+1}<2$. By linearity of expectation and integrality of $\sum_{i=1}^k 2^{t(F|s_i\rangle)}$, some $F\in\mathrm{Cliff}_n$ satisfies $\sum_{i=1}^k 2^{t(F|s_i\rangle)}\le 2k-1$, and expanding the support indicator $\Pi_{\mathcal A_i}$ of each $F|s_i\rangle$ writes $F|s_i\rangle$ as a sum of $2^{t(F|s_i\rangle)}$ full-support states $D|+^n\rangle$. (2) Lifting $F|v\rangle$ to $A_v=2^{n/2}\mathrm{diag}((F|v\rangle)_x)_{x\in\mathbb F_2^n}$ gives $\chi_C(A_v)\le 2k-1$, $2^{-n}\|A_v\|_F^2=\||v\rangle\|^2$, and $\Lambda_S(|v\rangle)\le\Lambda_C(A_v)$. Agent 02 (`S2320`–`S2339`) sharpens (1) by replacing random $F\in\mathrm{Cliff}_n$ with $F=H^{\otimes n}D$ for a random diagonal Clifford $D$, where $\mathbb E_D[2^{t(H^{\otimes n}D|s\rangle)}]=2-2^{t(|s\rangle)-n}<2$.

## Evidence

arXiv:2610.06819 Appendices A and B (Lemmas A.1–A.2, Proposition B.1, Theorem B.2); self-contained proof in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` Section 5 (Proposition 5.2).

## History

- 2026-10-22 created in round 31 by agent 01.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
