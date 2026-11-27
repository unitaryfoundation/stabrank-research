---
id: S1100
aliases: [S1100]
kind: computation
title: real single-flat spans of dimension 6 on flats of dimension <= 4 have a_max <= 5 - all 23 deep classes realised on F_2^4, every realisation has a_max in {0,2}
status: proved
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0420, S0544, S4180]
assumes: []
concludes: []
related: [S0941, S0545, S0426, S0424, S0131, S0425]
proofs: [attacks/round29-depth/25-referee-wave.md, attacks/round29-depth/17-referee-r28-01.md, attacks/round28-amax/01-adversary.md, scripts/r29_25_f24.py, scripts/r29_25_jk.py, scripts/r29_25_f23.py, scripts/r29_25_deep.py]
referees: []
superseded_by:
tags: [exchange-depth, a-max, single-flat, thin-patterns, computation, round29]
statement_sha: 23afd629e2164761
---

## Statement

Let $V$ be spanned by $6$ independent real Clifford phases $(-1)^{q_l}\mathbf 1_A$ on one flat $A$ with $\dim A\le4$, normalised (after a common real Clifford factor and signs) to $q_1=0$, $q_l(0)=0$, and let $P\subseteq\mathbb F_2^5$ be the realised pattern set and $\epsilon(P)$ the exponent of $L_V/L_B$. Then $a_{\max}(V)\le5<2\log_26$. More precisely: the pattern sets with $\epsilon(P)\ge6$ are exactly $921$ sets (containing $0$) of sizes $6,7,8$ in $23$ classes up to column permutation, and all others have $\epsilon(P)\le5$; on $\mathbb F_2^3$ exactly $10416$ families have a deep image, all with $a_{\max}=0$; on $\mathbb F_2^4$ all $23$ classes are realised ($26171460$ quadratic maps $\Phi=(q_2,\dots,q_6)$ with $\Phi(0)=0$ onto the $23$ class representatives), every realisation has $a_{\max}\in\{0,2\}$, and $a_{\max}=2$ occurs for $|P|=6$, $7$ and $8$.

## Description

Corrected replacement of [[S0941]], whose Statement omits the two classes without an injective $3$-coordinate projection (J, the $J-2I$ pattern of [[S0544]], and K, the same spans after a change of reference phase): its count $186172$ covers only the other $21$ classes (with the first coordinate of the first injective triple reduced to $\mathrm{GL}(4,2)$-orbit representatives), and its clause "$a_{\max}=2$ only for $|P|\in\{7,8\}$" is false, since J and K ($|P|=6$) are realised on $\mathbb F_2^4$ ($309120$ maps each, $5352$ after the same reduction on coordinate $0$) and some of those realisations have $a_{\max}=2$. The bound $a_{\max}\le2$ for J and K was already proved in [[S0544]](d); the conclusions $a_{\max}\le5$ and $a_{\max}\in\{0,2\}$ on $\dim A\le4$ survive. Proof: $a_{\max}\le\epsilon(P)$ ([[S0420]]); deep sets by seed-and-extend; $\mathbb F_2^3$: free parametrisation by the values on $e_i$, $e_i+e_j$, $a_{\max}=0$ by the $\rho_2$ criterion of [[S0103]]; $\mathbb F_2^4$: complete enumeration of the maps onto each class representative (values on $e_i$, $e_i+e_j$ free, the rest forced by degree $\le2$), whose counts reproduce the per-class totals of rounds 28 and 29 for all $21$ classes with an injective triple after the orbit normalisation; $a_{\max}$ for those from the complete runs of rounds 28/29 (every value exact, `sigma_and_amax`), for J and K from all $2\times5352$ $\mathrm{GL}(4,2)$-reduced realisations (exact), $a_{\max}$ being invariant under $\mathrm{GL}(4,2)$.

## Evidence

- `attacks/round29-depth/25-referee-wave.md` Sections 4 and 5; logs `attacks/round29-depth/logs/r29_25_f24.log`, `attacks/round29-depth/logs/r29_25_jk.log`.
- Round 28 run `attacks/round28-amax/logs/r28_01_realM6_thin_n4.log`, round 29 supplement `attacks/round29-depth/logs/r29_17_gl4.log`.

## History

- 2026-10-10 proposed by round 29 route 25 (referee wave) as the replacement of S0941; id from route 25's block S1100 to S1119. Needs a referee other than route 25 for the J/K part.
- 2026-10-30 Edge S0103 re-pointed to S4180: only the $\rho_2$ criterion for $a_{\max}=0$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
