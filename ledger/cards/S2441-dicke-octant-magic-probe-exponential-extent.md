---
id: S2441
aliases: [S2441]
kind: theorem
title: octant magic-state probes and exact two-parameter asymptotic law log2 xi(D^n_k) = Theta(min(k, n-k) log2(2n / min(k, n-k))) for Dicke stabilizer extent
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0040, S2440]
assumes: []
concludes: []
related: [S1701, S1702, S2301, S2305]
proofs: [attacks/round31-argon/08-dicke-extent-subcube-projections.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: []
superseded_by: S4301
tags: [Dicke, extent, magic-states, product-probes, round31]
lean:
statement_sha: b96538c3f12363ae
---

## Statement

Let $n\ge2$, $1\le k\le n-1$, $k_*=\min(k,n-k)$, and $c=k_*/n\in(0,1/2]$.
(1) For every $p\in(0,1/2]$ and $\alpha\in\mathbb R$, the single-qubit state $|\phi_{p,\alpha}\rangle=\sqrt{1-p}\,|0\rangle+e^{i\alpha}\sqrt p\,|1\rangle$ satisfies $|\langle\phi_{p,\alpha}^{\otimes n}|D^n_k\rangle|^2=\binom nk p^k(1-p)^{n-k}$ independently of $\alpha$, while at $\alpha=\pi/4$ its stabilizer fidelity is $q_{\pi/4}(p)=F_S(|\phi_{p,\pi/4}\rangle)=\max\bigl(1-p,\,\frac12+\sqrt{p(1-p)/2}\bigr)\le\cos^2(\pi/8)<1$.
(2) Testing $|D^n_k\rangle$ against the Bravyi-Kitaev magic state $|M\rangle=|\phi_{p_M,\pi/4}\rangle$ ($p_M=\frac{3-\sqrt3}{6}$, $q_{\pi/4}(p_M)=1-p_M=\frac{3+\sqrt3}{6}$, $\frac{1-p_M}{p_M}=2+\sqrt3$) and against $|\phi_{c,\pi/4}\rangle$ yields the unconditional stabilizer-extent lower bounds
$$\xi(|D^n_k\rangle)\ \ge\ \max\left(\frac{\binom nk}{(2+\sqrt3)^{k_*}},\ \frac{\binom nk c^{k_*}(1-c)^{n-k_*}}{\bigl(\frac12+\sqrt{c(1-c)/2}\bigr)^n}\right)\ \ge\ \max\left(\frac{\binom nk}{(2+\sqrt3)^{k_*}},\ \frac{\cos^{-2n}(\pi/8)}{\sqrt{8nc(1-c)}}\right),$$
and testing against $|H\rangle=|\phi_{\sin^2(\pi/8),0}\rangle$ yields $\xi(|D^n_k\rangle)\ge\binom nk/(3+2\sqrt2)^{k_*}$.
(3) Combined with the computational-basis upper bound $\xi(|D^n_k\rangle)\le\binom nk$, every $1\le k\le n-1$ obeys $\log_2\xi(|D^n_k\rangle)=\Theta\bigl(k_*\log_2(2n/k_*)\bigr)$. In particular, at the middle layer $k=\lfloor n/2\rfloor$, $1/F_S(|D^n_{\lfloor n/2\rfloor}\rangle)=\Theta(n^{1/2})$ is polynomial whereas $\xi(|D^n_{\lfloor n/2\rfloor}\rangle)\ge\frac{1}{\sqrt{2n}}\cos^{-2n}(\pi/8)=\Omega(n^{-1/2}2^{0.2284n})$ is exponential.

## Description

Determines $\log_2\xi(|D^n_k\rangle)$ up to universal constant factors across the entire two-parameter family $(n,k)$. While $1/F_S(|D^n_k\rangle)$ and real-amplitude product probes $|\phi_{p,0}\rangle^{\otimes n}$ give $\xi(|D^n_k\rangle)\ge\binom nk/(3+2\sqrt2)^{k_*}$ and degenerate to $\Theta(n^{1/2})$ at the balanced layer $k=\lfloor n/2\rfloor$, introducing the octant phase $\alpha=\pi/4$ leaves the Dicke overlap $|\langle\phi_{p,\alpha}^{\otimes n}|D^n_k\rangle|^2=\binom nk p^k(1-p)^{n-k}$ invariant (since $|x|=k$ is constant on $\Lambda_k$, so $e^{-i\alpha k}$ factors out as a global phase) while lowering the 1-qubit stabilizer fidelity to $q_{\pi/4}(p)=\max(1-p,\frac12+\sqrt{p(1-p)/2})$. By Bravyi et al. (`arXiv:1808.00128`, Proposition 1) and the dual overlap inequality $\xi(|v\rangle)\ge|\langle\phi|v\rangle|^2/F_S(|\phi\rangle)$, setting $p=p_M=\frac{3-\sqrt3}{6}$ cancels $(1-p_M)^n$ identically and improves the base $(3+2\sqrt2)^{k_*}\approx 5.828^{k_*}$ to $(2+\sqrt3)^{k_*}\approx 3.732^{k_*}$, while setting $p=c=k_*/n\in[p_M,1/2]$ (which at $c=1/2$ is $|T\rangle^{\otimes n}$) proves $\xi(|D^n_{\lfloor n/2\rfloor}\rangle)\ge 2^{-n}\binom{n}{\lfloor n/2\rfloor}\cos^{-2n}(\pi/8)$.

## Evidence

`attacks/round31-argon/08-dicke-extent-subcube-projections.md` Section 2 (Theorem 2.1); arXiv:2610.06819 Lemma 2.13 and Proposition 6.3; verified numerically in `scripts/r31_08_dicke_extent_check.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N122.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 08.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Wrong. (1): $p=1/10$ has $q=0.9>\cos^2(\pi/8)$. (2) drops the route's $c\ge p_M$: $n=10,k=1$ claims $\xi\ge11.55$, yet $\xi\le10$. (3) fails at $n=2,k=1$. |
- 2026-10-31 (1) fails at $p=1/10$, (2) at $n=10$, $k=1$, (3) at $(n,k)=(2,1)$ (attacks/round36-referee/referee-N122.md); what stands is S4301, see attacks/round36-referee/Y14-report.md.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
