---
id: S1306
aliases: [S1306]
kind: computation
title: the QPG decomposition of cat_6 and the induced optimal decomposition of cat_7 have e_min = 1 (exponents [0,0,2] and [0^4,2,2]; 3 and 6 rays)
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0002, S0007, S0012, S0100, S0101, S1301]
assumes: []
concludes: []
related: [S0726, S0763, S1304]
proofs: [attacks/round29-depth/35-tstate-depth.md, scripts/r29_35_big.py]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, cat, T-state, computation, ground-truth]
lean:
statement_sha: 008bb196460d3daa
---

## Statement

In the unnormalised convention $\mathrm{cat}_n=t^+_n=\sum_{|x|\ \mathrm{even}}i^{|x|/2}e_x$:
$$t^+_6=2\big(|0^6\rangle-i|1^6\rangle\big)+\tfrac{i-1}2\,\mathbf 1_{\mathrm{ev}}-\tfrac{1+i}2\,(-1)^{\binom{|x|}2}\mathbf 1_{\mathrm{ev}},$$
whose span $V_6$ has exactly $3$ stabilizer rays, $L_{V_6}/L_S(V_6)\cong R/\varpi^2$ (exponents $[0,0,2]$) and $e^{\min}(V_6,t^+_6)=1$. The decomposition $t^+_7=t^+_6\otimes|0\rangle+i\,(C_1t^+_6)\otimes|1\rangle$ (six terms, optimal since $\chi(\mathrm{cat}_7)=6$) has a span with exactly $6$ rays, exponents $[0,0,0,0,2,2]$ and $e^{\min}(V_7,t^+_7)=1$.

## Description

Ground truth for the cat states that drive QPG's exponent ([[S0007]]). Coefficient valuations are $(2,-1,-1)$: the depth $1$ is odd, which is possible because the span is not real (the piece $|0^6\rangle-i|1^6\rangle$), so [[S0763]](c) does not apply; all 18 layer witnesses of [[S0726]] have $e^{\min}\in\{0,2\}$. The cat_7 identity is S1301(a) applied to the odd part ($C_1$ on the first qubit, new qubit last). By [[S1301]], these give the $\pi$-depth $2$ of the cat-adapted QPG decomposition of $T^{\otimes6}$. Only these decompositions of $\mathrm{cat}_6$, $\mathrm{cat}_7$ exist in the repository; no complete list is known, so $e^{\min}(\mathrm{cat}_m)$ itself (min over all rank-attaining spans) is only bounded above by $1$ here.

## Evidence

`uv run --with numpy python scripts/r29_35_big.py cat` (exact; rays by `sigma_and_amax` of `scripts/r26_04_amax.py`, every basis of the span enumerated); route file Computed 3.1.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1306, Command 4): identity checked exactly and by hand on the four weights; rays of $V_6$ complete (all vectors of $V_6$ are weight-symmetric, $5^4$ candidates: exactly the 3 basis rays), $\pi$-exponents $[0,0,4]$ (by hand: determinant $2$, rank $2$ mod $\varpi$); $V_7$ rays complete by restriction to the two halves (exactly 6), exponents $[0^4,4,4]$ in $\pi$-units; $e^{\min}=1$ for both (one basis each). Own code `scripts/r29_48_cat.py`. Status set to refereed.
