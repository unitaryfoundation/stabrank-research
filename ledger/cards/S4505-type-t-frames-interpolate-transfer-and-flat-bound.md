---
id: S4505
aliases: [S4505]
kind: theorem
title: Type-t Lagrangian frames interpolate S2322 and S4394(A) - a decomposition of D^n_k pays 2 + 2^(t - d_l) per term for t - log2 C(n,k) bits
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S2321, S2322, S3421, S4391, S0004]
assumes: []
concludes: []
related: [S4394, S4283, S4506]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T12.md]
superseded_by:
tags: [full-support, frames, trade-off, uncertainty-principle, round39]
lean:
statement_sha: 5ea6781560e79e53
---

## Statement

Let $D^n_k=\sum_{l\le M}c_ls_l$ with stabilizer states $s_l$ of support dimension $d_l$, let $0\le t\le n$, and put $s=\lfloor\sum_{l\le M}(2+2^{t-d_l})\rfloor$. Then $\mathcal B_{\mathrm{DP}}(s)\ge2^t/\binom nk$ and hence $4\sqrt{s\log_2(2s)}\ge t-\log_2\binom nk$, with $\mathcal B_{\mathrm{DP}}$ as in S3421.

## Description

A two-parameter trade-off. For $E\le\mathbb F_2^n$ of dimension $n-t$ and $B\in\mathrm{Sym}_n$ the group $\mathcal L_{E,B}=\{[a,b]:a\in E,\ b+Ba\in E^\perp\}$ is a Lagrangian meeting $\mathcal Z_n$ in $2^t$ elements. In the eigenbasis of $\mathcal L_{E,B}$ a stabilizer state with group $S$ is a combination of $|S\cap\mathcal L_{E,B}|$ full-support phases. For uniform $E,B$ and support dimension $d=n-t_0$ of $s$,
$$\mathbb E|S\cap\mathcal L_{E,B}|=1+(2^{t_0}-1)\frac{2^t-1}{2^n-1}+(2^n-2^{t_0})\frac{1-2^{t-n}}{2^n-1}\le2+2^{t-d}.$$
Each eigenstate lives on one coset of $E$ with modulus $2^{(t-n)/2}$. A coset meeting $\Lambda_k$ gives, by Parseval on it, an amplitude of squared modulus at least $2^{t-n}$, so the peak-to-average of $\mathbf 1_{\Lambda_k}$ in this frame is at least $2^t/\binom nk$. Apply S3421(2) and S4391.

$t=0$ is the count of S2322. If all $d_l\ge t$ the cost is at most $3M$, which is S4394(A) up to the factor $3$. The content is that low-dimensional terms are allowed at the price $2^{t-d_l}$. With $W_t=\sum_{d_l<t}2^{t-d_l}$: $(t-\log_2\binom nk)^2\le16s'\log_2(2s')$ for $s'=\lfloor3M+W_t\rfloor$, so a decomposition with far fewer than $t^2/\log n$ terms carries weight $W_t$ of that order at every scale $t\gg k\log n$. The price is exact for $|0^n\rangle$, which costs $2^t$ in every frame of type $t$.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 5 (Lemma 5.1, Theorem 5.2, Corollary 5.3).

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T12.md`): Correct. Lagrangian, count over $S(s)$, bound $2+2^{t-d}$, integrality to $\lfloor\Sigma\rfloor$, (5.1), Lemma 5.1, S3421(2), S4391 all rederived; hand count at $n=2$, $k=1$, $t=1$ gives $5/3$ both ways. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
