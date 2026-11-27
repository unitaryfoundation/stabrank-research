---
id: S36900
aliases: [S36900]
kind: lemma
title: Fourier-sparse UC with Lambda# = min(Lambda, Lambda*) - Lemma Q (S36820) and the polynomial dichotomy S36821(b) hold with 8 + log2 N + 12 sqrt(28 N log2(56 N)) in place of Lambda(N); the exponent range of S36823 is unchanged
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S2303, S35820, S36660, S36750, S36820, S36821]
assumes: []
concludes: []
related: [S36473, S36822, S36823, S36661]
proofs: [attacks/round55-beyond-linear/13-referee-11.md]
referees: [attacks/round56-milestone/10-referee-foundations.md]
superseded_by:
tags: [uncertainty-principle, random-restriction, Fourier, invariance, cleaning, G1, NORM-BASED, second-layer]
lean:
statement_sha: 37679b636bc51ccf
---

## Statement

Let $\Lambda(N)$ be as in S36660, $\Lambda^*(N)=8+\log_2N+12\sqrt{28N\log_2(56N)}$, and $\Lambda^\#(N)=\min(\Lambda(N),\Lambda^*(N))$ for $N\ge1$. (a) The Statement of S36820 remains true with $\Lambda^\#(N)$ in place of $\Lambda(N)$: if $f=\sum_{i=0}^rh_i$ on a flat $W$ of dimension $D$, each $h_i$ invariant under a subspace of $V_W$ of codimension $\le\tau$, and $f+\sum_{j=1}^Nc_jg_j=0$ on $W$ with $g_j=\psi_j\mathbf 1_{P_j}$, $P_j\subseteq W$ nonempty flats, $\psi_j$ stabilizer phase functions with $\dim\{v\in V_{P_j}:\psi_j(x+v)=\psi_j(x)\ \forall x\in P_j\}\le D-\tau-G$, and $G>\Lambda^\#(N)-4+\log_2(r+1)$, then $f=0$ on $W$. (b) In the setting and notation of S36821, if $p-1>k(k+1)(\Lambda^\#(K)+\log_2k)$, then (A) or (B) of S36821 holds.

## Description

Answers the round-55 coordinator's question whether the sharper UC bound of S36750 can be used in line 11. Proof of (a), NORM-BASED via S2303(2): as S36820 (random subspace $V_X$ of dimension $x=\tau+G-3-\lceil\log_2N\rceil$, which misses every radical with probability $\ge\frac34$ by Lemma R1(i)), but instead of capping each restricted radical at $O(\sqrt{\log N})$, bound $S=\sum_j2^{\rho_j}$, $\rho_j$ the radical dimension of the restricted form: by Lemma R1(ii), $\mathbb E[2^{\rho_j}\mathbf 1_{\rm missed}]\le1+\sum_{q\ge1}2^{q-1}\min(1,4\cdot2^{-\binom q2})<7$, so Markov gives a $V_X$ with every radical missed and $S<28N$; on each coset the aligned transform has support $\le(r+1)2^\tau$ and S2303(2) with $s<28N$ phases gives the contradiction. $\Lambda^*<\Lambda$ only for $N\ge10$, hence the minimum. (b): the proof of S36821(b) verbatim, which uses only that the function is increasing and $\ge8$.

Effect downstream: the descent inequality of S36823 holds with $\Lambda^\#$, which improves $m_0$ and the rate of S36821's corollary by a factor $2^{\Theta(\sqrt{\log K})}$ inside the square root, but the exponent range $\epsilon<\min(\frac17,\frac1{A+1})$ does not change, since both $\Lambda$ and $\Lambda^*$ are $N^{1/2+o(1)}$ and the optimisation constraints are strict. A polylogarithmic $\Lambda$ would give $\epsilon<\min(\frac13,\frac1{A+1})$, but $N^{1/2-o(1)}$ is forced by this method (inverse of S2303(2)).

## Evidence

`attacks/round55-beyond-linear/13-referee-11.md`, Section 1.5 (Lemma Q$^*$, Theorem P(b$^\#$), effect on S36823); Lemma R1 in `06-referee-01.md` §1.6, re-derived in `09-referee-UC.md` §1.2.

## History

- 2026-11-22 created in round 55 by referee 13 (of line 11).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round56-milestone/10-referee-foundations.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
