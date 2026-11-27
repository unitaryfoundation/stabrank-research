---
id: S4353
aliases: [S4353]
kind: theorem
title: Pruned 2-3-4 slicing at k = 7 with cutoffs a_sharp+17 and a_sharp+24 and a cubic budget
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S3920, S4342, S4350, S4351]
assumes: []
concludes: []
related: [S3337, S3625, S3641, S3934, S3569]
proofs: [attacks/round38-prove/P04-note.md#s4353]
referees: [attacks/round38-prove/referee-Q07.md]
superseded_by:
tags: [round38, layer-slicing, k7, 234-hypergraph, cubic-ceiling]
lean:
statement_sha: 2a383fae3c7f9c3d
---

## Statement

Let $k = 7$, $n \ge 7$, $e_{\mathrm{cut}} \in \{0, 2\}$, $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, and let $T_* = T^\flat(7, e_{\mathrm{cut}})$ of S3920, that is $a_\# + 17$ at $e_{\mathrm{cut}} = 0$ and $a_\# + 24$ at $e_{\mathrm{cut}} = 2$. Let $\bar{T} := T_\#(e_{\mathrm{sh}} + 4)$ of S4342, that is $a_\# + 24$ and $a_\# + 31$. In the setting of S4342, for every admissible shift and every integer $t \ge T_* + 2$, with $m := |H_{\mathrm{deep}}|$, $\mathcal{J}_t := \mathcal{J}(-1, t)$ and $J', J''$ of S4350:

1. $\binom{n}{7} \le \bigl(|L| + \binom{m}{3}\bigr)D_7(t) + h_{\mathcal{J}_t}(7) + h_{\mathcal{O}}(7)$, the set $\mathcal{J}_t$ is a union of 4-atoms, and $h_{\mathcal{J}_t}(7) \le J'\,D_7(T_*) + J''\,D_7(\bar{T})$.
2. If $h_{\mathcal{J}_t}(7) + h_{\mathcal{O}}(7) \le (1 - \delta)\binom{n}{7}$ for some $\delta > 0$, then a decomposition with $M$ pieces has $M^3 D_7(t) \ge \delta\binom{n}{7}$.
3. If $\mathcal{O} = \emptyset$, then a decomposition with $M$ pieces has $M^4 D_7(\bar{T}) \ge \binom{n}{7}$.

## Description

Successor of S3337, and route 04 Theorem 5.3 in sound form. For $n \ge 10$, $a_\# = 7$; at $e_{\mathrm{cut}} = 2$ this gives $T_* = 31$, $\bar{T} = 38$, and $t = 33$ is allowed, against $d \ge 41$ in S3625. So clause 2 reads $M = \Omega_\delta(n^{7/3})$, above $n^2$, with no logarithm. Compared with S3934, 4-atoms are corrected and only $\mathcal{O} \subseteq \mathrm{Ov}_5$ and the jump atoms stay. Compared with S3625, the base web is shifted, and clean atoms and the clean part of $\mathrm{Ov}_5$ leave the remainder.

What was wrong with S3337. Jump 2 applies S3336, a statement at $k = 5$, to a web for $k = 7$; "$k_{\mathrm{eff}}$" and "$\Lambda_5^{\mathrm{eff}}$" have no meaning, and a second step stays at $k = 7$: S4354. The Type $(4)$ cells listed at $(6,6,6,6)$, $(5,5,5,5)$ sit exactly at the Hadamard depths of $e_{\mathrm{sh}} = 2$ (S4341(2)). S2683 is no solver. Clause 3 needs a level 5 and level 6 web, for which no card gives depth control outside chains: what holds is local, S4345, S4346, S4355.

Proof: S4350 at $t_2 = -1$, $t_3 = t$, with S4350(3). Then $|L| + \binom{m}{3} \le (|L| + m)^3 \le M^3$. Clause 3 is S4351(1).

This does not prove S0622. Its hypothesis is open, and S3569 realizes $\Omega(n^7)$ jump cells on $O(n^2\log n)$ support flats.

## Evidence

`attacks/round38-prove/P04-note.md`, sections S4353 and S3337.

## History

- 2026-10-31 created in round 38 by agent P04, successor of S3337.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q07.md`): Correct. Ceilings $18, 25, 32$ check. $t \ge T_* + 2$ is the hypothesis of S4350(3). $T^\flat = T_*$ gives the $J'$ term. $|L| + \binom{m}{3} \le M^3$ checks. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
