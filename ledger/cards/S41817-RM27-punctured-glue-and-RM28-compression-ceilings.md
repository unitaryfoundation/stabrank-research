---
id: S41817
aliases: [S41817]
kind: theorem
title: Ceilings for RM(2,7) punctured-glue (< 0.0135 oracle) and RM(2,8) odd-multiplicity compression (< 0.013446)
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S41807, S41808, S41813, S41814]
related: [S41810, S41815, S41816]
proofs: [attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md, attacks/round66-exponent-push/verify_line31.py]
referees: [attacks/round66-exponent-push/33-referee1-line31-all-time-records.md, attacks/round66-exponent-push/34-referee2-line31-all-time-records.md]
tags: [T-state, barrier, coding, reed-muller, exponent, round66]
statement_sha: 83ea44f150fcb3bc
---

## Statement

1. **$\mathrm{RM}(2,7)$ punctured-glue ceilings:** For every punctured-glue code $\mathcal C_p(\mathrm{RM}(2,7); B)$ of [[S41814]] with any integer weight assignment $b$, the achievable exponent inside [[S41807]]/[[S41813]] satisfies:
   - Unconditional rate-only ceiling: $c < 0.013568$ for 8-divisible outer glues ($\rho_B\le 5/16$) and $c < 0.013613$ for mod-2 self-triorthogonal outer glues ($\rho_B\le 1/2$).
   - Block-averaged primal+dual oracle ceiling (against an idealized collision-free outer glue): $c < 0.013444$ (8-divisible) and $c < 0.013496$ (mod-2 self-triorthogonal).
   In particular, no punctured-glue construction built on inner $\mathrm{RM}(2,7)$ can reach $0.014$ ([[S41810]]).
2. **$\mathrm{RM}(2,8)$ odd-multiplicity compression ceiling:** For $\mathrm{RM}(2,8)$ ($L=256, r=37, d_2=163$), any odd-multiplicity exterior-algebra compression satisfies $t_{\max}(\mathrm{RM}(2,8)) \le \lfloor 2032/95\rfloor = 21$, forcing compressed block length $s = 256 - 2t \ge 214$ and capping its exponent at $c < 0.013446$ (strictly below [[S41816]] and [[S41810]]).

## Description

Seals the $\mathrm{RM}(2,7)$ punctured-glue and $\mathrm{RM}(2,8)$ odd-multiplicity compression tracks well below the $0.014$ goal [[S41810]]. Part 1 proves both an unconditional dimension-rate upper bound and a tight 4-line primal+dual block-averaged oracle bound showing that [[S41815]] (`0.01343909`) and [[S41816]] (`0.01346200`) already exhaust essentially the entire $\mathrm{RM}(2,7)$ punctured-glue envelope. Part 2 combines the exact $\Lambda^3(\mathbb F_2^8)$ orbit ranks $(20,32,40,48)$ with the Delsarte–Goethals $q$-Krawtchouk bound $\max_{h\neq 0}\Pr_{\mathrm{rk}(\beta)=8}[\langle h,\beta\rangle=1]=64/127$ to cap $t_{\max}(\mathrm{RM}(2,8))\le 21$.

*(Statement upper bounds use the strictly rounded-up values verified by both independent referees Lines 33 and 34: $0.01356762$, $0.01361232$, $0.01344343$, $0.01349596$, and $0.01344583$.)*

## Evidence

Proved in `attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md` (Theorems 3–4) and checked in `verify_line31.py`. Independently audited PASS WITH MINOR FIXES (numerical ceiling round-ups incorporated verbatim into the Statement above) in `33-referee1-line31-all-time-records.md` and `34-referee2-line31-all-time-records.md`.

## History

- 2026-11-28 Adopted double-refereed Round 66 barrier card for $\mathrm{RM}(2,7)$ punctured-glue and $\mathrm{RM}(2,8)$ compression ceilings.
