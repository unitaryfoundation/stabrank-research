---
id: S33504
aliases: [S33504]
kind: theorem
title: an s-term W-gadget (s >= 3) has dimension at most F(s-1)+2 <= 2s-4; no gadget of dimension 5 has fewer than five terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0373, S33001, S33313, S33500, S33501, S33503]
assumes: []
concludes: []
related: [S33003, S33004, S33211, S33000, S32865, S32869, S33063]
proofs: [attacks/round52-first-rungs/29-gadgets-dimension-5.md]
referees: [attacks/round52-first-rungs/34-referee-29.md]
superseded_by:
tags: [W-state, structure, gadget, stability]
lean:
statement_sha: b2b8fa43342d4f32
---

## Statement

Every $(a,b,D)$-gadget of [[S33001]] with $s=\frac{a-b}2\ge3$ terms has $D\le F(s-1)+2$, with $F$ as in [[S33501]]. In particular $D\le4$ when $s\in\{3,4\}$, $D\le6$ when $s=5$, and $D\le2s-4$ when $s\ge4$; so every $(a,b,5)$-gadget has at least five terms and $a\ge10$.

## Description

Settles all first cases of [[S33004]]: $(7,1,5)$, $(8,2,5)$, $(9,3,5)$, $(8,0,5)$, $(9,1,5)$ (and $(10,2,5)$, $(11,3,5)$, $(12,4,5)$) do not exist; with [[S33003]], [[S33211]] the $5$-gadget of [[S33000]] is optimal among gadgets with at most four terms. Proof: by [[S33500]] the $x_i=1$ slice of the target is a point or a line, spanned by the slices of the terms, of dimension $\ge D-1$. If $D\ge F(s-1)+3$, every term meets every half $\{x_i=1\}$, and by [[S33503]] every term passes through $e_i$ at free coordinates; at a coordinate of an exported point $p$ a term missing $p$ would contain the pair direction $e_i+e_{i'}$ ($i,i'\in\operatorname{supp}p$) without containing $e_i$, which [[S33313]](iv) forbids. So every support contains $E_a$, hence $O_a$, and the slice count gives $a\le F(s)+3\le2s-1<a$. The bound grows with $s$ because $F$ is unbounded, so it does not bound gadget dimension absolutely. Consequence for W-stability ([[S32865]], [[S32869]], [[S33063]]): a gadget refuting it at threshold $w$ needs at least $\frac w2+2.5$ terms.

## Evidence

`attacks/round52-first-rungs/29-gadgets-dimension-5.md`, Sections 1.3 (Theorem 6, the case $s=3$ without [[S33313]]) and 1.4 (Theorem 10, Corollary 11).

## History

- 2026-11-22 created in round 52 (wave 3) by line 29.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/34-referee-29.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
