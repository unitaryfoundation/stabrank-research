---
id: S1484
aliases: [S1484]
kind: question
title: linear-depth approximate-degree law - is deg_eps(f) <= C (D + log2(r/eps)) for every decomposition of a 0/1 vector
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1481, S4200]
related: [S1427, S1346, S1428, S0925]
proofs: []
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by:
tags: [question, approximate-degree, depth, round29]
lean:
statement_sha: cc792bb5b7bbd7c1
---

## Statement

Is there an absolute $C$ such that for every $f:\mathbb F_2^n\to\{0,1\}$, every decomposition $f=\sum_{i\le r}c_is_i$ into primitive stabilizer states with $c_i\in\mathbb Q(i)$ and depth $D=\max(0,-\min_iv_\pi(c_i))$, and every $\epsilon\in(0,\frac12)$, one has $\deg_\epsilon(f)\le C(D+\log_2(r/\epsilon))$, where $\deg_\epsilon(f)$ is the least degree of $p\in\mathbb F_2[x_1,\dots,x_n]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$, $x$ uniform on $\mathbb F_2^n$?

## Description

The approximate form of [[S1481]] ($\deg\le D+\max\mathrm{codim}$, exact), with the codimension replaced by $\log(r/\epsilon)$ as Razborov's approximation of flats suggests; at $\epsilon=\epsilon_0$ it implies $(\mathrm L_1)$ of [[S1427]] (since $D+\log_2(r/\epsilon_0)\le C'(D+1)\log_2(4r)$) and is strictly stronger in form (additive rather than multiplicative in $D$). Known: $2^{\lfloor D/2\rfloor+1}\log_2(4r)$ ([[S1346]], counting form, provably lossy). Obstruction to the obvious proof (drop the terms with codimension $>s$, keep the integral low-degree Moebius part): a set on which integrality of a degree-$K$ polynomial forces integral coefficients must meet every flat of codimension $\le K=s+D$, so it cannot avoid dropped flats of codimension in $(s,s+D]$ (route 44 Remark 3.5). Together with a log-depth law for $0/1$ targets ([[S0925]]) a yes gives $\chi(T^{\otimes m})\ge2^{cm^{1/4}}$ ([[S1428]] with $a=1$), and in fact more directly $2^{c\sqrt m}$: the S0925 basis has $r=M=\chi(t_{3,0})$ terms and $D\le C\log_2M$, so the additive form gives $c_0\sqrt n\le\deg_{\epsilon_0}(t_{3,0})=O(\log M)$ (Smolensky), then [[S1420]] (route 45 check; not a separate reduction card).

## Evidence

`attacks/round29-depth/44-approx-degree.md` Proposition 3.1, Remark 3.5.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 checked by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section Questions): well posed. Statement (unbuilt) amended: old "one has $\deg_\epsilon(f)\le C(D+\log_2(r/\epsilon))$?", new: the same with $\deg_\epsilon$ defined inline. Description: "it is $(\mathrm L_1)$" corrected to "it implies $(\mathrm L_1)$"; the consequence with S0925 sharpened to $2^{c\sqrt m}$ (the stated $2^{cm^{1/4}}$ is correct but weak). Question, status stays `stated`.
- 2026-10-30 Round 36: takes only the definitions of primitive state and depth, in the preamble of S4200. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
