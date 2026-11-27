---
id: S4196
aliases: [S4196]
kind: theorem
title: cell-closure layer bound with the exponent at mu = 4 corrected to 5, forcing deep multiplicity >= k/(2+eps)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S0100, S0620, S1620, S2100, S4240]
assumes: []
concludes: []
related: [S2104, S1724, S1921, S1922, S1925, S1926, S1927, S0045, S2105, S2106, S2144, S2145, S2260, S2263]
proofs: [attacks/round30-structure/22-cell-closure.md, attacks/round36-referee/referee-N41.md, attacks/round36-referee/Y3-note.md#n3]
referees: [attacks/round36-referee/referee-N43.md]
superseded_by:
tags: [Dicke, layer, multiplicity, cells, lower-bound, general-k, round36]
lean:
statement_sha: 6f375231bbc3b9cf
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ on $n\ge k\ge2$ qubits ($b_l\in\mathbb Q(i)$, unit-entry stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$, not necessarily independent), let $W=\{l:v_\varpi(b_l)<0\}$, let $\mu\ge0$ be an integer, and let $H_\mu=\{x\in\mathbb F_2^n:\#\{l\in W:x\in A_l\}>\mu\}$. Put $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $e_*(0)=e_*(1)=0$, $e_*(2)=2$, $e_*(3)=3$, $e_*(4)=5$, and $e_*(\mu)=s(\mu)$ for $\mu\ge5$. Then
$$\Big(\frac{n-k+1}{k\,(\log_2n+\frac{e_*(\mu)+5}2)}\Big)^k\ \le\ \frac{\binom nk}{D_k\big(a_N-1+\lceil\frac k2(e_*(\mu)+3)\rceil\big)}\ \le\ M+|H_\mu|+\mu\sum_{j=1}^\mu\binom{|W|}j\ \le\ M+|H_\mu|+\mu\sum_{j=1}^\mu\binom Mj .$$
Consequently, if $k\ge3$, $0<\epsilon<k-2$, $M\le n^{2+\epsilon}$ and $|H_\mu|\le\frac12\big(\frac{n-k+1}{k(\log_2n+(e_*(\mu)+5)/2)}\big)^k$, then
$$\mu\ \ge\ \frac{k}{2+\epsilon}-o(1)\qquad(n\to\infty).$$
In particular, at $k=5$, for every $0<\epsilon<1/2$ and all large $n$, every decomposition of $\mathbf 1_{\Lambda_5}$ with $M\le n^{2+\epsilon}$ terms has at least $\frac12\big(\frac{n-4}{5(\log_2n+7/2)}\big)^5$ points lying in at least $3$ deep pieces.

## Description

Corrected form of [[S2104]], which referee N41 found Overclaimed at $\mu=4$. There $\bar e(4)=4$ comes from route 22 Corollary 1.7, where "non-flat implies $|T|\le\mu-1$" uses the true multiplicity. Here $\mu$ is a cutoff, so a cell with $|T|=4$ can be non-flat, punctured by points of $H_4$, and then only $s(4)=5$ is available. No counterexample to the sealed inequality is known; this is the proved form. The only change is $e_*(4)=5$ in place of $\bar e(4)=4$, so at $\mu=4$ the display has $\log_2n+5$ and $D_k(a_N-1+4k)$. Every other $\mu$ is as in S2104. The sealed form at $\mu=4$ also holds when no realised non-flat $|T|=4$ cell of $W$ has $\epsilon_T(V)=5$, for instance if $H_4=\emptyset$.

Proof. As in S2104: [[S2102]](b), first sentence, gives a stabilizer-spanned $V'\ni\mathbf 1_{\Lambda_k}$ with $\dim V'\le M+|H_\mu|+\mu\sum_{j\le\mu}\binom{|W|}j$ and $e^{\min}(V',\mathbf 1_{\Lambda_k})\le e_\mu(\mathrm{span}W,W)$. Then $e_\mu\le e_*(\mu)$: $\epsilon_T\le s(\rho_T)\le s(\mu)$ and $a_{\max}(V_T)\le s(\rho_T)$ on $|T|\le\mu$, with $s(2)=2$, $s(3)\le3$, $s(4)=5$ ([[S2100]](ii)), and $s$ monotone. Then [[S0620]] with [[S1620]]'s arithmetic. The Consequence and the case $k=5$ ($\mu=2$) are route 22 Corollary 4.2 unchanged. Only the first sentence of S2102(b) is used, not its last display, which at $\mu=4$ has the same defect; see `attacks/round36-referee/Y3-note.md`, N3.

[[S0004]] was listed on S2104 and never invoked.

## Evidence

- `attacks/round30-structure/22-cell-closure.md`, Theorem 4.1, Corollary 4.2.
- `attacks/round36-referee/referee-N41.md`, S2104 and the flag on S2102.
- `attacks/round36-referee/Y3-note.md`, N3.

## History

- 2026-10-30 created in round 36 by agent Y3 as the corrected form of S2104.
- 2026-10-30 Created by Y3 as the corrected form of S2104. attacks/round36-referee/Y3-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N43.md`): Minor. Inequality chain, arithmetic, Consequence and $k=5$ all check. Two repaired slips: $e^{\min}\le e$ needs S0101, unlisted; monotonicity of $s$ is not in sealed S2100. |
- 2026-10-31 Uses the first sentence of (b) only, kept in S4240; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
