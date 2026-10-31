---
id: S4233
aliases: [S4233]
kind: theorem
title: robust transfer at fixed k: chi_delta(D^n_k) = Omega(n^beta) at delta = n^(-C) implies chi(T^m) = Omega~(m^beta / k^beta), with the T-count read as approximate
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0004, S0040]
assumes: [S0046]
concludes: [S0023]
related: [S0042, S0043, S0302, S0045]
proofs: [writeup/dicke/main.tex, attacks/round36-referee/referee-N75.md]
referees: [attacks/round36-referee/referee-N114.md]
superseded_by:
tags: [Dicke, transfer, T-state, successor, round36]
lean:
statement_sha: 8571cf214ac954f6
---

## Statement

Let $\tau_\epsilon(\psi)$ be the least $t$ such that some Clifford circuit with $t$ $T$ gates, on $n+\lambda$ qubits for an arbitrary $\lambda\ge0$, outputs $|\psi\rangle|0^\lambda\rangle$ to within $\epsilon$ in the Euclidean norm. Then, for $1\le k\le n$ and $0<\epsilon<1$, $\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))$, with no ancillas. For every $0<\delta'<1$ and every $m\ge\tau_{\delta'/2}(D^n_k)$,
$$\chi(T^{\otimes m})\ge\chi_{\delta'/2}(T^{\otimes m})\ge\chi_{\delta'}(D^n_k).$$
Hence, for fixed $k$ and constants $\beta,C>0$: if $\chi_{n^{-C}}(D^n_k)=\Omega(n^\beta)$, then $\chi(T^{\otimes m})=\tilde\Omega(m^\beta/k^\beta)$ with $m=\tilde\Theta(kn)$.

## Description

Corrected form of [[S0042]], which is Overclaimed in `attacks/round36-referee/referee-N75.md`. It is the pointer's Corollary `cor:beta2`.

What was wrong. S0042 sealed "$D^n_k$ has $T$-count $\tilde O(kn)$" and the conclusion $\tilde\Omega(m^\beta)$, with $k$ free. The proof fixes $k$ and gives $\tilde\Omega(m^\beta/k^\beta)$. At $k=n/2$ that is $m^{\beta/2}$, not $m^\beta$. The T-count is only $\epsilon$-approximate: as exact unitary synthesis the first clause fails, since $1/\sqrt3\notin\mathbb Q(\omega)$ and $W_3$ has no exact Clifford$+T$ preparation. No counterexample to S0042 is possible without an upper bound on $\chi(T^{\otimes m})$, so the verdict was Overclaimed, not Wrong.

What changed. $\tau_\epsilon$ is defined and is approximate, $k$ is fixed in the implication, and the factor $k^{-\beta}$ is kept. The unconditional inequality for every $k$ is sealed as the middle display, so a user with $k$ growing can read off its own exponent.

Proof. The count: Bartschi-Eidenbenz prepare $D^n_k$ with $O(kn)$ gates and no ancillas, of which $O(kn)$ are $R_y$ rotations, and Ross-Selinger synthesise each to error $\epsilon/O(kn)$ at $O(\log(kn/\epsilon))$ $T$ gates. The inequality: transfer principle `prop:transfer` with $\epsilon=\delta=\delta'/2$, which needs $\delta'<1$: triangle inequality, ancilla contraction, gate teleportation. Teleportation with an approximant needs averaging: the branches form an instrument, so some branch has error at most $\delta$ (N75). The implication: take $\delta'=n^{-C}$ and $m$ the upper bound on $\tau_{\delta'/2}(D^n_k)$, of order $kn\log(kn)$ for fixed $C$.

At $k=5$, $\beta=2+\epsilon$ this is [[S0046]] implies $\chi(T^{\otimes m})=\tilde\Omega(m^{2+\epsilon})$, which gives the exact form of [[S0023]], so the reduction fields of S0042 move here unchanged. The exact-rank transfer needing no robustness is [[S0302]].

## Evidence

- `writeup/dicke/main.tex`, section `sec:transfer`: `prop:transfer`, `prop:dickeTcount`, `cor:transferDicke`, `cor:beta2`. In the proof of `prop:transfer`, "non-increasing in $m$" should read "non-decreasing"; harmless.
- `attacks/round36-referee/referee-N75.md`, the note on S0042.

## History

- 2026-10-31 created in round 36 by agent Y7 as the corrected form of [[S0042]] (`attacks/round36-referee/Y7-report.md`).
- 2026-10-31 Corrected S0042: fixed $k$, approximate T-count, factor $k^{-\beta}$ kept; reduction fields moved here; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N114.md`): Correct. Pointer's Cor `cor:beta2`. Transfer rederived: triangle inequality, ancilla projection, instrument averaging over $2^m$ teleportation branches, padding for $m>\tau$. $\delta'<1$ is exactly the condition $\epsilon<1-\delt
