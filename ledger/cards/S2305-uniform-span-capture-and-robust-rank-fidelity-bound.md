---
id: S2305
aliases: [S2305]
kind: theorem
title: uniform stabilizer-span capture cap_k(phi) <= S(k) F_S(phi), resolution of the MT rank-fidelity conjecture, and Omega(n^2 / log n) approximate rank for magic-state powers
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0040, S2301]
assumes: []
concludes: []
related: [S2304, S1701, S1702, S1703, S0032, S0345]
proofs: [attacks/round31-argon/01-sinha-lovitz-mod3-lit.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by:
tags: [capture, fidelity, approximate-rank, magic-states, sinha-lovitz, round31]
lean:
statement_sha: 9161cdf8ef446520
---

## Statement

Let $\mathcal S(k)=2^{12\sqrt{k\log_2(2k)}}$ for $k\ge1$. (1) For every subspace $V\subseteq(\mathbb C^2)^{\otimes n}$ spanned by at most $k$ stabilizer states (orthogonal projector $P_V$) and every vector $|\phi\rangle$, $\|P_V|\phi\rangle\|^2\le\mathcal S(k)F_S(|\phi\rangle)$; equivalently $\mathrm{cap}_k(|\phi\rangle)\le\mathcal S(k)F_S(|\phi\rangle)$. (2) Every normalized state $|\phi\rangle$ with $\chi_\delta(|\phi\rangle)\le k$ ($0\le\delta<1$) satisfies $F_S(|\phi\rangle)\ge(1-\delta^2)/\mathcal S(k)$; in particular $\chi(|\psi\rangle)\le k\implies F_S(|\psi\rangle)\ge 2^{-12\sqrt{k\log_2(2k)}}\ge 2^{-k}/C$, resolving the Mehraban-Tahmasbi rank-fidelity conjecture. (3) For every fixed non-stabilizer one-qubit state $|\phi\rangle\in\mathbb C^2$ and every fixed $0\le\delta<1$, $\chi_\delta(|\phi\rangle^{\otimes n})=\Omega_{\phi,\delta}(n^2/\log n)$, and for normalized $|\phi_n\rangle,|v_n\rangle$ with $F_S(|\phi_n\rangle)\le q^n<p^n\le|\langle\phi_n,v_n\rangle|^2$ ($0<q<p<1$ fixed), $\chi(|v_n\rangle)=\Omega_{p,q}(n^2/\log n)$.

## Description

Sinha and Lovitz (`arXiv:2610.06819v1`, Theorem 6.1 and Corollaries 6.2, 6.4, 6.5, 6.6). (1) For $P_V|\phi\rangle\ne0$, the unit vector $|v\rangle=P_V|\phi\rangle/\|P_V|\phi\rangle\|\in V$ has $\chi(|v\rangle)\le k$, so $\xi(|v\rangle)\le\mathcal S(k)$ by [[S2301]], and $\|P_V|\phi\rangle\|^2=|\langle\phi,v\rangle|^2\le F_S(|\phi\rangle)\xi(|v\rangle)\le\mathcal S(k)F_S(|\phi\rangle)$. (2) If $\chi_\delta(|\phi\rangle)\le k$, some $k$-stabilizer span $V$ has $\|P_V|\phi\rangle\|^2\ge 1-\delta^2$. At $\delta=0$ this resolves and strengthens the quantitative conjecture $F_S(|\psi\rangle)\ge 2^{-k}/C$ of Mehraban and Tahmasbi (`arXiv:2410.24202`, STOC 2025). (3) Since $F_S(|\phi\rangle^{\otimes n})=F_S(|\phi\rangle)^n=\gamma^n$ with $\gamma\in(0,1)$ ([BBC+19, Prop. 1]), (2) gives $12\sqrt{k\log_2(2k)}\ge n\log_2(1/\gamma)+\log_2(1-\delta^2)$, generalizing Mehraban-Tahmasbi's $\tilde\Omega(n^2)$ bound for $|T\rangle^{\otimes n}$ (`arXiv:2305.10277`) to arbitrary non-stabilizer single-qubit states and improving Kalra-Sinha's $\Omega(n/\log n)$ bound in the exponentially small overlap regime (`arXiv:2503.04101`, Corollary 3) to $\Omega(n^2/\log n)$.

## Evidence

arXiv:2610.06819 Section 6 (Theorem 6.1, Corollaries 6.2–6.6); self-contained proof in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` Section 5 (Theorem 5.1).

## History

- 2026-10-22 created in round 31 by agent 01.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
