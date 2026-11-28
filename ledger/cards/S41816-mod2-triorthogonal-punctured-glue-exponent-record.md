---
id: S41816
aliases: [S41816]
kind: theorem
title: Mod-2 triorthogonal p=9 punctured-glue gives exact T-rank exponent at least 145521018466/10809760770219
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0001, S0300, S41808, S41813, S41814]
related: [S0023, S41570, S41809, S41810, S41815, S41817]
proofs: [attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md, attacks/round66-exponent-push/verify_line31.py]
referees: [attacks/round66-exponent-push/33-referee1-line31-all-time-records.md, attacks/round66-exponent-push/34-referee2-line31-all-time-records.md]
tags: [T-state, lower-bound, exponent, spectral-point, coding, round66]
statement_sha: 137c2c731366591c
---

## Statement

For $c_2 = 145{,}521{,}018{,}466 / 10{,}809{,}760{,}770{,}219 = 0.013462001755\ldots > 0.0134620017$, the exact complex stabilizer rank obeys
$$
\chi\bigl(|T\rangle^{\otimes n}\bigr) \;\ge\; 2^{c_2 n} \qquad \text{for every integer } n\ge 1.
$$
Equivalently $c_T \ge c_2$ in the notation of [[S0300]].

## Description

Combines the mod-2 self-triorthogonal rate formula [[S41813]] with the $p=9$ joint punctured-glue construction and exact single-orbit $F_3\sqcup\{x^*\}$ exclusion [[S41814]] on inner code $\mathrm{RM}(2,7)$ ([[S41808]]) and outer glue code $B_0 = \mathrm{Rep}_2^{\oplus (9 N_0/2)}$ (the unique rate-$1/2$ mod-2 self-triorthogonal code). Certified via an exact 25-box rational 1D saddle-point bound with zero floating-point steps.

Raises the project's certified lower bound on $c_T$ by $+0.0000745960$ above [[S41809]] ($0.0133874057$), recovering $>98.1\%$ of the gap to $\mathrm{RM}(2,7)$'s single-block ceiling $0.01346344$. *(Also includes the intermediate $p=7 < d^\perp(\mathrm{RM}(2,7))=8$ certified record $c_T \ge 792{,}932{,}668{,}080 / 58{,}938{,}539{,}436{,}997 > 0.0134535513$ using joint $\frac{4}{5}\mathrm{Rep}_2 + \frac{1}{5}\mathrm{RM}(1,4)$ glue, and Line 11 Cert 2 `25468775397/1893904114669 > 0.0134477639`.)*

## Evidence

Certified with zero floating-point inequalities in `attacks/round66-exponent-push/verify_line31.py` (Cert 3, runs in $<4\text{s}$, $0.08\text{ GiB}$ RSS, exit 0) and proved in `attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md`. Independently verified from scratch by two independent referees (`attacks/round66-exponent-push/33-referee1-line31-all-time-records.md` and `attacks/round66-exponent-push/34-referee2-line31-all-time-records.md`), including exhaustive $2^{29}$ `RM(2,7)` checks of all 68 orbit-exclusion entries on two distinct orbit representatives.

## History

- 2026-11-28 Adopted double-refereed all-time exact-rational record $c_T \ge 145521018466/10809760770219$.
