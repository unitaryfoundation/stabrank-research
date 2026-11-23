---
id: S33628
aliases: [S33628]
kind: question
title: does every Sym(m)-invariant span of stabilizer states containing W_3 (x) W_m have dimension >= 2m - C, i.e. can no span with a single standard-module copy contain it
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33627]
related: [S33620, S33343, S33626, S1664]
proofs: []
referees: []
superseded_by: S33770
tags: [W-state, symmetry, question]
lean:
statement_sha: 3fa79584bde387e5
---

## Statement

Is there $C$ such that for all large $m$, every $\mathrm{Sym}(m)$-invariant span of stabilizer states on $3+m$ qubits ($\mathrm{Sym}(m)$ permuting the last $m$) that contains $W_3\otimes W_m$ has dimension at least $2m-C$? Equivalently (by [[S33627]]), is no span of the form $V^{\mathrm{Sym}(m)}\oplus U_\gamma$ spanned by stabilizer states and containing $W_3\otimes W_m$?

## Description

Would double the symmetric-span bound of S33343 / [[S33620]] at $a=3$ (it is sharp at $a=1$, [[S33627]]). With the equivariant restriction [[S33626]] it gives R1 for decompositions whose span is $\mathrm{Sym}(\Omega)$-invariant with $|\Omega|>(\frac14+\varepsilon)b$, instead of $>\frac12b$.

Partial computation (sketch in the route file). Let the term's coefficient vector $c_s$ have one dominant level set, with value $p_s$. Then 4-periodicity in the weight of that level set ([[S1664]](b)) gives $g_s(\cdot,1)-g_s(\cdot,5)=p_s\Gamma$ with $\Gamma=5\gamma(\cdot,5)-\gamma(\cdot,1)$, one fixed vector on $L$. If every term were of this kind, the profile defect of the target would give $W_3\propto\Gamma$, and the question would reduce to $\Gamma\not\propto W_3$. Terms with several large level sets, or with $\gamma$ supported at small weights, are open.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Section 33.7.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S33770 (referee).
