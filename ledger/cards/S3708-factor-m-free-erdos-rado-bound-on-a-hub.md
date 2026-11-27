---
id: S3708
aliases: [S3708]
kind: theorem
title: Factor-M-free Erdos-Rado bound on the non-vanishing part of a hub
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3703, S3707, S4302]
assumes: []
concludes: []
related: [S3367, S3369, S3706]
proofs: [attacks/round35-repair/succ-07-note.md#sec-6]
referees: [attacks/round36-referee/referee-N103.md]
superseded_by:
tags: [round35, Dicke, multi-cell-sunflower, erdos-rado, factor-M-free]
lean:
statement_sha: c1281309b2487f57
---

## Statement

In the setting of [[S3707]], let $A_{T_0}^{(k)} := \mathrm{aff}_{\mathbb{F}_2}(A_{T_0} \cap \Lambda_k)$ and $d := \max_{l' \in H \setminus T_0} \dim(A_{T_0}^{(k)} \cap A_{l'})$ (with $\dim\emptyset = -1$ and $d := -1$ if $H = T_0$). Let $E \subseteq A_{T_0} \cap \Lambda_k$ be such that $g_{T_0}^H|_{\mathrm{aff}_{\mathbb{F}_2}(\mathcal{X})} \not\equiv 0$ for every sunflower $\mathcal{X} \subseteq E$ of size at least $3$, and put
$$B := \max(T_*, d) + 3(m_0 - 1) + \lceil\log_2 M\rceil + 3.$$
Then $E$ contains no sunflower of size $B + 1$, and $|E| \le k!\, B^k$.

## Description

Successor of S3367(3), with $\psi_*(m_0)$ replaced by $3(m_0 - 1)$ for the reason given in S3707. The set $E$ need not avoid $U_{\le T_*}$ or lie in a $\mu$-overlap; the sealed $E^{\mathrm{np}}(A_{T_0}, \mu)$ is the special case. There is no factor $|H \setminus T_0|$: a sunflower may have its petals in different cells, and the single flat $l^*$ of S3707 bounds them all. This is the form S3369 sums over hubs.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 6.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N103.md`): Correct. $p=B+1$ meets S3707's threshold and gives $\dim(F_p\cap A_{l^*})\ge\max(T_*,d)+1>d$, a contradiction; classical Erdos-Rado gives $|E|\le k!\,B^k$. |
- 2026-10-31 The proof needs only Erdos-Rado, S3124(1), kept in S4302(1) for any subset of the layer; attacks/round36-referee/Y14-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
