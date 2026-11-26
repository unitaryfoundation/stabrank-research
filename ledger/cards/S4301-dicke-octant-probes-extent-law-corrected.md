---
id: S4301
aliases: [S4301]
kind: theorem
title: octant product probes and the two-parameter law log2 xi(D^n_k) = Theta(min(k, n-k) log2(2n / min(k, n-k))) for (n,k) other than (2,1), with the true ranges
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0004, S0032, S0040, S0315, S0345]
assumes: []
concludes: []
related: [S2441, S2440, S4300, S1701, S1702, S2301, S2305]
proofs: [attacks/round31-argon/08-dicke-extent-subcube-projections.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round36-referee/referee-N122.md]
referees: [attacks/round36-referee/referee-N123.md]
superseded_by:
tags: [Dicke, extent, magic-states, product-probes, round36, successor]
lean:
statement_sha: 5cc3a0aaa8dfdc04
---

## Statement

Let $n\ge2$, $1\le k\le n-1$, $k_*=\min(k,n-k)$, $c=k_*/n\in(0,1/2]$ and $p_M=\frac{3-\sqrt3}{6}$.
(1) For every $p\in(0,1/2]$ and $\alpha\in\mathbb R$, the single-qubit state $|\phi_{p,\alpha}\rangle=\sqrt{1-p}\,|0\rangle+e^{i\alpha}\sqrt p\,|1\rangle$ satisfies $|\langle\phi_{p,\alpha}^{\otimes n}|D^n_k\rangle|^2=\binom nk p^k(1-p)^{n-k}$ independently of $\alpha$, while at $\alpha=\pi/4$ its stabilizer fidelity is $q_{\pi/4}(p)=F_S(|\phi_{p,\pi/4}\rangle)=\max\bigl(1-p,\,\frac12+\sqrt{p(1-p)/2}\bigr)$, and $q_{\pi/4}(p)\le\cos^2(\pi/8)$ if and only if $p\ge\sin^2(\pi/8)$.
(2) For every $p\in(0,1/2]$, $\xi(|D^n_k\rangle)\ge\binom nk p^{k_*}(1-p)^{n-k_*}/q_{\pi/4}(p)^n$. In particular, for every $(n,k)$: testing against the Bravyi-Kitaev magic state $|M\rangle=|\phi_{p_M,\pi/4}\rangle$ ($q_{\pi/4}(p_M)=1-p_M=\frac{3+\sqrt3}{6}$, $\frac{1-p_M}{p_M}=2+\sqrt3$) gives $\xi(|D^n_k\rangle)\ge\binom nk/(2+\sqrt3)^{k_*}$, and testing against $|H\rangle=|\phi_{\sin^2(\pi/8),0}\rangle$ gives $\xi(|D^n_k\rangle)\ge\binom nk/(3+2\sqrt2)^{k_*}$. If moreover $c\ge p_M$, then
$$\xi(|D^n_k\rangle)\ \ge\ \frac{\binom nk c^{k_*}(1-c)^{n-k_*}}{\bigl(\frac12+\sqrt{c(1-c)/2}\bigr)^n}\ \ge\ \frac{\cos^{-2n}(\pi/8)}{\sqrt{8nc(1-c)}}.$$
(3) Always $\xi(|D^n_k\rangle)\le\binom nk$, and every $(n,k)\ne(2,1)$ obeys $\log_2\xi(|D^n_k\rangle)=\Theta\bigl(k_*\log_2(2n/k_*)\bigr)$ with universal constants, whereas $\xi(|D^2_1\rangle)=1$. At the middle layer, $1/F_S(|D^n_{\lfloor n/2\rfloor}\rangle)=\Theta(n^{1/2})$ is polynomial whereas $\xi(|D^n_{\lfloor n/2\rfloor}\rangle)\ge\frac{1}{\sqrt{2n}}\cos^{-2n}(\pi/8)=\Omega(n^{-1/2}2^{0.2284n})$ is exponential.

## Description

Successor of S2441, refuted by `attacks/round36-referee/referee-N122.md`. Three clauses of the root were false.

