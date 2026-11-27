---
id: S4475
aliases: [S4475]
kind: theorem
title: Warning flat - a real family spanning the point indicator with group rank n/2 plus e has size at least 2 to the K, K about (r/2e)^(1/(e-1))
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S0424, S1481, S2303, S4283]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T06.md]
superseded_by:
tags: [round39, full-support, chevalley-warning, parity, partial-result, subclass]
lean:
statement_sha: 2b4aba762fc7350a
---

## Statement

Let $q_1,\dots,q_s:\mathbb F_2^n\to\mathbb F_2$ have degree at most 2, and let $r$ be the dimension of the $\mathbb F_2$-span of $q_2+q_1,\dots,q_s+q_1$ in the functions modulo constants. If the point indicator $\delta_0$ is a $\mathbb C$-combination of the $(-1)^{q_l}$, then $r\ge\lceil n/2\rceil$, and with $e=r-\lceil n/2\rceil$: if $e\le1$ then $s\ge2^{\lceil n/2\rceil}$, and if $e\ge2$ then $s\ge2^K$ with $K=\lfloor(r/2e)^{1/(e-1)}\rfloor$.

## Description

Normalise $q_1=0$ and $q_l(0)=0$ by dividing by the first phase and rescaling; then $r$ is the rank of the $q_l$. Let $\Phi:\mathbb F_2^n\to\mathbb F_2^r$ be a basis of the span and $\pi(y)=\#\Phi^{-1}(y)$ mod 2. Parity of the degree gives $\deg\pi\le e$ (Warning), and $\pi(0)=1$ as $\Phi^{-1}(0)=\{0\}$. On a subspace $E$ on which $\pi\equiv1$, every point is in the image, so the sparse extension $F'$ of the decomposition restricts to the point indicator of $E$, which has full Fourier support. So $s\ge2^{\dim E}$. A subspace in the zero set of $\pi+1$ is built by Chevalley-Warning on the iterated derivatives (Lemma 4.3 of the note).

Tight at $e=0$ on the tower. For bounded $e$ this is $2^{\Omega_e(n^{1/(e-1)})}$, and for $e-1\le c\log_2n/\log_2\log_2n$, $c<1$, it is superpolynomial. The same holds for $\mu_4$ phases after restricting to the common kernel of the diagonals, and for $\mathbf 1_{\Lambda_k}$ after pinning $k$ coordinates to 1 (note, Corollary 4.5). It is empty once $e$ is of order $\log n$. It is not an uncertainty argument: it uses no norm. On the spread family, $n=4$, $r=4$, $e=2$, $K=1$: $s\ge2$, weak.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 4, Lemma 4.1, Theorem 4.2, Lemma 4.3, Corollaries 4.4, 4.5.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T06.md`): Correct. Fibre parity degree bound, flat in odd fibres, Chevalley-Warning extension and both cases of the constant rechecked; normalisation preserves $r$; spread example recomputed; merged or zero-coefficient phases harmless. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
