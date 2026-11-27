---
id: S2301
aliases: [S2301]
kind: theorem
title: Pauli block elimination and the subexponential stabilizer rank-extent bound xi(v) <= 2^(12 sqrt(k log2(2k))) ||v||^2
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2300]
assumes: []
concludes: []
related: [S1700, S1702, S1703, S1704, S1422, S0059]
proofs: [attacks/round31-argon/01-sinha-lovitz-mod3-lit.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by:
tags: [extent, block-elimination, rank-extent, sinha-lovitz, round31]
lean:
statement_sha: a3e4637022235b96
---

## Statement

(1) If a stabilizer code $\mathcal C$ of dimension at most $D$ contains at least $r$ stabilizer states in a $t$-term stabilizer decomposition of $|v\rangle$, and every vector with at most $t-r$ stabilizer summands obeys $\Lambda_S(|w\rangle)^2\le b\||w\rangle\|^2$, then $\Lambda_S(|v\rangle)^2\le(D+2b)\||v\rangle\|^2$. (2) For every $n\ge1$, every $k\ge2$, every integer $2\le r\le k$, and every $n$-qubit vector $|v\rangle$ with $\chi(|v\rangle)\le k$,
$$\xi(|v\rangle)=\Lambda_S(|v\rangle)^2\ \le\ (2k)^{4r}\bigl(2^{\lfloor k/r\rfloor+1}-1\bigr)\||v\rangle\|^2,$$
and $\xi(|v\rangle)\le(2^k-1)\||v\rangle\|^2$ for all $k\ge1$. (3) In particular, defining $\mathcal S(0)=0$ and $\mathcal S(k)=2^{12\sqrt{k\log_2(2k)}}$ for $k\ge1$, every $|v\rangle$ with $\chi(|v\rangle)\le k$ satisfies $\xi(|v\rangle)\le\mathcal S(k)\||v\rangle\|^2$.

## Description

Sinha and Lovitz (`arXiv:2610.06819v1`, Theorem 1.1, Lemma 3.4, Theorem 3.5, and Corollary 3.6). (1) Let $H$ be the canonical signed stabilizer group of $\mathcal C$, $P=\mathbb E_{g\in H}[g]$ the code projector, and $Q_g=(I-g)/2$. Every selected stabilizer state in $\mathcal C$ is annihilated by $Q_g$, while Pauli postselection sends each of the remaining $\le t-r$ states to $0$ or a scaled stabilizer state, so $\Lambda_S(Q_g|v\rangle)\le\sqrt b\|Q_g|v\rangle\|$. Since $|v\rangle=P|v\rangle+2\mathbb E_{g\in H}[Q_g|v\rangle]$ and $\mathbb E_g\|Q_g|v\rangle\|^2=\frac12\|(I-P)|v\rangle\|^2$, combining [[S2300]] (1) on $P|v\rangle\in\mathcal C$ with Jensen's inequality and Cauchy-Schwarz gives $\Lambda_S(|v\rangle)\le\sqrt D\|P|v\rangle\|+\sqrt{2b}\|(I-P)|v\rangle\|\le\sqrt{D+2b}\||v\rangle\|$. (2) Induct on $t\le k$ using the clustering dichotomy [[S2300]] (3) and the recurrence $b_t=D+2b_{t-r}$, $b_t=D(2^{\lfloor t/r\rfloor+1}-1)$ with $D=(2k)^{4r}$; single-state elimination ($r=1,D=1$) gives $2^k-1$. (3) With $L=\log_2(2k)$, use $2^k-1$ for $k\le 8L$ and $r=\lceil\sqrt{k/(2L)}\rceil$ for $k>8L$. Improves Kalra-Sinha's $2^{O(k\log(k+1))}$ and Dutt's $2^{O(k)}$, and implies via [[S1700]] that every $0/1$ function $f$ of rank $k$ has measure-weighted mass $L_\mu(f)\le\sqrt{\delta(f)}2^{6\sqrt{k\log_2(2k)}}$.

## Evidence

arXiv:2610.06819 Section 3.2 (Lemma 3.4, Theorem 3.5, Corollary 3.6) and Appendix C.1; self-contained proof in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` Section 2 (Lemma 2.1, Theorem 2.2).

## History

- 2026-10-22 created in round 31 by agent 01.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
