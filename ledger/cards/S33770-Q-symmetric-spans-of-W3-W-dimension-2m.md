---
id: S33770
aliases: [S33770]
kind: question
title: corrected Qsym - does every Sym(m)-invariant stabilizer span containing W_3 (x) W_m have dimension >= 2m - C; excluding single-standard-copy spans suffices but is not shown equivalent
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33620, S33627]
related: [S33628, S33626, S33343, S1664]
proofs: []
referees: []
superseded_by:
tags: [W-state, symmetry, question]
lean:
statement_sha: bc1c51db80f01ca6
---

## Statement

(Q-dim) Is there $C$ such that for all large $m$, every $\mathrm{Sym}(m)$-invariant subspace $V$ spanned by stabilizer states on $3+m$ qubits ($\mathrm{Sym}(m)$ permuting the last $m$) with $W_3\otimes W_m\in V$ has $\dim V\ge2m-C$? A sufficient condition is (Q-one): for all large $m$, no such $V$ has the form $V^{\mathrm{Sym}(m)}\oplus U_\gamma$ of [[S33627]] (exactly one copy of the standard module); (Q-one) gives (Q-dim) with $C=1$.

## Description

Replaces [[S33628]], whose Statement calls (Q-dim) and (Q-one) equivalent "by S33627". Only (Q-one) $\Rightarrow$ (Q-dim) follows. By [[S33627]] ($m\ge9$) a span with $\dim V\le2m-3$ is one-copy or has only trivial constituents, and [[S33620]](c) excludes the latter. Without one-copy spans, $V$ contains the trivial line of the target together with two standard copies or a constituent of dimension $\ge2m$, so $\dim V\ge2m-1$. The converse is not available. S33627 classifies only spans of dimension $\le2m-3$, and a one-copy span has dimension $\dim V^{\mathrm{Sym}(m)}+m-1$. Its invariant part need not be stabilizer-spanned, so the cap of [[S1664]](b) does not bound it. Under (Q-dim) a one-copy span containing the target must have $\dim V^{\mathrm{Sym}(m)}\ge m+1-C$.

The uses are unchanged and need only (Q-dim). It doubles the symmetric-span bound of [[S33620]] at $a=3$ (that bound is sharp at $a=1$, [[S33627]]). With [[S33626]] it gives R1 for decompositions whose span is $\mathrm{Sym}(\Omega)$-invariant with $|\Omega|>(\frac14+\varepsilon)b$. The partial computation of [[S33628]] (one dominant level set gives $W_3=(\sum a_sp_s)\Gamma$) concerns (Q-one) and is still a sketch.

## Evidence

`attacks/round52-first-rungs/38-referee-33.md`, Section 1.7; `attacks/round52-first-rungs/33-span-symmetrisation.md`, Section 33.7.

## History

- 2026-11-22 created in round 52 by referee line 38 (check of line 33), as the corrected form of S33628.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
