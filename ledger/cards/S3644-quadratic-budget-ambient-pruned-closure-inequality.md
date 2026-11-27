---
id: S3644
aliases: [S3644]
kind: theorem
title: Quadratic-budget ambient-pruned closure inequality with high-pair 3-cell, 4-cell and Ov5 remainder
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S2940, S3640]
assumes: []
concludes: []
related: [S3286, S3106, S3641, S2803]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round36-referee/referee-N104.md]
superseded_by:
tags: [dicke-layer, leader-pair, slicing, closure]
lean:
statement_sha: 157186527ed7bc62
---

## Statement

In the setting of S3640 put $M_d=|H_{\mathrm{deep}}|$ and let $d_2\ge T$ be an integer. For $m\in\{3,4\}$ let $\mathcal R_m^{\mathrm{hi}}(d_2)$ be the union of the sets $\Omega^\circ_{S,a}\subseteq\mathcal R_m$ with $\dim A_P>d_2$ for every 2-subset $P\subset S$, and put $\mathcal E^{(2)}(d_2):=\mathcal R_3^{\mathrm{hi}}(d_2)\cup\mathcal R_4^{\mathrm{hi}}(d_2)\cup(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T})\subseteq\mathbb F_2^n$. Then
$$\binom nk\le|L|\,D_k(T)+\binom{M_d}2D_k(d_2)+h_{\mathcal E^{(2)}(d_2)}(k).$$

## Description

Successor of the inequality behind S3286. That card claimed a budget $O(M^2(\log n)^{(k-1)/2})$ while omitting the cubic hub-pair and low-triple costs that S3284 itself charges, used the false degree-$\lfloor k/2\rfloor$ bound, and made an arithmetic slip in the $(\log n)^{3/4}$ variant. Here the quadratic budget is honest: everything not absorbed by a low pair flat stays in the remainder, including the 3-cells and 4-cells on high pairs. No hub or leader-pair mechanism is claimed.

The conditional rate is $M\gtrsim_\delta n^{k/2}/(\log n)^{k/2}$, the shape of S3106, with no log sharpening. The use is at $k=5$, where the cubic budget of S3641 gives only $n^{5/3}$ and a quadratic budget is the only one above $n^2$: see S3645, S3646. At $k=7$ the cubic budget already suffices, so the $n^{7/2}$ claim of S3286(1) gets no reduction card.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 2, Theorem 2.2: apply S3640 with $E=U_{\le T}\cup\bigcup_{\dim A_P\le d_2}A_P\cup\mathcal E^{(2)}(d_2)$.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Successor of the inequality in S3286.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N104.md`): Correct. Theorem 2.2 is the sealed text. Each fibre has all pairs high or lies in a low pair flat; S3640 and subadditivity finish. $d_2\ge T$ is never used, which is harmless. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
