---
id: S42264
aliases: [S42264]
kind: theorem
title: counting bound with checks - m products and c two-way checks accept at most 3^m 2^c 2^r points of B(K,r); Q CHECK needs cost at least 0.014539 - 0.028 eps
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42086-and-count-ball
uses: [S42088]
related: [S42262, S42263, S42086]
proofs: [attacks/auto-S42086-and-count-ball/README.md#03-weighted-check]
referees: [attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265]
tags: [T-count, barrier]
statement_sha: 70f254251c5ea971
---

## Statement

If a nondeterministic XOR-AND circuit (as in [[S42086]]) with $m$ product gates that are not checks and $c$ checks (as in [[S42262]]) accepts a set $S\subseteq\{x\in\mathbb F_2^K:|x|\le r\}$, then $|S|\le3^m2^c2^r$. Consequently constants $(a,b,\varepsilon)$ that answer [[S42262]] satisfy $a\log_23+b\ge h(\rho)-\rho-\varepsilon$ with $\rho=\lim t_K/K$, so $0.056a+0.028b\ge0.028(h(\rho)-\rho-\varepsilon)$, numerically $\ge0.014539-0.028\varepsilon$.

## Description

Proposition 6 of the proof file, the argument of [[S42088]] with one change: at a check only the two affine pieces $\{a_k=0\}$ and $\{a_k=1,b_k=0\}$ survive. With $h(\rho)-\rho=0.51925646$ ([[S42088]]): a non-check product buys $\log_23$ bits of branching for $0.056$, a check one bit for $0.028$, so the cheapest admissible cost is check-only. The window left open at $\varepsilon=0$ is $0.014539\le0.014\tau<0.02298134$, wider than the $0.018346$ floor of [[S42086]].

## Evidence

`attacks/auto-S42086-and-count-ball/README.md#03-weighted-check`, Proposition 6.

## History

- 2026-12-02 Proved by agent D (pull request 44); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265`), fresh-context subagent: Correct (the piece $a_k=b_k=1$ has $z_k=1$ and is rejected, so a check gives two pieces; numerics $0.51925646$, $0.014539$, $0.820762$, $0.018346$ recomputed). No issues. Status set to refereed.
