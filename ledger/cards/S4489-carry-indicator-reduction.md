---
id: S4489
aliases: [S4489]
kind: proposition
title: carry reduction - S_fs(3m) <= L(m) S_fs(m) with L(m) the rank of the carry-weight functions, max(Q(2m), S_fs(m)) <= L(m) <= 2^m; L(m) <= 2^o(m) Q(2m) would give c_fs = c_Q
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0004, S4480, S4483]
assumes: []
concludes: []
related: [S4481, S4484]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T08.md]
superseded_by:
tags: [full-support, reduction, carry, symmetric, round39]
lean:
statement_sha: 1801407e37b81bb0
---

## Statement

Let $x\in\mathbb F_2^{3m}$ be split in triples $(a_t,b_t,c_t)$, with carries $q_t=a_tb_t\oplus a_tc_t\oplus b_tc_t$, $q=(q_t)_{t\le m}$, and $\pi:\mathbb F_2^{3m}\to\mathbb F_2^m$ the map to the parities of the triples. Let $\mathcal R_m=\{q=0\}$, $R(m)=\mathrm{fs}(\mathbf 1_{\mathcal R_m})$, and $\mathcal L(m)=S_{\mathrm{fs}}(\mathrm{span}\{\mathbf 1[|q(x)|=j]:0\le j\le m\})$, with $S_{\mathrm{fs}}$, $S_{\mathrm{fs}}(n)$ as in S4480 and $Q(m)$ the full-support rank of $|0^m\rangle$. Then:

1. $\mathbf 1^{3m}_1=\mathbf 1_{\mathcal R_m}\cdot(\mathbf 1^m_1\circ\pi)$, so $\mathrm{fs}(D^{3m}_1)\le R(m)\,\mathrm{fs}(D^m_1)$.
2. $Q(2m)\le R(m)\le2^m$.
3. In the coordinates $u_t=a_t\oplus c_t$, $v_t=b_t\oplus c_t$, $c_t$, one has $q_t=u_tv_t\oplus c_t$, so $\mathcal R_m$ is the graph of the coordinatewise product $u\odot v$.
4. $S_{\mathrm{fs}}(3m)\le\mathcal L(m)\,S_{\mathrm{fs}}(m)$ and $\max(Q(2m),S_{\mathrm{fs}}(m))\le\mathcal L(m)\le2^m$.
5. If $\mathcal L(m)\le2^{o(m)}Q(2m)$ then $c_{\mathrm{fs}}=c_Q$, with the exponents of S4483.

## Description

By [[S4480]](1), $|x|=|\pi x|+2|q(x)|$, so a symmetric $f=\tilde g(|x|)$ is $\sum_j\mathbf 1[|q|=j]\,\tilde g(|\pi x|+2j)$. This is where the only loss sits when comparing symmetric functions with $Q$: the carries are paid through all $2^m$ characters of $q$.

Lower bounds: restrict to the flat where the first coordinate of each triple is 1, which sends $\mathbf 1_{\mathcal R_m}$ to $\delta_0$ on $2m$ variables; restrict to $\{u=v,c=0\}$, where $q=u$, which sends the carry functions onto $\mathrm{Sym}_m$. Item 5: divide $\log_2S_{\mathrm{fs}}(3m)\le\log_2\mathcal L(m)+\log_2S_{\mathrm{fs}}(m)$ by $m$.

Open: is $\mathcal L(m)\le2^{o(m)}Q(2m)$? A yes means no exponent gain from the peaks at all, also when $Q$ is far below $2^{n/2}$. The tensor decomposition of $\delta_0$ serves all sections $\mathbf 1[u\odot v=c]$ by a sign change of $(-1)^{u_tv_t}$, and a general decomposition has no such property. The section $c=0$ is the disjointness function.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 10.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T08.md`): Correct. All five items rechecked: identity 1, flat restrictions $a=1$ and $(u,u,0)$, $q_t=u_tv_t\oplus c_t$, $|x|=|\pi x|+2|q|$ with $|\pi x|+2j\le3m$, and $3c_{\mathrm{fs}}\le2c_Q+c_{\mathrm{fs}}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
