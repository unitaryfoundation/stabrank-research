---
id: S47903
aliases: [S47903]
kind: lemma
title: "Transport between rectangles in every compatible planar system - moving four legs from eta S_b to S_x costs w sqrt(1 - 2 eta c + eta^2)"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S41561, S47900]
assumes: []
concludes: []
related: [S41806, S47904, S47906]
proofs: [attacks/auto-S41800-projector-chain/README.md, attacks/auto-S41800-projector-chain/projector-paper.tex]
referees: [attacks/auto-S41800-projector-chain/referees.md#03-referee-s47903, attacks/auto-S41800-projector-chain/referees.md#04-referee-s47903]
superseded_by:
tags: [asymptotic-spectrum, tensor, planar-stability, transport]
statement_sha: b552476d5b59cd3c
---

## Statement

For $0<t<1$ put $y_t=\sqrt{1-t^2}$ and let $S_t$ be the four points $(t,y_t)$, $(-t,y_t)$, $(-t,-y_t)$, $(t,-y_t)$, in this order. Let $H$ be a compatible planar system ([[S47900]]), let $0<x,b<1$ and $0<\eta<1$, and let $Z$ be a tensor with four legs of $n_A,n_B,n_A,n_B$ qubits. Write $H_x(Z)$ for the value of $Z$ with its legs at the four points of $S_x$, in order, and $H_{b,\eta}(Z)$ for its value with its legs at the four points of $\eta S_b$, in the same order. With $w=2(n_A+n_B)$ and $c=xb+y_xy_b$,
$$H_x(Z)\ \le\ H_{b,\eta}(Z)+w\sqrt{1-2\eta c+\eta^2}\ \le\ H_{b,\eta}(Z)+w\bigl(1-\eta c+\tfrac12\eta^2\bigr).$$

## Description

Each leg travels from its site in the small rectangle to the corresponding terminal along a wire of its own dimension; the four distances are equal to $\sqrt{1-2\eta c+\eta^2}$ because the points are unit vectors with inner product $c$. The proof uses the value of wires, additivity on products, monotonicity under the contraction of a leg with the end of its wire, and the removal of trivial sites. No homogeneity of $H$ under scaling is used, which is why the small rectangle is kept at scale $\eta$ throughout.

Use. If $H_{b,\eta}(Z)\le\eta\,[wc-\gamma n]$ for every $0<\eta<1$, then $H_x(Z)\le w-\eta\gamma n+\tfrac12\eta^2w$, a deficit linear in $n$ at a small fixed $\eta$ when $w=O(n)$. This is the manuscript's Lemma "Transport" with $L_x(b)=1-c$. The same computation for the Euclidean price alone is in [[S41806]]; here it holds for every system, as the supremum in [[S47901]] requires.

## Evidence

`attacks/auto-S41800-projector-chain/README.md`, Section 4 (the inequality as stated here). `attacks/auto-S41800-projector-chain/projector-paper.tex`, Lemma "Transport" (the asymptotic form).

## History

- 2026-12-13 carded from the projector version, in explicit form.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#03-referee-s47903`, `attacks/auto-S41800-projector-chain/referees.md#04-referee-s47903`). Both checked that each step uses only [[S47900]] (i), (ii) for pairs and the axioms of [[S41561]], with binary labels only. Remark, fixed in the proof file: the eight sites are distinct because the two rectangles lie on circles of radii $1$ and $\eta<1$.
