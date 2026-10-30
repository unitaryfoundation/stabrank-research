---
id: S2244
aliases: [S2244]
kind: theorem
title: "Unconditional Repair of S2148 and S2150 via Pair-Web Slicing at mu_0 = 2"
status: deprecated
priority: normal
date: 2026-10-14
round: 30
uses: [S0052, S0425, S2240, S2243]
assumes: []
concludes: []
related: [S3832, S4064]
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: S4064
tags: [pair-web-slicing, unconditional-repair, S2148-repair, S2150-repair, layer-5]
lean:
statement_sha: cd7b127db0bc70ff
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, fix $e_{\mathrm{sh}} = 2$, and set
$$T_* := a_N + \left\lceil \frac{7k}{2}\right\rceil \qquad\big(a_N = \lceil\log_2 N_{\mathrm{active}}\rceil \le \lceil\log_2(M + \tbinom{M}{2})\rceil\big),$$
$$U_{\le T_*} := \bigcup_{l\in[M]:\dim A_l\le T_*} A_l, \qquad H_{\mathrm{deep}} := \{l\in[M] : \dim A_l > T_*,\; v_\varpi(c_l) \le -3\}.$$
Then for **every** subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ covering the deep 3-overlap outside $U_{\le T_*}$, i.e., $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} \subseteq E_{\mathrm{ov}}$, we have unconditionally:
$$\binom{n}{k} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2}\right) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n).$$
Consequently, at $k=5$, $D_5(T_*) = O(\log^5 M)$. If `S2149` holds at $\mu_0=2$ (with $E_{\mathrm{low}}$ replaced by $U_{\le T_*}$: whenever $M \le n^{2+\epsilon}$ for some $\epsilon \in (0, 1/2)$, $\operatorname{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}$ is covered by $E_{\mathrm{ov}}$ with $h_{E_{\mathrm{ov}}}(5) \le \frac{1}{2}\binom{n}{5}$), then
$$\binom{n}{5} \le O(n^{4+2\epsilon}\log^5 n) + \frac{1}{2}\binom{n}{5} + O(n^4) < \binom{n}{5}$$
for all large $n$, unconditionally proving $M > n^{2+\epsilon}$ (`S0622` and `S0001` at $k=5$).

## Description

Supersedes `S2148` and unconditionally repairs `S2150` by applying `S0052` (with $\mu_R = 4$) to the high-dimensional pieces of the pair-replaced web $\widetilde{G}_H$ from `S2243` and absorbing low-dimensional pairwise intersections ($\dim(A_{l_1}\cap A_{l_2})\le T_*$) into $U_{\le T_*}^{\mathrm{pair}}$ at cost $\le \binom{|H_{\mathrm{deep}}|}{2}D_k(T_*)$. Full proof in `attacks/round30-structure/29-referee-24-layer-protrusion.md`, Theorem 2.5.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X4.md`): Gap. $a_N$ is $M$-based; S0052 needs $\lceil\log_2\binom nk\rceil$. Main display unproved for a window of $M$ below $n^{k/2}$. The $k=5$ conditional stands after a repair. |
- 2026-10-30 attacks/round35-repair/W3-D-report.md: Gap (X4): $M$-based $a_N$ is below the S0052 threshold in a window. Display at layer-size threshold is S3832; cover below it and the $k=5$ conditional are S4064.
