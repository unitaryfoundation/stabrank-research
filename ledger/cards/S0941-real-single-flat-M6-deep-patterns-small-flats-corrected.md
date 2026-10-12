---
id: S0941
aliases: [S0941]
kind: computation
title: real single-flat spans of dimension 6 on flats of dimension <= 4 have a_max <= 5 (corrected counts) - deep patterns realise to a_max <= 2
status: deprecated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0420, S0425, S0544]
assumes: []
concludes: []
related: [S0545, S0426, S0424, S0131, S1100]
proofs: [attacks/round29-depth/17-referee-r28-01.md, attacks/round28-amax/01-adversary.md, scripts/r29_17_gl4.py, scripts/r29_17_f23.py]
referees: []
superseded_by: S1100
tags: [exchange-depth, a-max, single-flat, thin-patterns, computation, round29]
lean:
statement_sha: 6aa0359c21e53de0
---

## Statement

Let $V$ be spanned by $6$ independent real Clifford phases $(-1)^{q_l}\mathbf 1_A$ on one flat $A$ with $\dim A\le4$. Then $a_{\max}(V)\le5<2\log_26$. More precisely, with $P\subseteq\mathbb F_2^5$ the realised pattern set and $\epsilon(P)$ the exponent of $L_V/L_B$: the pattern sets with $\epsilon(P)\ge6$ are exactly $921$ sets (containing $0$) of sizes $6,7,8$ in $23$ classes up to column permutation, and all others have $\epsilon(P)\le5$; every family realising a deep set on $\mathbb F_2^3$ ($10416$ families) has $a_{\max}=0$, and on $\mathbb F_2^4$ ($186172$ families, the first projected phase reduced to $\mathrm{GL}(4,2)$-orbit representatives) $a_{\max}\in\{0,2\}$, with $a_{\max}=2$ only for $|P|\in\{7,8\}$.

## Description

Corrected replacement of [[S0545]], whose Statement gave the count $151276$ "up to $\mathrm{AGL}(4,2)$ on the first phase". That count came from an incomplete enumeration: fixing $P$ exactly allows only $\mathrm{GL}(4,2)$ on the first projected phase $q_a$, and two of its six orbits on the $1023$ nonzero quadratics with $q(0)=0$ (sizes $168$, $35$; $6$ and $4$ zeros) were never run. They add $34896$ realisations, including all realisations of four $6$-row classes reported empty, and no new value of $a_{\max}$. Proof: $a_{\max}\le\epsilon(P)$ (matrix ceiling, [[S0420]]); $\epsilon$ is non-increasing in $P$, so the deep sets are found among sizes $6$ to $8$ plus the $9$-point extensions of deep $8$-sets (none deep). Deep realisations are then enumerated: on $\mathbb F_2^3$ all $\binom{63}{5}$ families; on $\mathbb F_2^4$, per column-permutation class, a coordinate triple on which $P$ is injective, $q_a$ over the six $\mathrm{GL}(4,2)$-orbit representatives (round 28's four plus two), $q_b$ over all, $q_c$ vectorised, the rest forced. The two classes without an injective triple (J and K, the same spans after a change of reference phase) have $a_{\max}\le2$ on $\dim A\le4$ by [[S0544]](d). Every value is exact (`sigma_and_amax`).

Status: `proved`, not refereed. Round 29 route 17 checked round 28's part and wrote the $34896$-family supplement and this card; it cannot referee its own supplement, which needs a second agent.

## Evidence

- Deep sets and the $\mathbb F_2^3$ part, recomputed independently: `scripts/r29_17_eps.py` (921, sizes $546/315/60$, $23$ classes, $4592$ translates); `scripts/r29_17_f23.py`, log `attacks/round29-depth/logs/r29_17_f23.log` (10416 families, all $a_{\max}=0$).
- $\mathbb F_2^4$: round 28's run, `scripts/r28_01_realM6_thin.py 4`, log `attacks/round28-amax/logs/r28_01_realM6_thin_n4.log` ($151276$, four orbits); supplement `scripts/r29_17_gl4.py run`, log `attacks/round29-depth/logs/r29_17_gl4.log` ($34896$: $|P|=6$: $2736$ at $0$; $|P|=7$: $11232$ at $0$, $840$ at $2$; $|P|=8$: $10368$ at $0$, $9720$ at $2$); orbit table `scripts/r29_17_gl4.py orbits`.
- Analysis: `attacks/round29-depth/17-referee-r28-01.md` Sections 2 (S0545) and 4.

## History

- 2026-10-10 created in round 29 route 17 as the corrected replacement of S0545.
- 2026-10-10 refereed by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 4): **Wrong as stated in two clauses; status left `proved`.** Confirmed with independent code: the 921 deep sets and 23 classes; the $\mathbb F_2^3$ part (10416 families, all $a_{\max}=0$); and, by a complete enumeration of all quadratic maps onto the class representatives on $\mathbb F_2^4$, the per-class counts of rounds 28 and 29 for the 21 classes with an injective triple (total $186172$, 0 mismatches). The defect concerns the classes J and K, which have no injective triple. Each is realised on $\mathbb F_2^4$, by $309120$ maps ($5352$ after the same $\mathrm{GL}(4,2)$ reduction on coordinate $0$), and J has realisations with $a_{\max}=2$ ($1896$ of the $5352$, `scripts/r29_25_jk.py 0 3`). So "$186172$ families" omits J and K, and "$a_{\max}=2$ only for $|P|\in\{7,8\}$" is false. The bounds $a_{\max}\le5$ and $a_{\max}\in\{0,2\}$ survive, because [[S0544]](d) covers J and K. Replacement S1100 proposed in `attacks/round29-depth/cards-25/`.
