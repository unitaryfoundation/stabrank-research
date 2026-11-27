---
id: S40192
aliases: [S40192]
kind: computation
title: the E(6) gadget under translate sharing - polar ranks 0,4,6,6,4,2,6, translate-sum costs 1,3,[3,4],[3,4],[3,4],2,[3,4], TS between 18 and 22, and TS of the t-th tensor power at least 7^t (m/14 - 1)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0030, S4532, S40024, S40191]
assumes: []
concludes: []
related: [S40025, S4542, S40021, S39601]
proofs: [attacks/round61-gain/08-referee-04.md]
referees: []
superseded_by:
tags: [full-support, W-state, gain, translates, gadget, delta-0, round61]
lean:
statement_sha: a6dda0d0eb0d70d1
---

## Statement

Let $\omega_1,\dots,\omega_7$ be the seven real phases of [[S4532]] on $\mathbb F_2^6$, and $D_6$ their decomposition of $\delta_0$. Let $V_t=D_6^{\otimes t}$ on $m=6t$ bits. With $S_j$ and $\mathrm{TS}$ as in [[S40024]]:
1. The polar matrices of $\omega_1,\dots,\omega_7$ have $\mathbb F_2$-ranks $0,4,6,6,4,2,6$. So $\omega_3,\omega_4,\omega_7$ are invertible and $\omega_1,\omega_2,\omega_5,\omega_6$ are $X_r$-eigenvectors.
2. $\mathrm{fs}(S_1)=1$, $\mathrm{fs}(S_6)=2$, $\mathrm{fs}(S_2)=3$, $\mathrm{fs}(S_5)\in[3,4]$, and $\mathrm{fs}(S_3)=\mathrm{fs}(S_4)=\mathrm{fs}(S_7)=\mathrm{fs}\big(\sum_{i=1}^6(-1)^{y_i}\big)\in[3,4]$.
3. $18\le\mathrm{TS}(D_6)\le22$.
4. $7^t\big(\frac m{14}-1\big)\le\mathrm{TS}(V_t)\le\frac{11}{21}\,m\,7^t$.

## Description

Proof (hand calculation; table in the report, §2.1).
- For a real phase $(-1)^q$, $q=\sum l_ix_i+\sum_{E}x_ix_k$, the matrix $M$ is the adjacency matrix of the graph $E$, $\varepsilon_i=(-1)^{l_i}$, and $S=\sum_i(-1)^{l_i}\chi_{N(i)}$.
- (1) Over $\mathbb F_2$, $\det M$ is the parity of the number of perfect matchings: 3 for $\omega_3$ ($34$ forced, $K_4$ on $0125$), 1 for $\omega_4$ and $\omega_7$, 2 for $\omega_2$. $\omega_5$ and $\omega_6$ have isolated vertices.
- (2) $\mathrm{fs}(S_j)$ equals the fs of the induced function on $\mathbb F_2^{\mathrm{rank}}$.
  - $S_6=2-s_1-s_2-2s_1s_2=(-1-2i)\,i^{y_1+y_2}+(-1+2i)\,i^{-y_1-y_2}$, and it has moduli 2 and 4.
  - $S_2=-2(-1)^{e_2(y_1,y_2,y_3)}-s_1s_2-s_4$. It takes the values $0,\pm2,\pm4$. A two-phase sum with a zero has $\beta/\alpha\in\mu_4$, so its nonzero moduli have ratio at most $\sqrt2$.
  - $S_5\simeq1+s_1s_2s_3+2(-1)^{e_2}+2s_4$, and on $y_4=0$ it is $6-2|y_{123}|$, with values $6,4,2,0$.
  - Invertible terms: $S_j=\sum_i\pm(-1)^{(Mx)_i}$, a translate of $\Sigma_6=6-2|y|$. Its Hadamard transform is $\propto W_6$, so $\mathrm{fs}\ge3$ ([[S0030]]); and $s_1+s_2+s_3=2(-1)^{e_2}+s_1s_2s_3$ gives $\mathrm{fs}\le4$.
- (3) Sum of (2).
- (4) Lower bound: [[S40191]](2) with $c=1$ (every $S_j$, $j\ge2$, has a column of multiplicity one with amplitude $\pm1$) and $p=\frac67$. Upper bound: $\mathrm{fs}(\sum_kS_{j_k})\le\sum_k\mathrm{fs}(S_{j_k})$ and $\sum_j\mathrm{fs}(S_j)\le22$, giving $t\,7^{t-1}\cdot22$.

Meaning.
- This answers the hand calculation left open in [[S40025]]. The best known point decomposition is not cheap under $\sum_iX_i$. At $m=6$ it certifies only $\mathrm{fs}(W_6)\le22$, against $8$ from S40021, with $\mathrm{TS}/|D|\ge18/7$.
- On its tensor powers translate sharing certifies $\mathrm{fs}(W_{6t})\le\frac{11}{21}m\,7^t$, about the pairing bound of [[S39601]](a), and never $m^{o(1)}7^t$.
- So no known decomposition witnesses TS$_{o(1)}$.
- Open, cosmetic: whether $\mathrm{fs}(\Sigma_6)$ and $\mathrm{fs}(S_5)$ are 3 or 4.

## Evidence

`attacks/round61-gain/08-referee-04.md` §2.1-§2.3, from the sealed $q_j$ of S4532.

## History

- 2026-11-23 created in round 61 by referee 08 (of line 04).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
