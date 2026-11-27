---
id: S38055
aliases: [S38055]
kind: theorem
title: the absolute increment law IL-abs (S38054) implies chi(D^n_3) >= (c_0/192) n^(2+eps) for n >= max(2 b_0, 16), hence S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S33285, S0004]
assumes: [S38054]
concludes: [S0622]
related: [S37912, S37911, S38056, S0623]
proofs: [attacks/round57-layer-three/12-sharing-abs.md]
referees: [attacks/round57-layer-three/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, increment, reduction, super-quadratic]
lean:
statement_sha: 814c0b41f921664f
---

## Statement

If [[S38054]] holds with constants $\epsilon\in(0,1)$, $c_0$, $b_0$, then $\chi(D^n_3)\ge\frac{c_0}{192}n^{2+\epsilon}$ for all $n\ge\max(2b_0,16)$. Hence [[S0622]] holds at $k=3$ with exponent $2+\epsilon'$ for every $\epsilon'<\epsilon$.

## Description

Reduction card; the telescoping of [[S37912]] with the kill count replaced by the increment.

Notation: $a=\lfloor n/2\rfloor\ge8$, $b=\lceil n/2\rceil\ge b_0$, $K_j=\chi(W_j\otimes D^b_2)$, $L=\lfloor a/4\rfloor$, and stages $a_i=a-2i$ for $0\le i<L$.
- *Stages are in range.* $a_i\ge a-2L+2>a/2\ge(b-1)/2$, so $\lceil b/2\rceil\le a_i\le a\le b$.
- *Telescoping.* S38054 at each $(a_i,b)$ gives $K_a\ge Lc_0b^{1+\epsilon}$.
- *Constants.* With $L\ge a/8$ (for $a\ge6$), $a\ge n/3$, $b\ge n/2$ and $2^{1+\epsilon}\le4$: $K_a\ge\frac{c_0}{96}n^{2+\epsilon}$.
- *Transfer.* [[S33285]](1) gives $2\chi(D^n_3)\ge K_a$, as $1\le a\le n-2$.

No second-layer input is used. With [[S0623]] it gives the project goal.

## Evidence

`attacks/round57-layer-three/12-sharing-abs.md`, Section 2; arithmetic as in `attacks/round57-layer-three/08-referee-01.md`, Section 1.3.

## History

- 2026-11-23 created in round 57 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
