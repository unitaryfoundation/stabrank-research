---
id: S41815
aliases: [S41815]
kind: theorem
title: Pure triply-even punctured-glue gives exact T-rank exponent at least 394969618368/29389606063177
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0001, S0300, S41807, S41808, S41814]
related: [S41809, S41810, S41816, S41817]
proofs: [attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md, attacks/round66-exponent-push/verify_line31.py]
referees: [attacks/round66-exponent-push/33-referee1-line31-all-time-records.md, attacks/round66-exponent-push/34-referee2-line31-all-time-records.md]
tags: [T-state, lower-bound, exponent, spectral-point, coding, round66]
statement_sha: f5a674731ecbf197
---

## Statement

For $c_1 = 394{,}969{,}618{,}368 / 29{,}389{,}606{,}063{,}177 = 0.013439091953\ldots > 0.0134390919$, obtained strictly inside the 8-divisible rate formula [[S41807]] verbatim (no new magic-state preparation theorem beyond [[S41804]]–[[S41807]]), the exact complex stabilizer rank satisfies
$$
\chi\bigl(|T\rangle^{\otimes n}\bigr) \;\ge\; 2^{c_1 n} \qquad \text{for every integer } n\ge 1.
$$
Equivalently $c_T \ge c_1$ in the notation of [[S0300]].

## Description

Applies the joint punctured-glue construction [[S41814]] with $p=4 < d^\perp(\mathrm{RM}(2,7))=8$, inner code $\mathrm{RM}(2,7)$ ([[S41808]]), outer 8-divisible glue code $B_0 = \mathrm{RM}(1,4)^{\oplus (N_0/4)}$ at $N_0 = 8\times 10^7$, block length $s=124$, $s_1=33$, $K_{\mathrm{blk}}=215$, $T_{0,\mathrm{blk}}=554$, and exact rational 1D saddle-point bounding inside [[S41807]]. Improves [[S41809]] ($0.0133874057$) by $+0.0000516862$ while remaining 100% 8-divisible, capturing $92.2\%$ of the gap to the 8-divisible `RM(2,7)` punctured-glue oracle ceiling ($0.01344343$, [[S41817]]).

*(Supersedes the intermediate Round 66 pure-`S41807` milestones from Line 02 Cert B `58732016/4386923511 = 0.0133879735...` and Line 11 Cert 1 `21793579920/1622072424733 = 0.0134356392...`.)*

## Evidence

Certified with zero floating-point inequalities in `attacks/round66-exponent-push/verify_line31.py` (Cert 1, runs in $<4\text{s}$, $0.08\text{ GiB}$ RSS, exit 0) and proved in `attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md`. Independently re-derived from scratch in exact `Fraction` arithmetic and passed by two independent referees: `attacks/round66-exponent-push/33-referee1-line31-all-time-records.md` and `attacks/round66-exponent-push/34-referee2-line31-all-time-records.md`.

## History

- 2026-11-28 Adopted double-refereed pure-`S41807` exact-rational record $c_T \ge 394969618368/29389606063177$.
