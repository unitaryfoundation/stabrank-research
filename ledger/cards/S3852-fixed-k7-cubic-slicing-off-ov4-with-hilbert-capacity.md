---
id: S3852
aliases: [S3852]
kind: theorem
title: Fixed k=7 cubic-in-M slicing off Ov4 and conditional bound M >> n^(7/3)/(log n)^(7/3)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2940, S3840, S4080]
assumes: []
concludes: []
related: [S2955, S2802, S2805, S0622, S0623, S0023, S3641, S3624]
proofs: [attacks/round35-repair/W2-D-note.md#sec-5]
referees: [attacks/round37-referee/referee-R01.md]
superseded_by:
tags: [dicke-k7, superquadratic-bound, conditional-bound, successor]
lean:
statement_sha: b4aaa8e80c96e874
---

## Statement

Take `S3840` with $k=7$, $e_{\mathrm{sh}}=0$, $\mu_0=3$, $\bar e=2$, so $T_*=a_N+17$. For every $E\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$,
$$\binom n7\le\Big(M+2\binom M3\Big)D_7(T_*)+h_E(7),$$
with $D_7(d)=\sum_{j\le7}\binom dj$. Consequently, if $h_E(7)\le(1-\delta)\binom n7$ for some $\delta>0$, then $M=\Omega_\delta\big(n^{7/3}/(\log n)^{7/3}\big)$.

## Description

Successor of clause 1 of S2955. R09 found that the sealed chain drops a log. Beyond that, the sealed $D_7(T)=\Theta(T^3)$ is no capacity: a $T$-subcube holds $\binom T7$ layer points, and $h_F(7)=\sum_{j\le7}\binom Tj$. The true capacity is $\Theta(T^7)$, so $M^3(\log n)^7\gtrsim_\delta n^7$, which gives the rate above. The rate $n^{7/3}/\log n$ of the root is not proved. The rate here is still superquadratic: if the hypothesis held for rank-attaining decompositions at all large $n$ with fixed $\delta$, then S0622 at $k=7$ with any $\epsilon<\frac13$ would follow, and S0023 by S0623. Nothing here shows that it holds. The whole set $\mathrm{Ov}_4\setminus U_{\le T_*}$ in $\mathbb F_2^n$ must be covered, not its in-layer part.

The proof no longer goes through the sealed S2802 (see the re-referee in W2-E): it is `S3840`(3) at $\mu_0=3$. Each realized 3-cell has at most $2$ parity fibres because the leader parity $\lambda_{l_1}-\lambda_{l_2}$ is constant on $\Omega_T^\circ$ (`S2401`), so $|\mathcal F|\le2\binom{|H_{\mathrm{deep}}|}3$.

## Evidence

`attacks/round35-repair/W2-D-note.md#sec-5`.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 1 of S2955.
- 2026-10-30 attacks/round36-referee/Z1-report.md: constant leader parity, now S4080(5).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R01.md`): Correct. S3840(3) at $\mu_0=3$, $\bar e=2$, $T_*=a_N+17$; S4080(5) fixes one coordinate of $W_T$, so $|\mathcal F|\le2\binom{|H_{\mathrm{deep}}|}3$. Rate arithmetic checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
