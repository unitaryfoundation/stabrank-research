---
id: S1487
aliases: [S1487]
kind: computation
title: approximate F2-degree of all 0/1 targets on at most 4 qubits and all symmetric ones on 5 - deg_1/8 <= 2 resp. 3 whatever chi
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0180, S1860]
related: [S1425, S1421]
proofs: [attacks/round29-depth/44-approx-degree.md]
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by:
tags: [computation, approximate-degree, exact, round29]
lean:
statement_sha: 22bcc2e1e7ea3d32
---

## Statement

Let $\deg_\epsilon(f)$ be the least degree of $p\in\mathbb F_2[x_1,\dots,x_n]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$, $x$ uniform. Over all nonzero $f:\mathbb F_2^n\to\{0,1\}$ with $n\le4$, $\max\deg_{1/16}(f)=3$, $\max\deg_{1/8}(f)=2$ and $\max\deg_{1/4}(f)=2$, the same in each class $\chi(f)\in\{2,3\}$ (for $\chi=1$: $3,2,1$); for $n=3$: $3,2,1$ for $\chi\in\{1,2\}$. Over the $62$ nonconstant symmetric $f$ on $5$ qubits, $\max\deg_{1/16}=\max\deg_{1/8}=3$ and $\max\deg_{1/4}=2$ for both $\chi=2$ and $\chi\ge3$, and $1,1,1$ for $\chi=1$.

## Description

Exhaustive: $AGL(n,2)$ classes ($10$ for $n=3$, $32$ for $n=4$), exact distances to $RM(d,n)$; $\chi\le2$ decided by the shapes of [[S0180]] with explicit sufficiency (Clifford phases cancelling on $A_1\cap A_2$), $\chi=3$ otherwise by [[S0589]], whose class list (11 classes of rank 3, sizes $5,7,7,8,9,9,10,11,11,12,13$) is reproduced independently. Reading: in this range the approximate degree is bounded by the trivial regime and does not see $\chi$; small $n$ cannot test [[S1425]].

## Evidence

`uv run --with numpy python scripts/r29_44_n4.py 3`, `... r29_44_n4.py 4`; `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_44_n5.py 5` (log `attacks/round29-depth/logs/r29_44_n5.log`). Route 44 Section 3.6.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 refereed Correct after fix by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section S1487): independent re-run `uv run --with numpy python scripts/r29_45_n4.py 3` and (watchdog) `... r29_45_n4.py 4` (log `attacks/round29-depth/logs/r29_45_n4.log`): own state enumerator (36720 states), own AGL classes, $\chi\le2$ decided by a complete finite coefficient search (not the S0180 shapes), own Reed-Muller distances; reproduces 10 resp. 32 classes, the 11 rank-3 classes of sizes $5,7,7,8,9,9,10,11,11,12,13$, and every number of the Statement. $n=5$ symmetric: degrees recomputed (`scripts/r29_45_n5sym.py`, RM(3,5) by syndromes), 0 mismatches with route 44's log; the $\chi$ labels there come from route 44's $\chi\le2$ test, which agrees with route 45's independent test on all classes for $n\le4$. Statement (unbuilt) amended: $\deg_\epsilon$ defined inline (old text began "Over all nonzero"). Frontmatter: `priority: low` (not accepted by the builder) set to `normal`. Status set to refereed.
- 2026-10-14 uses updated from S0589 to its replacement [[S1860]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