- (1): $q_{\pi/4}(p)\le\cos^2(\pi/8)$ for all $p$. At $p=1/10$, $q=0.9>0.8536$. The route bounds only the second branch of the max.
- (2): the second term and its minorant for all $c$. The route has $p_M\le c$; the card dropped it. Below $p_M$, $q_{\pi/4}(c)=1-c$, not $\frac12+\sqrt{c(1-c)/2}$. At $n=10$, $k=1$ the term is $11.55$, while $\xi(W_{10})\le10$. The minorant also fails: $41.6>30$ at $n=30$, $k=1$.
- (3): the $\Theta$ law at $(2,1)$. $D^2_1$ is a stabilizer state, so $\log_2\xi=0$ while $k_*\log_2(2n/k_*)=2$. No universal lower constant exists there.

What changed: the three ranges above. The general-$p$ line opening (2) is added. It is the route's own step, Theorem 2.1 proof of (2), it holds for all $p$ because $q_{\pi/4}$ keeps its max, and it is the form S3424 and S3425 cite.

Proof. (1) and the general-$p$ line are the route: overlap is coherent on $\Lambda_k$, the six Pauli eigenstates give $q_{\pi/4}$, and $\xi(|v\rangle)\ge|\langle\phi|v\rangle|^2/F_S(|\phi\rangle)$ (Sinha-Lovitz Lemma 2.13) with $F_S(\phi^{\otimes n})=F_S(\phi)^n$ (BBC+19 Proposition 1; Sinha-Lovitz Proposition 6.3) after $X^{\otimes n}$. The $|H\rangle$ bound is route Section 2.1. The minorant uses $\binom n{k_*}c^{k_*}(1-c)^{n-k_*}\ge1/\sqrt{8nc(1-c)}$ and $q_{\pi/4}(c)\le\cos^2(\pi/8)$ for $c\ge p_M>\sin^2(\pi/8)$.

(3), repair by N122. The route applied the $\phi_c$ bound on $n/6<k_*$, below $p_M$. Split at $p_Mn$ instead. If $k_*\le p_Mn$, then $r=n/k_*\ge4.73$ and the $|M\rangle$ bound gives $\log_2\xi\ge k_*(\log_2r-1.9)\ge0.1\,k_*\log_2(2r)$. If $k_*\ge p_Mn$, then $\log_2\xi\ge0.2284n-\frac12\log_2(2n)$ and $k_*\log_2(2n/k_*)\le n$. Finitely many small $n\ge3$ remain, where $\xi>1$ by S0315.

Middle layer. $F_S\ge2^{1-n}\binom n{\lfloor n/2\rfloor}$ is S0345. The route proves only this direction, and S4300's upper bound exceeds 1 at $c=1/2$. Repair by N122: for a flat of codimension $t$, $|A\cap\Lambda_k|\le2^{-t}\sum_{y\in A^\perp}|K_k(|y|)|$ with $|K_k(w)|\le\binom nk/(n-1)$ for $1\le w\le n-1$. If $2^t\le n-1$ the fidelity term is at most $9\cdot2^{-t-n}\binom nk$; otherwise at most $2^{n-t}/\binom nk$. Both are $O(n^{-1/2})$.

`uses`: S2440 is dropped, compared with and never invoked. S0345 and S0032 are added by N122 and S0315 by its repair.

## Evidence

- `attacks/round31-argon/08-dicke-extent-subcube-projections.md`, Sections 2.1, 2.2 (Theorem 2.1).
- arXiv:2610.06819, Lemma 2.13, Proposition 6.3.
- `attacks/round36-referee/referee-N122.md`: table row, "Clauses that stand" and the notes on S2441 (counterexamples and both repairs).
- `scripts/r31_08_dicke_extent_check.py`, named by the root; N122 reports its line 66 uses $p=\max(c,p_M)$. Not re-run here.

## History

- 2026-10-31 created in round 36 by agent Y14 as the successor of S2441 (`attacks/round36-referee/Y14-report.md`).
- 2026-10-31 Successor of S2441 with the true ranges in (1), (2), (3); attacks/round36-referee/Y14-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N123.md`): Minor. Every clause checked, including the Krawtchouk middle-layer repair and the general-$p$ line. Slips: "if and only if" is one line beyond the route; $\xi$ is defined by no listed card. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
