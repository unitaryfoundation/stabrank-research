---
id: S2110
aliases: [S2110]
kind: theorem
title: cell-closure pipeline - polynomial truncated cell count under S1908 gives S0023, division lemma DL(P) trades cell depth for P(n)^j mu N, and S1906 forces r-free tower multiplicity >= m
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0004, S0100, S0101, S0620, S0623, S0710, S0741, S0820, S0821, S0986, S1620, S1720, S1902, S2100, S2101, S2103, S4240]
related: [S0023, S0622, S0828, S0831, S1726, S1906, S1907, S1908, S2260, S2261, S2262, S2263]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md, attacks/round36-referee/referee-N48.md]
superseded_by:
tags: [cells, multiplicity, enlargement, division, tower, Dicke, round30]
statement_sha: 2f74b4378b20042b
---

## Statement

(a) Assume [[S1908]] holds, and suppose there are $C\ge1$ and $k\ge3$ such that for all large $n$, some rank-attaining decomposition $B$ of $\mathbf 1_{\Lambda_k}$ ($M=\chi(D^n_k)$, deep web $W$) has a cutoff $\mu\in[1,M]$ with $\mu N_{\le\mu}(W)+|H_\mu(W)|\le(nM)^C$ (resp. $\le M^C$). If $k>3C$ (resp. $k>2C$), then $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $0<\epsilon<\frac kC-3$ (resp. $0<\epsilon<\frac kC-2$) and large $n$, hence [[S0622]] and [[S0023]].
(b) Assume $\mathrm{DL}(P)$ as in [[S0986]] (equivalently $\mathrm{HL}(P_0)$ with $P(n)=P_0(n)+3\lfloor n/2\rfloor+4$ by [[S1720]]). For any stabilizer basis $B$ of $V$ with $N=|\mathcal I(B)|$, $e=r(V,V^{\rm cell})$, and $0\le j\le e$, every $t\in L_V$ satisfies $\chi_R(\varpi^{e-j}t)\le P(n)^j\dim V^{\rm cell}\le P(n)^j\mu N$.
(c) Assume [[S1906]] with constant $c>0$, and let $t_{m,r}=\bigotimes_{j\le m}\mathbf 1_{\{q_j=1\}}$ on $n=2rm$ qubits ($r\ge2$). For any family $B$ of $|B|\le K$ stabilizer states of multiplicity $\mu$ with $t_{m,r}\in\mathrm{span}B$ and $e=\min(2\mu,s_{\mathbb R}(\mu),\bar e(\mu))\le2m$,
$$(cr)^{m-\lfloor e/2\rfloor}\ \le\ \chi_R(\varpi^et_{m,r})\ \le\ (\mu+1)(2K+2)^\mu\qquad(\text{independent of }r\text{ and }n);$$
hence for fixed $m,K$ and all sufficiently large $r$, $\mu\ge m$ (and $\mu\ge4,6,7$ at $m=2,3,4$), and if [[S1908]] holds then $\mu\ge2^{m-1}+1$ whenever $r>c^{-1}\mu(K+1)^\mu$.

## Description

(a) combines [[S2102]](b) at $e=e_\mu(\mathrm{span}W,W)\le2\lceil\log_2\mu\rceil\le2k\log_2n+2$ with [[S0620]] and [[S1620]]: $\dim V'\le M+\mu N_{\le\mu}(W)+|H_\mu(W)|$ against $\dim V'\ge c_k(n/\log_2n)^k$, then [[S0623]]. (b) applies [[S0986]](ii) to $V^{\rm cell}$, showing that cell closure first kills chain depth (reducing $a_{\max}(V)=\Theta(M)$ on sign chains to $e\le2\lceil\log_2\mu\rceil$) so that $\mathrm{DL}(P)$ needs at most $2\lceil\log_2\mu\rceil$ divisions instead of $\Theta(M)$. (c) exploits the $n$-freeness of [[S2102]], [[S2103]] and [[S1902]]: unlike [[S1723]](b), whose $(2n+5)^\mu=(4rm+5)^\mu$ factor grows with the half-rank $r$, the cell-closure dimension depends only on $K$ and $\mu$, forcing $\lfloor e/2\rfloor\ge m$ once $r$ exceeds a function of $(K,\mu)$ alone.

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 3.3 (Proposition 3.3) and Section 4.3 (Theorem 4.5(2),(3)).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): end-to-end cell-closure pipeline and tower multiplicity bounds verified; sharpened in S2263(2) to mu >= 7 at m=3 and mu >= 8 at m=4. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N48.md`): Minor. (a) wrongly says S1908 bounds $e_\mu$; repaired by $V_W^{\rm cell}\subseteq V_+$. (c) branch $e=2\mu$ needs a sharper count; repaired. (b) correct, "equivalently" is loose. |
- 2026-10-31 (a) uses the dimension display, (c) uses $\bar e(\mu)$ at true multiplicity, the clean case of S4240; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
