---
id: S1724
aliases: [S1724]
kind: proposition
title: a decomposition of the layer indicator into M stabilizer states of multiplicity mu has M+1 at least c_k^(1/mu) (n/log n)^(k/mu)/(2n+5)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S0060, S0820, S0821, S1722]
related: [S0054, S0621, S0740, S0023, S1723, S0620]
proofs: [attacks/round30-structure/06-log-enlargement.md]
referees: [attacks/round30-structure/14-referee-06.md]
superseded_by:
tags: [layer, multiplicity, integral-rank, shadow, round30]
statement_sha: 7986ee6d721e42b5
---

## Statement

There are constants $c_k>0$ such that for every $n\ge2$, every decomposition $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ ($b_l\in\mathbb Q(i)$, stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$ on $n$ qubits) in which every point lies in at most $\mu$ of the $A_l$ satisfies
$$\big((2n+5)(M+1)\big)^{\mu}\ \ge\ c_k\Big(\frac n{\log_2n}\Big)^{k}.$$
In particular $M\le n^{2+\epsilon}$ forces $\mu\ge k/(3+\epsilon)-o(1)$ as $n\to\infty$.

## Description

$\mathbf 1_{\Lambda_k}\in L_V$ for $V$ the span of the pieces, so [[S1722]] gives $\chi_R(\mathbf 1_{\Lambda_k})\le(4\lfloor n/2\rfloor+5)^\mu(M+1)^\mu$, while $\chi_R\ge\rho_2$ ([[S0821]](ii)) and $\rho_2(\mathbf 1_{\Lambda_k})\ge c_k(n/\log_2n)^k$ ([[S0060]]). A counting form of the fact that cheap layer decompositions must be highly overlapping. It is weak for the goal [[S0023]] at fixed $k$ (it bounds $M$ only through $\mu<k/3$), but it shows the low-multiplicity regime cannot contain cheap decompositions for large $k$; compare the deep-point statements [[S0054]], [[S0621]] and the low-count bound [[S0740]].

## Evidence

`attacks/round30-structure/06-log-enlargement.md` Corollary D2.

## History

- 2026-10-10 created in round 30 by route 06.
- 2026-10-10 refereed Correct by round 30 route 14 (`attacks/round30-structure/14-referee-06.md`, S1724 section). The lower bound is S0060's shadow bound via S0821(ii), not S0620. S0620 at exponent $0$ gives the same order, so it was added to `related`. $c_k$ is S0060's constant, shrunk for the finitely many small $n$. The corollary $\mu\ge k/(3+\epsilon)-o(1)$ was checked. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
