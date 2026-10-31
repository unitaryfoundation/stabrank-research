---
id: S4317
aliases: [S4317]
kind: theorem
title: padding barrier corrected - the cell cover is intrinsic, n hyperplanes make cells points, the cell goal matches the lower bound up to a shift of n, padding forces K >= 3
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round37-referee
uses: [S0040, S0041]
assumes: []
concludes: []
related: [S0050, S4316, S0049, S0051, S0053]
proofs: [attacks/round23-capture/43-exclusion.md, attacks/round23-capture/46-referee-41.md, attacks/round37-referee/referee-R22.md]
referees: [attacks/round37-referee/referee-R37.md]
superseded_by:
tags: [capture, barrier, successor, round37]
lean:
statement_sha: e2165b2893e87c84
---

## Statement

Let $U\subseteq\mathbb F_2^n$ and let $W$ be a space of functions on $U^c$. A cellwise rank-one cover of $W$ is a partition of part of $U^c$ with unit vectors $b_\alpha$ supported on the parts $\alpha$, such that $W\subseteq\mathrm{span}\{b_\alpha\}$. A piece is heavy if less than half of its support is private to it.

1. On the points $x$ with $\mathrm{ev}_x|_W\ne0$, the classes of "$\mathrm{ev}_x|_W$, $\mathrm{ev}_y|_W$ are proportional" carry a cellwise rank-one cover, and it is the coarsest one. So it depends only on $W$; for $W=\mathbf 1_{U^c}V$ and fixed $U$ it depends only on the span $V$.
2. Let $n\ge3$, $T<n-1$, let $\mathcal H$ be $n$ hyperplane pieces with linearly independent normals, $S^+=S\cup\mathcal H$ for a family $S$, and $W^+=\mathbf 1_{U^c}\mathrm{span}(S^+_{\rm hi})$, with $S^+_{\rm hi}$ the heavy pieces of dimension $>T$. Then for every $U$ every class of clause 1 for $W^+$ is a single point. So every bound that depends only on the cell partition takes on $S^+$ the value it takes on the partition into points.
3. Let $1\le k<n$, $N=\binom nk$, $\Lambda=\Lambda_k$, $\mathcal H_0=\{\{x_i=0\}\}_{i\le n}$, and let $\mathcal Q$ be a class of families closed under adding $\mathcal H_0$, with $n\ge3$, $T<n-1$. Let $g(M_0)<N/2$. Say the cell goal holds at $M_0$ if every member of $\mathcal Q$ of size $\le M_0$ has a superset $U$ of its low supports with $|\Lambda\cap U|\le g(M_0)$ and at most $g(M_0)$ points of $\Lambda\setminus U$ in cells of layer density $>F(D^n_k)/(6M_0)$; here the cell of $x\in U^c$ is the set of $y\in U^c$ lying in the same heavy pieces of dimension $>T$ as $x$. If the cell goal holds at $M_0$, then $\mathcal Q$ has no member of size $\le M_0-n$. If $\mathcal Q$ has no member of size $\le M_0$, the cell goal holds at $M_0$.
4. In the setting of clause 2, if $|U|<2^n-D_2(n)$, then some point off $U$ lies in at least three pieces of $\mathcal H$, all of dimension $>T$.

## Description

Corrected form of [[S0050]], Overclaimed in `attacks/round37-referee/referee-R22.md`.

What was wrong. The last clause, "so no bounded-multiplicity class theorem lifts to all families", has no proof and no defined meaning. Padding only moves a family out of the class. If $S$ is in the class, the class theorem still bounds $|S|$ for $S\subseteq S^+$, so padding blocks a proof, not a statement. Read as "the class bound fails for all families" it would contradict open S0045-type bounds, and weak bounds such as $M\ge1$ do lift. Also, "equivalent" in Cor 3.3 is off by $n$: its proof gives the two one-way statements of clause 3.

What changed. The last clause is dropped. "Equivalent" becomes the two one-way statements. The ranges are written out, including $n\ge3$ and $|U|<2^n-D_2(n)$. "Vacuous" is stated for bounds that depend on the cell partition alone, the bounds named in 43 Prop 3.2(3) and 46 section P.1. Why class theorems such as [[S0049]], [[S0051]], [[S0053]] do not transfer: $K=2$ is not padding-stable, so 43 Cor 3.3 does not apply to them (46 section P.4). That is a remark on proofs and is not sealed.

Proof. Clause 1: 43 Lemma 3.1. Clause 2: 43 Prop 2.1 and Prop 3.2(1). $\varphi(x)=(1+\ell_i(x)+c_i)_i$ is a bijection with $\varphi(x)_i=1$ iff $x\in H_i$. Each $H_i$ is heavy as $2^{-(n-1)}<\frac12$, and high as $T<n-1$. If $x\ne y$ have nonzero functionals, some $H_i$ contains exactly one of them, say $x$, so $\mathrm{ev}_x$ is nonzero and $\mathrm{ev}_y$ is zero on $\mathbf 1_{U^c}\tau_i\in W^+$, and they are not proportional. Clause 3: 43 Cor 3.3. Pad a member of size $\le M_0-n$ by $\mathcal H_0$: it stays in $\mathcal Q$ with size $\le M_0$, every point of $\Lambda\setminus U$ is a singleton cell of density $1$, so the two counts sum to $N$ and one exceeds $g(M_0)$. The converse is vacuous. Clause 4: $\varphi$ is a bijection, and exactly $D_2(n)$ points have $|\varphi(x)|\le2$.

## Evidence

- `attacks/round23-capture/43-exclusion.md`, Lemma 3.1, Props 2.1, 2.2, 3.2, Cor 3.3.
- `attacks/round23-capture/46-referee-41.md`, sections P.1, P.4.
- `attacks/round37-referee/referee-R22.md`, clauses that stand and note on S0050.

## History

- 2026-10-31 created in round 37 by agent Y15 as the corrected form of S0050.
- 2026-10-31 Created as corrected form of S0050: last clause dropped, equivalence as two one-way statements, ranges written out; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R37.md`): Minor. All four clauses rederived. Clause 3 needs "layer density" read as $\lvert\alpha\cap\Lambda\rvert/\lvert\alpha\rvert$, as in route 43. "Coarsest" holds on the points with $\mathrm{ev}_x\vert_W\ne0$, as clause 1 scopes it
