---
id: S3907
aliases: [S3907]
kind: theorem
title: Shell-stratified layer slicing at k = 7 with the Hilbert count above the layer
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S0420, S2240, S2664, S3000, S3621, S4080]
assumes: []
concludes: []
related: [S3102, S2669, S3931]
proofs: [attacks/round35-repair/W2-G-note.md#sec-4]
referees: [attacks/round36-referee/referee-N105.md]
superseded_by:
tags: [dicke-layer, k7, shell-stratified, zero-crosstalk, successor]
lean:
statement_sha: 617973ae70a69fee
---

## Statement

Let $n\ge7$ and let $\mathbf 1_{\Lambda_7}=\sum_{l\in I}c_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)$. Let $T\ge24$ be an integer, take $L,H,U_{\le T}$ at cutoff $T$ as in S2240, and put $H_{\ge s}=\{l\in H:-v_\varpi(c_l)\ge s\}$ and
$$\mathcal E_4^{\mathrm{strat}}(H):=\big(\mathrm{Ov}_2(H_{\ge3})\cap\mathrm{Ov}_4(H_{\ge1})\big)\setminus U_{\le T}\subseteq\mathbb F_2^n.$$
For $S\subseteq\mathbb F_2^n$ put $S^{\ge7}=\{x\in S:|x|\ge7\}$. Then, with $D_7$ as in S0041 and $h$ the Hilbert function of S0047,
$$\binom n7\le\Big(|L|+2\binom{|H_{\ge3}|}2|H_{\ge1}|\Big)D_7(T)+h_{(\mathcal E_4^{\mathrm{strat}}(H))^{\ge7}}(7).$$

## Description

Successor of S3102(1). It covers the sealed threshold $T_*=\lceil\log_2\binom n7\rceil+17$ when $n\ge10$, as then $T_*\ge24$.

What was wrong with S3102. (a) "Any dimension threshold $T$" taken at the head of the card is false: 2-point flats with $T=0$ give $\binom n7\le D_7(T_*)$ (R16). Here $L,H,U$ are at the threshold of the inequality. (b) The route's step "$\Delta_T=0$ by S2800" is in neither S2800 nor route 26, and $\Delta_T\mathbf 1_{C_T}$ is not a web on flats. (c) The route and S3103 write $h_E(7)=|E\cap\Lambda_7|$; closure gives a Hilbert count, not a containment.

What changed. The repair R16 outlined, on ambient flats $A_{Q,a}$ as in S3000(2): on the terminal web of S2664 at $e_{\mathrm{sh}}=2$, where pieces of depth $\le2$ are untouched, add corrections of depth $\le2$ for triples with two pieces in $H_{\ge3}$ and ambient flat above $T$. These are silent where at most one piece of $H_{\ge3}$ is active. The web equals $\mathbf 1_{\Lambda_7}$ on all of $\mathbb F_2^n$ off the low flats and $\mathcal E_4^{\mathrm{strat}}(H)$. Closure is S3621(2) with $a=7$, which gives the constant threshold and shows that points of weight $<7$ do not count.

The last term is a Hilbert function of a subset of $\mathbb F_2^n$. It is not the layer count. See S3909.

The clause on carry degree in S3102 is dropped: closure does not use it, and S2668(2) stops at depth 2.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, sections 0 and 4. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3102(1).
- 2026-10-30 attacks/round36-referee/Z1-report.md: hierarchy and leader parity are S4080(1), (5).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N105.md`): Minor. Web, pointwise claim, F4 and budget all check. The S0420 step needs a rank-deficient form: at most two atoms occupy $\Omega_{Q,a}^\circ$. A direct solve over $\frac12R$ repairs it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
