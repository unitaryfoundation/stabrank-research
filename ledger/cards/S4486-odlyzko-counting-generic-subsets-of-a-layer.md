---
id: S4486
aliases: [S4486]
kind: proposition
title: counting by Odlyzko - generic subsets of a layer have fs > binom(n,k)/(2 L_n), L_n = 1 + 2n + binom(n,2), against fs(full middle layer) <= (3/2) 2^(n/2)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0004, S4481]
assumes: []
concludes: []
related: [S4484]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T08.md]
superseded_by:
tags: [full-support, counting, Odlyzko, direct-sum, round39]
lean:
statement_sha: 0d68bab08f19b61a
---

## Statement

Let $L_n=1+2n+\binom n2$. For $s\ge1$, at most $2^{sL_n}$ functions $f:\mathbb F_2^n\to\{0,1\}$ have $\mathrm{fs}(f)\le s$. For $0\le k\le n$, all but a fraction $2^{-\binom nk/2}$ of the subsets $S$ of the weight $k$ layer have $\mathrm{fs}(\mathbf 1_S)>\binom nk/(2L_n)$. In particular, for $n$ even, the full middle layer has $\mathrm{fs}\le\frac32\cdot2^{n/2}$, while all but a fraction $2^{-\binom n{n/2}/2}$ of its subsets have $\mathrm{fs}>2^n/(2(n+1)L_n)$.

## Description

There are at most $N=4^n2^{\binom n2}$ phases up to scalars. A function with $\mathrm{fs}\le s$ lies in the span of at most $s$ of them, and an $s$-dimensional space holds at most $2^s$ Boolean vectors (Odlyzko). So the count is at most $(2N)^s$. Take the $2^{\binom nk}$ subsets of the layer.

For $k=5$ a random subset has $\mathrm{fs}>(1-o(1))n^3/120$: a real direct sum for unstructured peak sets. The middle layer shows it is not a function of the peak count, since by [[S4481]] the whole layer is exponentially cheaper than a random half of it.

Odlyzko gives nothing on the full layer: $\mathrm{Sym}_n$ holds only $2^{n+1}$ Boolean vectors.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 6.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T08.md`): Correct. Count $(2N)^s=2^{sL_n}$ exact; $s=0$ branch covered, only the empty subset fails; middle-layer bound holds at $n/2$ odd and even; $\binom n{n/2}\ge2^n/(n+1)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
