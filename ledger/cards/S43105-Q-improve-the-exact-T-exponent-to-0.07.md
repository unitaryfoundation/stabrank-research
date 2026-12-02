---
id: S43105
aliases: [S43105]
kind: question
title: Improve the explicit lower bound on the exact T-rank exponent to 0.07
status: stated
priority: goal
date: 2026-12-02
round: attacks/auto-S41810-rectangular-exponent
uses: [S0001, S0300]
related: [S41810, S43103, S43102, S43104, S43101, S41812, S41673, S0006]
proofs: []
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, goal]
lean:
statement_sha: bf4c688dd7a63e08
---

## Statement

Can one prove $c_T\ge7/100=0.07$ for the exact complex stabilizer rank of tensor powers of $|T\rangle$? Equivalently, can one prove $\chi(|T\rangle^{\otimes n})\ge2^{7n/100}$ for every integer $n\ge1$?

## Description

Successor of [[S41810]], whose benchmark $0.014$ is met by [[S43103]]: $c_T\ge\log_2(4/3)-\frac12+\frac1{16\log_2(4/3)}=0.065626\ldots$ The new benchmark is set a little above that value, as $0.014$ was set a little above $0.0133874$. The upper bound is $c_T\le\log_2(3)/4=0.3962$ ([[S0006]]). A proof by any method answers the question.

What is known about the room for improvement.
- The bound of [[S43103]] is the best the tensor $\mathcal L_n$ of [[S43102]] can give if the claimed spectrum of matrix multiplication is right: it equals $\frac12\omega_{\mathbb C}(1,2a,1)-1$ with $a=\log_2(4/3)$, and by [[S43104]] no spectral point gives more than $\frac12(\omega_{\mathbb C}-2)=\frac18$ through that tensor. So a larger exponent needs a different tensor in place of $\mathcal L_n$, not a better spectral point.
- [[S43102]] holds for every non-stabilizer qubit and uses nothing special about $|T\rangle$. A tensor built from the Clifford symmetries of $|T\rangle$, or from more than one copy at a time, is the obvious place to look. Replacing $(I,X,Z)$ by all four Paulis makes the bound worse (the stabilizer bound grows to $2^{n(1+t_A)}$ and the one-qubit bound does not improve); two Paulis give rate $0$. These two remarks are the carding session's own computation and are not refereed.
- Sharp span capture ([[S41673]]) would give $0.2284$ ([[S41812]]).

**A caveat that belongs to this goal.** [[S43103]] rests on [[S43101]], an unchecked lower bound on rectangular matrix multiplication. The best exponent that does not pass through it is still $c_T>0.0134620017$ ([[S41816]]), and the reductions that aim at $0.014$ by other routes ([[S42051]], [[S42085]], [[S42123]], [[S42164]], [[S42220]]) keep their value as independent of that import. Whether those lines stay priorities is the owner's decision; this card does not settle it.

## Evidence

[[S43103]] and its proof file `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`.

## History

- 2026-12-02 opened when [[S41810]] was closed as answered by [[S43103]], as the Description of S41810 provides ("open a successor goal if the benchmark is met"). The benchmark $7/100$ and the goal priority were chosen by the carding session and are the owner's to change.
