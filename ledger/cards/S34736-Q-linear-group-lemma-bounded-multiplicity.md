---
id: S34736
aliases: [S34736]
kind: question
title: LG(K) - is every combination of stabilizer states that vanishes on the weights 7, 11, ... and has every such point in at most K supports nonzero on at most C(K) times (number of terms) weight-3 points?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S34730, S34737, S34557, S34734, S34738, S34739, S34552, S34372]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, restricted-class, open]
lean:
statement_sha: de7ca65b78e4c6c5
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$. For a given $K\ge1$, is there $C(K)$ such that for every $n$, every finite set $G$ of stabilizer states on $n$ qubits, and all nonzero coefficients $c_s$ with $\sum_{s\in G}c_ss=0$ on $E_n$ and $\#\{s\in G:x\in\operatorname{supp}s\}\le K$ for every $x\in E_n$, the function $\sum_sc_ss$ is nonzero at no more than $C(K)\,|G|$ points of weight $3$?

## Description

The linear group lemma at $E$-multiplicity $K$. It is the statement that would make class (a) of line 68 (bounded $E$-multiplicity) cubic; see [[S34737]].

Known cases.
- $K=1$ holds with $C(1)=26$: multiplicity one forces every support to miss $E_n$, and then [[S34733]](a) applies.
- Groups of bounded size, or with boundedly many terms of dimension above a fixed $D_1$, are covered by [[S34730]] at every $K$.

The open content is groups with long chains of large terms, each cancelling the next on part of its essential junk. The star of [[S34734]] is the model case: one term carries all triples, and $\binom{n-3}4$ cells cancel its junk. For it, LG$(2)$ says $P(n)=\Omega(n^3)$ ([[S34738]]).

Why [[S34730]] does not extend. Bounded multiplicity gives, on a face flat $U$, only a Kraft inequality $\sum_j2^{-\operatorname{codim}_U(A_j\cap U)}\le8(K-1)$ for the traces. The traces can therefore occupy unboundedly many scales of total measure comparable to $|U|$, as the pivot cleaners of [[S34372]] do. The absorption step of the group lemma fails there.

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Sections 1.5 (iv) and 1.6.

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
