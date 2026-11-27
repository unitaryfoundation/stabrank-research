---
id: S4355
aliases: [S4355]
kind: lemma
title: Ambient rank-one piece on chain cells at every p, with depth at most e_sh for a shift of shallow difference
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S3920, S4345]
assumes: []
concludes: []
related: [S3337, S3672, S4346]
proofs: [attacks/round38-prove/P04-note.md#s4355]
referees: [attacks/round38-prove/referee-Q08.md]
superseded_by:
tags: [round38, unit-pivot, even-cell-cascade, ambient-subflat, zero-crosstalk]
lean:
statement_sha: bd78ed8ac8a0c7fd
---

## Statement

In the setting of S4345, with $M = \varpi^{-e_{\mathrm{sh}}}R$, $p \ge 3$, $T = \{l_1, \dots, l_p\}$ and $\xi$ realized, let $d \in \mathbb{Q}(i)^p$, let $D_p$ be as in S4345(3), $a(\xi)$ and $A_{T,a(\xi)}$ as in S4345(4), and put $g := D_p\tau_{l_p}\mathbf{1}_{A_{T,a(\xi)}}$. Then:

1. $\dim A_{T,a(\xi)} \ge \dim A_T - (p - 1)$;
2. $g(x) = \sum_{j=1}^p d_{l_j}\tau_{l_j}(x)$ for every $x \in \Omega_{T,\xi}$;
3. $g$ vanishes on $\mathbb{F}_2^n \setminus \bigl(\Omega_{T,\xi} \cup U_{\le T_*} \cup \mathrm{Ov}_{p+1}(H_{\mathrm{deep}})\bigr)$;
4. if $c_{l_j} - d_{l_j} \in M$ for all $j$, then $D_p \in M$.

## Description

S3672 for the chains of S4345, and the true local core of S3337 clause 3 on Cascade Type A cells. For an admissible shift the hypothesis of clause 4 holds, by S3920(b), since $T \subseteq H_{\mathrm{top}}$. So a chain 6-cell carries one rank-one piece of depth at most $e_{\mathrm{sh}}$, with zero crosstalk off $U_{\le T_*} \cup \mathrm{Ov}_7(H_{\mathrm{deep}})$.

It does not say that $\mathrm{Ov}_5$ may be replaced by $\mathrm{Ov}_7$ in S4342: that needs a web at levels 5 and 6, and S3622 gives depth control only up to level 4.

Proof: 1, 2, 3 are S4345(3), (4). For 4, $D_p = \Lambda(d)$ with $\Lambda$ linear with coefficients in $\mu_4$ and $\Lambda(c) = C_p \in M$, so $D_p = \Lambda(c) - \Lambda(c - d) \in M$.

## Evidence

`attacks/round38-prove/P04-note.md`, sections S4355 and S3337.

## History

- 2026-10-31 created in round 38 by agent P04, part of the true core of S3337 clause 3.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q08.md`): Correct. All four clauses follow from S4345(2), (3), (4): partial sums, $\Omega_{T,\xi}\subseteq A_{T,a(\xi)}$, and $D_p=\Lambda(c)-\Lambda(c-d)$ with $\mu_4$ coefficients acting on an $R$-module. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
