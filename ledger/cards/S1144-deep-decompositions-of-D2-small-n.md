---
id: S1144
aliases: [S1144]
kind: computation
title: exactly verified decompositions of 1_{Lambda_2} with lattice depth 4 - 5, 6, 6 pieces at n = 5, 6, 7 (shallow optimum 2, 3, 5 or 6; the n = 7 one is rigid and matches chi(D^7_2) <= 6); 7 pieces at n = 8
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S0101, S0371, S0940, S1141, S4220]
related: [S0721, S0722, S0726, S0727, S0381, S0346, S1142]
proofs: [attacks/round29-depth/27-cheap-deep-layers.md, scripts/r29_27_glue.py, scripts/r29_27_verify.py]
referees: [attacks/round29-depth/33-referee-27.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, computation]
lean:
statement_sha: 4afbab70ca0a0866
---

## Statement

There are stabilizer decompositions of $\mathbf 1_{\Lambda_2}$ whose span $V$ has $e^{\min}(V,\mathbf 1_{\Lambda_2})=4$ with $5$ pieces on $5$ qubits (rigid span, $|\Sigma(V)|=5$, exponents $[0,0,2,2,4]$), $6$ pieces on $6$ qubits and $6$ pieces on $7$ qubits (rigid spans, $|\Sigma(V)|=6$, exponents $[0,0,0,2,2,4]$), and $7$ pieces on $8$ qubits ($|\Sigma(V)|=11$, exponents $[0,0,0,0,2,2,4]$). Every span containing $\mathbf 1_{\Lambda_2}$ with $e^{\min}\ge4$ has dimension $\ge4$ for $n=5,6$ and $\ge5$ for $n=7,8$.

## Description

Ground truth for the round-29 question "can deep structures buy pieces" at small $n$. They do not buy any here. At $n=5,6$ the best deep decompositions found cost $3$ more pieces than the unique shallow optimum ($\chi=2,3$, [[S0371]]); the proved extra cost is only $\ge2$ and $\ge1$. At $n=7$ a deep decomposition matches the best known bound $\chi(D^7_2)\le6$: on $E_7$ two quadrics have a cell that is exactly $18$ of the $21$ edges, giving $4$ pieces at depth $4$ plus a pair and a point. Its span is rigid and has dimension $6$, so if $\chi(D^7_2)=6$ it is a rank-attaining span of a layer with $e^{\min}(V,t)=4$, next to the depth-$2$ witness of [[S0726]]; since $e^{\min}(t)$ is the minimum over rank-attaining spans, $e^{\min}(t)\le2$ and [[S0727]] are unaffected. At $n=8$ the best found costs $7$ against $\chi\le6$ (two quadrics on $E_8$, a cell with $25$ edges and $3$ extras, three pairs). The glued construction gives $11$. Constructions: (i) gluing ([[S1141]]): $D^{n-1}_2$ on $\{x_{n-1}=0\}$, the affinely independent five-point cell of $V_4$ ([[S0940]]) pushed into $R=\{x_{n-1}=1,\ x_0+\dots+x_4=1\}$, remaining points in pairs ($n=6,7,8$); (ii) single-flat real character families $(-1)^{\sigma\cdot(q_1,q_2)}\mathbf 1_{\mathbb F_2^n}$ with $|C|$ odd plus two-point corrections, found by annealing and verified exactly. At $n=5$: $q_1=x_0x_3+x_1+x_1x_2+x_1x_4+x_2x_3+x_4+1$, $q_2=x_0+x_1+x_2x_3+x_2x_4+x_3+x_4+1$; the cell $\{q_1=0,q_2=1\}$ is $8$ of the $10$ edges and nothing else, and one two-point state adds the last two edges. At $n=6$: $6$ pieces on $A=\mathbb F_2^6$ and on $A=E_6$. At $n=7$: $6$ pieces on $A=E_7$ (Computed 4.3 of the route file). The lower bounds: $a_{\max}\le2$ in dimension $\le3$ ([[S0183]]) and $\chi(D^n_2)\ge5$ at $n=7,8$. No $5$-piece deep decomposition appeared at $n=6$ and no $4$-piece one at $n=5$ (route file Section 4), so $f_4(5)\in\{4,5\}$ and $f_4(6)\in\{4,5,6\}$.

## Evidence

- Route file Section 4 (Computed 3.3, 4.1, 4.2, 4.3, summary table). Annealer records are re-verified on the laptop by `uv run --with numpy python scripts/r29_27_verify.py - '<json>' amax` (JSON lines in the box logs `r29_27_deep_n5F.log`, `r29_27_deep_n6F.log`, `r29_27_deep_n6E.log`, `r29_27_deep_n7E.log`, `r29_27_deep_n8E.log`).
- `uv run --with numpy python scripts/r29_27_glue.py gadgets v4n6 v4n7 chain1n7 amax`: exact identities, $\Sigma$, exponents, $e^{\min}=4$ at $(6,6)$, $(7,8)$, $(7,10)$.
- `uv run --with numpy python scripts/r29_27_verify.py - '<json>' amax` on the $n=5$, $n=6$ records (box logs `r29_27_deep_n5F.log`, `r29_27_deep_n6F.log`).
- $n=8$: identity exact (`r29_27_glue.py v4n8`), $e^{\min}\ge4$ by [[S1141]], and exactly $K=12$, $|\Sigma|=11$, exponents $[0^7,2,2,2,4]$, $e^{\min}=4$ (box: `python3 -u scripts/r29_27_glue.py v4n8 amax`, log `~/stabrank-research/logs/r29_27_glue_v4n8.log`, peak RSS about 17 GB).

## History

- 2026-10-10 created in round 29 by route 27.
- 2026-10-10 refereed Correct after fixes by round 29 route 33 (`attacks/round29-depth/33-referee-27.md`, S1144): all four instances ($n=5$ from the stated polynomials; $n=6,7,8$ from the first DEEP lines of `r29_27_deep_n6F.log`, `_n7E.log`, `_n8E.log`) rebuilt with own code (`scripts/r29_33_deep.py n5 n6 n7 n8`): identity exact, every piece a stabilizer state, $\Sigma$ by the atom-flat enumerator, $e^{\min}=4$ by brute force over all bases, profiles as stated. Lower bounds via S0183, S0371 checked; the $n=7$ conditional is consistent with S0727. Description fixes: "cost 3 more" now "the best found costs 3 more" (proved extra $\ge2$, $\ge1$); rank-attainment of the $n=7$ span comes from $\dim V=6$, not rigidity. `uses` + S0101. Status set to refereed.
- 2026-10-31 Edge S0183 re-pointed to S4220: the lower bounds use only $a_{\max}\le2$ in dimension at most 3; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
