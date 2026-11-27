---
id: S4001
aliases: [S4001]
kind: theorem
title: Odd-k single-piece even-swap contraction on a coordinate subcube
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S2560, S4000]
assumes: []
concludes: []
related: [S3185, S2764, S2362, S3180]
proofs: [attacks/round35-repair/W2-K-note.md#sec-4, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-61]
referees: [attacks/round36-referee/referee-N99.md]
superseded_by:
tags: [Dicke, even-swap-contraction, odd-k, round35]
statement_sha: f51abc5b11dc385b
---

## Statement

Let $k \ge 3$ be odd, let $S$ be a finite set with $|S| = s_0 \ge k + 2$, and let $\mathbf{1}_{\Lambda_k^{s_0}} = \sum_{l \in I} c_l \phi_l$ on $\mathbb{F}_2^S$ with $I$ finite and $\phi_l = \tau_l\mathbf{1}_{W_l}$ as in [[S4000]](2). Let $l' \in I$, let $C \subseteq S$ lie in a single column class of $W_{l'}$ with $|C| \ge k+1$, and let $J \subseteq C$ with $|J| = k+1$. Then:

1. There is a signed Pauli $g = \varepsilon\, i^{\mathbf{1}_J \cdot u} X^{\mathbf{1}_J} Z^u$ with $g\phi_{l'} = \phi_{l'}$.
2. For each such $g$, $\mathbf{1}_{\Lambda_k^{s_0-k-1}} = \sum_{l \in I \setminus \{l'\}} c_l\, \mathcal{E}_{g,J}\phi_l$ on $\mathbb{F}_2^{S \setminus J}$, where each $\mathcal{E}_{g,J}\phi_l$ is $0$ or $\gamma_l\tilde\phi_l$ as in [[S4000]](2).
3. If $s_0 \ge 2k+1$, then $|I| \ge \chi(D^{s_0-k-1}_k) + 1$.

## Description

Part of the route theorem 6.1 that the sealed [[S3185]] tried to state, namely 6.1(1) and (2a). [[S3185]] is a different text: it claims $\langle 0_J|X^g|D^n_k\rangle = |0\rangle$ and $\mathcal{K}_{J,g}|D^n_k\rangle = |D^{n-k-1}_k\rangle - |0\rangle$, both false since $|J| = k+1 > k$ (referee R19), so the $g$ term is $0$ and the image is exactly the smaller Dicke layer. That is what the route has.

Changes from the route. (i) The route's last display reads $\chi(D^{s_0}_k) \ge \chi(D^{s_0-k-1}_k) + 1$; the decomposition is arbitrary, so the bound is for $|I|$, as in [[S3990]]. For an optimal decomposition containing such a piece, $|I| = \chi(D^{s_0}_k)$ and the route's display returns. (ii) Route 6.1(1) calls $g_l(a)$ "unique". It is unique only for full-support pieces: on a proper flat the stabilizer group holds pure-$Z$ elements, and $g$ can be multiplied by them. So the card says "there is" and "for each such $g$". (iii) $\gamma_l \in \{1, 1 \pm i, 2\}$ replaces the route's $\{1, \varpi, 2\}$, which depended on [[S2362]](1).

Proof. Since $C$ lies in one column class, $\mathrm{Even}(C) \subseteq \mathrm{dir}(W_{l'})$ ([[S2560]](1)), and $|J|$ is even because $k$ is odd, so $\mathbf{1}_J \in \mathrm{dir}(W_{l'})$. The $X$-parts of the stabilizer group of $\phi_{l'}$ are exactly $\mathrm{dir}(W_{l'})$, which gives $g$. Apply [[S4000]] to the identity. Clause 3: clause 2 writes $\mathbf{1}_{\Lambda_k^{s_0-k-1}}$, non-zero since $s_0-k-1 \ge k$, with at most $|I|-1$ stabilizer vectors.

Oddness of $k$ is used only for $|J|$ even. Every $l$ in $I$, full-support or not, is covered by [[S4000]](2); the finer description on full-support pieces is [[S4003]].

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 4.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 6.1(1),(2a).
- `attacks/round35-repair/referee-R19.md`, notes on S3185.

## History

- 2026-10-30 created in round 35 by agent W2-K, carding route Theorem 6.1(1),(2a) in place of S3185.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N99.md`): Correct. $\mathbf{1}_J \in \mathrm{Even}(C) \subseteq \mathrm{dir}(W_{l'})$ for $k$ odd, also on the zero class; a Hermitian Pauli has the printed form; [[S4000]] then gives (2), and $s_0 - k - 1 \ge k$ gives a non-zero target fo
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
