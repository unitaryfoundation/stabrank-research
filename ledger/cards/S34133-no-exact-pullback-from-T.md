---
id: S34133
aliases: [S34133]
kind: proposition
title: field obstruction, no stabilizer postselection map sends a Q(i)-rational vector to a nonzero multiple of T^(x)m, m >= 1
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S0302]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/56-referee-47.md]
superseded_by:
tags: [T-state, Dicke, transfer, barrier]
lean:
statement_sha: 29958b2c04a9cf41
---

## Statement

Let $\Lambda$ be any composition of Clifford unitaries, appended $|0\rangle$ qubits, single-qubit postselections $\langle0|$ or $\langle1|$, Hermitian Pauli projectors $\frac12(1\pm P)$, and nonzero scalars. If $v$ has all entries in $\mathbb Q(i)$, then $\Lambda v$ is not a nonzero multiple of $C\,T^{\otimes m}$ for any $m\ge1$ and any Clifford unitary $C$.

## Description

Up to the scalar and a factor $2^{-h/2}$, $\Lambda$ has entries in $\mathbb Q(i)$, so $\Lambda v$ has all amplitude ratios in $\mathbb Q(i)$. $T^{\otimes m}$ has the ratio $e^{i\pi/4}\notin\mathbb Q(i)$, and Clifford images reduce to this case. Hence $D^n_k$, which has integer amplitudes, cannot be converted exactly to $T$ states by the operations of [[S0302]], and the published lower bounds for $T^{\otimes m}$ do not transfer back to Dicke layers. The argument is about the field of definition, not about valuations.

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C4.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/56-referee-47.md (fixes listed there).
