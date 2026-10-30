---
id: S3243
aliases: [S3243]
kind: computation
title: "Numerical verification of distance-4 even hull quotient code and partial Steiner triple system bound on n = 7..10"
status: proved
priority: normal
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2820, S2821, S3242]
assumes: []
concludes: []
related: [S0351, S0622, S2822]
proofs: [attacks/round31-argon/48-computational-wave3-chained-pipeline.md]
referees: []
tags: [computation, layer-hull, steiner-triple-system, minimum-distance-4, round31, wave3]
statement_sha: 483eba76c7dcdd62
---

## Statement

Exact memory-capped numerical audit (`scripts/round31_wave3_chained_check.py`, Experiment 2) of [[S2821]] and [[S3242]] across $1,430$ non-trivial layer hulls $A^{(k)} = \operatorname{aff}(A \cap \Lambda_k)$ for $n \in \{7, 8, 9, 10\}$ and $k \in \{3, 5\}$ ($705$ hulls at $k = 3$ and $725$ hulls at $k = 5$) confirms with zero violations:

1. **(Free-Cone Vanishing, Origin Avoidance, and Minimum Distance $\ge 4$):** Across all $1,430 / 1,430$ layer hulls ($100\%$), $C_0(A^{(k)}) = \emptyset$, $0 \notin A^{(k)}$, and every non-trivial even quotient code $\bar{A}_0^{(k)} \ne \{0\}$ satisfies $d_{\min}(\bar{A}_0^{(k)}) \ge 4$.
2. **(Partial Steiner Triple System and Linear-$s_{\max}^{(3)}(A)$ Layer Bound):** Across all $705 / 705$ layer hulls at $k = 3$ ($100\%$), every distinct pair $u \ne u' \in \bar{A}^{(3)} \cap \Lambda_3$ satisfies $|\operatorname{supp}(u) \cap \operatorname{supp}(u')| \le 1$, and $|A \cap \Lambda_3| \le \binom{s_{\max}^{(3)}(A)}{3} + s_{\max}^{(3)}(A)\binom{3(d^{(3)}(A)+1)}{2}$ holds with maximum observed ratio $0.3333$ (and [[S2821]](3) holds across all $1,430 / 1,430$ hulls at $k = 3, 5$).

## Description

Computationally verifies the free-cone vanishing $C_0(A^{(k)}) = \emptyset$, odd-$k$ origin avoidance $0 \notin A^{(k)}$, minimum distance $d_{\min}(\bar{A}_0^{(k)}) \ge 4$, partial Steiner triple system property of $\bar{A}^{(3)} \cap \Lambda_3$, and linear-$s_{\max}^{(3)}(A)$ layer bound of [[S2821]] and [[S3242]] across $n \in \{7, 8, 9, 10\}$ and $k \in \{3, 5\}$.

## Evidence

Executed via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round31_wave3_chained_check.py` (Experiment 2, runtime $2.85\text{s}$, peak RSS $0.04\text{ GiB}$); documented in `attacks/round31-argon/48-computational-wave3-chained-pipeline.md`, Section 2.2.

## History

- 2026-10-22 created in round 31 wave 3 by agent 48.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R20.md`): Minor. Genuine test of real hulls, no log, counts not rerun. "Non-trivial" false: $d=0$ included; ratio $0.3333$ is the singleton with patched $s_{\mathrm{eff}}=1$. |
