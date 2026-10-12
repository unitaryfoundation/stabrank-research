---
id: S1304
aliases: [S1304]
kind: computation
title: pi-adic depth of the known optimal T-state decompositions - n=2 (unique) 0, n=3 (all 16) 3, n=5 and n=6 (QPG-derived) 2, n=7 rank 9 (SA and recursion) 5
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0005, S0011, S0013, S0014, S0100, S0101, S1300, S1301]
assumes: []
concludes: []
related: [S0726, S1305, S1306, S1308, S1309]
proofs: [attacks/round29-depth/35-tstate-depth.md, scripts/r29_35_enum3.py, scripts/r29_35_big.py]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, T-state, computation, ground-truth]
lean:
statement_sha: 5276b147354922c0
---

## Statement

With [[S1300]] (rays counted in the span $V$ of the decomposition; exponents are those of $L_V/L_S(V)$ over $R$, the $\pi$-adic ones being twice these by [[S1301]]):
- $n=2$, the unique optimal decomposition: $2$ rays, exponents $[0,0]$, $e^{\min}_\pi=0$.
- $n=3$, all $16$ optimal decompositions: $16$ distinct spans, each with exactly $3$ rays, exponents $[0,0,2]$, $e^{\min}_\pi(V,t_3)=d_\pi=3$ ($\varpi$-depths of $(t^+,t^-)$: $(2,2)$, parity bit $1$). So $e^{\min}_\pi(t_3)=3$.
- $n=5$, rank $6$: the recursion $\langle\mathrm{cat}_2|(T\otimes\mathrm{cat}_6)$ and the restrictions $x_1\in\{0,1\}$ of the QPG decomposition of $t_6$ span a space with $18$ rays and $3375$ stabilizer bases, of $\pi$-depths $2$ ($1215$ bases, among them all $729$ lattice-maximal ones), $3$ ($1320$) and $5$ ($840$), so $e^{\min}_\pi=2$; the restrictions $x_2\in\{0,1\}$ give $10$ rays, $15$ bases, all depth $2$; the $16$ products (optimal $T^{\otimes3}$) $\otimes$ ($T^{\otimes2}$) give $6$ rays, depth $3$. All exponents $[0^4,2,2]$. So $e^{\min}_\pi(t_5)\le2$.
- $n=6$, rank $6$: the cat-adapted QPG decomposition and the recursion $\langle\mathrm{cat}_2|(T^{\otimes2}\otimes\mathrm{cat}_6)$: $6$ rays, exponents $[0^4,2,2]$, $e^{\min}_\pi=2$. So $e^{\min}_\pi(t_6)\le2$.
- $n=7$, rank $9$ ($\chi(T^{\otimes7})\in[7,9]$): the round-11 SA decomposition: $9$ rays, exponents $[0^5,1,2,2,3]$, $e^{\min}_\pi=5$; the $16$ recursions $\langle\mathrm{cat}_2|(T^{\otimes3}[k]\otimes\mathrm{cat}_6)$: $9$ rays, exponents $[0^4,2^4,4]$, $e^{\min}_\pi=5$.

## Description

Ground truth on the project's actual target, orthogonal to the layer data of [[S0726]]. The depth of rank-attaining decompositions of $T^{\otimes n}$ is small and not monotone ($0,0,3,\le2,\le2$ for $n=1,2,3,5,6$, with the $n=4$ values in S1305); there is no sign of the growth $n$ (in $\pi$-units) that full-support decompositions are forced to have ([[S1303]], demo D). Odd depths occur ($3$, $5$), produced by the parity bit of [[S1301]](c); the $T^{\otimes7}$ SA span even has an odd $R$-exponent $1$ (non-real span). Every span here except the $n=5$ ones has exactly $\dim V$ rays, so $e^{\min}_\pi(V,t)$ equals the presented depth; the $18$-ray span shows the same basis-dependence as the $n=4$ eight-ray spans (presented depths $2,3,5$, the odd ones with parity bit $1$). The QPG recursion attains the bound of [[S1308]] at $n=5$ and $n=7$. The two $n=6$ constructions give the same span: $\langle\mathrm{cat}_2|$ applied to $(|00\rangle+i|11\rangle)\otimes s$ returns $s$ and to $(|01\rangle+|10\rangle)\otimes s$ returns $C_1s$, so the recursion span is $\mathrm{span}\{s_j,C_1s_j\}$. Completeness: the $n=3$ list (16) is reproduced by two independent exhaustive float searches with exact verification (route 35 and route 48); $n=5,6,7$ are not complete lists. The $n=7$ values $e^{\min}_\pi=5$ rest on the ray counts ($9$) of `sigma_and_amax`. Not covered: the SA-found mixed-lift decompositions of $T^{\otimes5}$, $T^{\otimes6}$ (round 11; never stored), so the $n=5,6$ values are upper bounds for $e^{\min}_\pi(t_n)$.

## Evidence

Route file Computed 2.2 to 2.7: `uv run --with numpy python scripts/r29_35_enum3.py`, `uv run --with numpy python scripts/r29_35_big.py t5|t6`; on the box `python3 -u scripts/r29_35_big.py t7sa|t7rec` (logs `~/stabrank-research/logs/r29_35_t7sa.log`, `r29_35_t7rec.log`). Exact arithmetic throughout; $e^{\min}_\pi$ by enumerating all bases inside $\Sigma(V)$ and independently by the lattice formula (an $R$-basis of $L_S(V)$ by valuation-pivoted elimination); both agree everywhere. Referee re-derivations (route 48): `scripts/r29_48_n3.py`, `scripts/r29_48_cat.py`, `scripts/r29_48_t7.py` (own exact code), `scripts/r29_48_t5r.py rec|q1` (basis-depth counts at $n=5$), logs in `attacks/round29-depth/logs/r29_48_*.log`.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct after a fix by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1304, Commands 1-4, 7-12): $n=2,3,6$ and the cat-adapted $n=6$ span re-derived with own exact code (second exhaustive $n=3$ search: same 16 spans); $n=7$ SA presented data ($d_\pi=5$, $\delta=1$, $L_V/L_B$ exponents) re-derived, ray counts from the box logs; $n=5$ re-run of route 35's code. Statement fix (unbuilt card): old "span a space with $18$ rays and $3375$ stabilizer bases, all of $\pi$-depth $2$;" is false (route 35's script printed only the minimum); new text gives the distribution $2$ ($1215$, all $729$ lattice-maximal), $3$ ($1320$), $5$ ($840$), from `scripts/r29_48_t5r.py rec`. The 10-ray claim (15 bases, all depth 2) checked. Description extended (the two $n=6$ spans coincide; completeness per $n$). Status set to refereed.
