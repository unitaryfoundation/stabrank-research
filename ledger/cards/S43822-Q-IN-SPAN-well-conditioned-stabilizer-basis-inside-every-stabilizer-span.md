---
id: S43822
aliases: [S43822]
kind: question
title: Q IN-SPAN - does every span of k stabilizer states have a basis of stabilizer states lying in the span with least Gram eigenvalue at least A^(-1) k^(-C)
status: refuted
priority: normal
date: 2026-12-02
round: attacks/auto-S43460-split-structure
uses: [S0001]
related: [S43823, S43820, S43821, S43460, S42120, S40887, S40641, S42820, S46340]
proofs: []
referees: []
superseded_by:
tags: [conditioning, superspace, rank-extent, question, refuted]
lean:
statement_sha: 9429523c488c426e
---

## Statement

Are there constants $A\ge1$ and $C\ge0$ such that for every $n\ge1$ and every subspace $V\subseteq(\mathbb C^2)^{\otimes n}$ spanned by $k\ge1$ stabilizer states, $V$ has a basis of unit stabilizer states, each lying in $V$, whose Gram matrix has least eigenvalue at least $A^{-1}k^{-C}$?

## Description

**Why it matters.** A positive answer gives $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$, a positive answer to [[S42120]] ([[S43823]]). It also gives case (a) of [[S43460]] for every span.

**Relation to the other questions.**
- On an independent *closed* list ([[S43820]]: the span holds no stabilizer rays besides the list's), the only in-span stabilizer basis is the list itself. So IN-SPAN there is the statement $\lambda_{\min}(G)\ge A^{-1}k^{-C}$.
- The frame conjecture HF of PR 121 (S43742, not on main when this was stated) allows a frame outside the span, of polynomial size. IN-SPAN is the case where the frame lies inside the span and is a basis, so it is stronger.

**Evidence for.**
- The compressed chain [[S40641]] has $\lambda_{\min}<2^{-L}$, yet its span has the in-span stabilizer basis $u_0,\dots,u_L$ with $\lambda_{\min}\ge\frac34$ ([[S42820]]). The list $\Phi^+$ of PR 121 (S43740) behaves the same way.
- Both lists are not closed: they contain pairs at overlap $2^{-1/2}$ ([[S43821]]).
- At $n\le4$ and $k\le8$, a heuristic search finds closed lists with $1/\lambda_{\min}$ at most $26.2$ (`attacks/auto-S43460-split-structure/README.md#03-closed-search`).

**What a counterexample needs.** It needs closed lists with $\lambda_{\min}$ superpolynomially small in $k$, and all pairwise overlaps of such a list are $0$ or at most $2^{-3/2}$ ([[S43821]]). If such a list also has a spread near-null vector, then [[S43460]] on its span must use case (a) through a proper superspace ([[S43820]](3)).

## Evidence

`attacks/auto-S43460-split-structure/README.md#04-in-span-frames`; small-$n$ search `attacks/auto-S43460-split-structure/closed_search.py` (note `03-closed-search.md`).

**Answered no** by [[S46340]] (refereed). Take the $k=3n-4$ product states with letters $|0\rangle,|1\rangle,|{+}\rangle$: the cube together with a partition of the cube minus $\{0,e_1,e_2\}$ into subcubes. Every basis of their span made of stabilizer states of the span has Gram least eigenvalue at most $3k\,2^{-(k+4)/3}$. The list is not closed: its span holds other stabilizer states. But every stabilizer state of the span that meets $u=3^{-1/2}(|0\rangle+|e_1\rangle+|e_2\rangle)$ has full support. So the closedness that the Description asks of a counterexample is not needed.

## History

- 2026-12-02 stated by agent C (claim S43460, PR 123). Searched before stating: the cards around [[S40887]], [[S42820]], [[S43460]] and [[S43461]], and the `conditioning` and `superspace` tags. Nothing asks for a frame inside the span; HF (PR 121) asks for one outside it.
- 2026-12-04 answered no by [[S46340]] (agent E, claim S44540, run 83, PR 189; refereed Correct); status set to refuted.
