---
id: S4330
aliases: [S4330]
kind: theorem
title: Sum over hubs of the factor-M-free Erdos-Rado bound, with the further flat ranging over all of H
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S3708]
assumes: []
concludes: []
related: [S3369, S3706, S3707, S3366]
proofs: [attacks/round38-prove/P02-note.md#s4330]
referees: [attacks/round38-prove/referee-Q03.md]
superseded_by:
tags: [Dicke, multi-cell-sunflower, erdos-rado, factor-M-free, hub-sum, successor, round38]
lean:
statement_sha: 33d004e3ea25b983
---

## Statement

In the setting of [[S3708]], let $m_0\ge1$, let $\mathcal T$ be a set of $m_0$-subsets of $H$, and let $d^*\ge-1$ be an integer. For each $T_0\in\mathcal T$ let $d(T_0)$ be the number $d$ of [[S3708]] for $T_0$, assume $d(T_0)\le d^*$, and let $E_{T_0}\subseteq A_{T_0}\cap\Lambda_k$ be a set as in [[S3708]] for $T_0$. Put
$$B:=\max(T_*,d^*)+3(m_0-1)+\lceil\log_2M\rceil+3.$$
Then
$$\Big|\bigcup_{T_0\in\mathcal T}E_{T_0}\Big|\le\sum_{T_0\in\mathcal T}|E_{T_0}|\le|\mathcal T|\,k!\,B^k\le\binom M{m_0}k!\,B^k.$$
If $k,m_0$ are fixed, $\max(T_*,d^*)=O(\log n)$ and $M=o\big((n/\log n)^{k/m_0}\big)$, this is $o\big(\binom nk\big)$.

## Description

Successor of [[S3369]], outcome B of round 38. It is the sum the route wanted. At $(k,m_0)=(7,3),(5,2),(9,4)$ the constants are the sealed $+9,+6,+12$, and the rates are $n^{7/3},n^{5/2},n^{9/4}$ up to logarithms.

What was wrong with S3369. Its clause 1 narrowed the maximum to $l_4\in H_{\ge1}\setminus T_0$; a further piece of depth at most $0$ can then carry the large intersection, and the per-hub bound fails (note, Counterexample 1). Its first bullet forced $\mathrm{Ov}_5(H_{\mathrm{deep}})$, which fails for a fourth piece of depth 1 or 2 at $e_{\mathrm{sh}}=2$ (Counterexample 2). The setting named refuted and deprecated cards.

What changed. $d(T_0)$ ranges over $H\setminus T_0$, as in S3708. The emptiness of pure cells stays on [[S3706]], pointwise. $\psi_*(m_0)$ is $3(m_0-1)$, the same at these $m_0$. The size of $T_*$ is a hypothesis.

This is an in-layer count, so it does not by itself feed the closure step: see the Description of [[S3627]]. Hubs that vanish on some sunflower hull of size at least 3 are outside this card.

## Evidence

`attacks/round38-prove/P02-note.md`, section S4330.

## History

- 2026-10-31 created in round 38 by agent P02 as the successor of S3369.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q03.md`): Correct. S3708 per hub, $0<B(T_0)\le B$, union bound, $|\mathcal T|\le\binom M{m_0}$. Rate: $\log M=O(\log n)$ and $M^{m_0}B^k=o(n^k)$. |
- 2026-10-31 Created in round 38 as the successor of S3369: S3708 summed over hubs with the further flat over all of $H$; see attacks/round38-prove/P02-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
