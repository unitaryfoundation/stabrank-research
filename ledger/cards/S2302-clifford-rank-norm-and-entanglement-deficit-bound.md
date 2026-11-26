---
id: S2302
aliases: [S2302]
kind: theorem
title: Clifford rank-coefficient norm bound Lambda_C(A)^2 <= 2^(12 sqrt(k log2(2k))) 2^(-n) ||A||_F^2 via entanglement deficit
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2300]
assumes: []
concludes: []
related: [S2301, S2303, S2306]
proofs: [attacks/round31-argon/01-sinha-lovitz-mod3-lit.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by:
tags: [Clifford-rank, coefficient-norm, entanglement-deficit, Sinha-Lovitz, round31]
lean:
statement_sha: 878b22b464cd2bd0
---

## Statement

For an operator $A\in M_{2^n}(\mathbb C)$, let $\chi_C(A)=\min\{k:A\in\mathrm{span}(C_1,\dots,C_k),\ C_i\in\mathrm{Cliff}_n\}$ and $\Lambda_C(A)=\min\{\sum_i|c_i|:A=\sum_ic_iC_i,\ C_i\in\mathrm{Cliff}_n\}$. If $\chi_C(A)\le k$, then for $k\ge2$ and every integer $2\le r\le k$,
$$\Lambda_C(A)^2\ \le\ (2k)^{4r}\,\frac{4^{\lfloor k/r\rfloor+1}-1}{3}\,2^{-n}\|A\|_F^2,$$
and $\Lambda_C(A)^2\le\frac{4^k-1}{3}2^{-n}\|A\|_F^2$ for all $k\ge1$. In particular, with $\mathcal B(0)=0$ and $\mathcal B(k)=2^{12\sqrt{k\log_2(2k)}}$ for $k\ge1$, every operator $A$ with $\chi_C(A)\le k$ satisfies $\Lambda_C(A)^2\le\mathcal B(k)2^{-n}\|A\|_F^2$.

## Description

Sinha and Lovitz (`arXiv:2610.06819v1`, Theorem 1.2, Lemmas 4.2–4.6, Theorem 4.7, and Corollary 4.9). Under the normalized Choi map $|A\rangle\rangle=(A\otimes I)|\Phi_{2^n}\rangle$ ($\||A\rangle\rangle\|^2=2^{-n}\|A\|_F^2$), Clifford unitaries correspond to $2n$-qubit stabilizer states $\mathcal M_n$ with zero entanglement deficit $a(|s\rangle)=n-\log_2\mathrm{SR}(|s\rangle)=0$ across the balanced $n:n$ cut, and $\Lambda_C(A)=\Lambda_{\mathcal M}(|A\rangle\rangle)$. A stabilizer state of deficit $a$ expands into $2^a$ states in $\mathcal M_n$ with $\ell_1$-norm $2^{a/2}$ (Lemma 4.2); any $d$-dimensional stabilizer code containing a state $|s\rangle$ of deficit $\le a$ admits an orthonormal basis of Pauli translates of $|s\rangle$, all of deficit $\le a$, so $\Lambda_{\mathcal M}(|v\rangle)^2\le 2^ad\||v\rangle\|^2$ on the code (Lemma 4.4); and each Pauli postselection $Q_g=(I-g)/2$ increases the deficit by at most $1$ (Lemma 4.3, after [DJJ+26, Lemma 3.4]). Inducting on the number of terms $t\le k$ simultaneously over all deficits $a\ge0$ using [[S2300]] changes the block-elimination recurrence from $D+2b$ to $D+4b$, yielding $b_t=D(4^{\lfloor t/r\rfloor+1}-1)/3$ and the stated bounds at $a=0$.

## Evidence

arXiv:2610.06819 Section 4 (Lemmas 4.2–4.6, Theorem 4.7, Corollary 4.9) and Appendix C.1; self-contained proof in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` Section 3 (Theorem 3.1).

## History

- 2026-10-22 created in round 31 by agent 01.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
