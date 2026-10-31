# P07 report: corank-1 classification at M=7

Agent P07, round 38, 2026-10-31. Proofs in `attacks/round38-prove/P07-note.md`. New cards S4380-S4383 in `attacks/round38-prove/cards-P07/`; ids S4384-S4389 unused.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S3400 | B | S4381, with S4380, S4382 | Orbit count false; six of 15 "realisable" profiles have no realisation; Class I closure rests on stated S2904(2). Profile list and clause 2 hold. |
| S3404 | A | S3404 | Clauses 1-3 direct. Clause 4 vacuous: S3789 excludes the profile. "Realisable" is wrong for six of nine, a label only. |
| S3405 | A | S3405 | Clause 1 by new $k\le3$ lemma. Alignment locus proved flat or empty. Printed "$R\subset\varpi^6R$" is a slip. |

## New cards

- S4380: exactly 21 absolute profiles, by hand: reduction to S3788 for zero coordinates, then 116 full-support multisets disposed of one by one. This replaces the enumeration that never ran.
- S4381: exactly nine profiles are realisable: $(0^5,1^2)$, $(0^3,1^4)$, $(0^2,1^4,2)$, $(0,1^6)$, $(0,1^4,2^2)$, $(1^6,2)$, $(1^5,2,3)$, $(1^4,2^3)$, $(1^3,2^3,3)$. Hence $\max|w_l|\le3$, $L^1\le12$. Route 08 Table 1 is wrong on six entries; its script only tested the six with $|Q_w|\le7$, and only on $\mathbb F_2^3$.
- S4382: Smith exponents at most 2 unless the weight is 2 or 4.
- S4383: $a_{\max}(V)\le6$ on the three realisable Class II profiles. So all of S3404's regime is closed unconditionally.

## Main points for the referee

- Ten full-support profiles die by Reed-Muller density: at most four disjoint non-empty sets with degree $\le2$ indicators (note section 1). S3789 is the $M=6$ case and removes two more.
- Lemma 4.3: $F_*$ is flat because the four level sets of $(u',v')$ are codimension-2 flats, and $T_1=\varepsilon g$ on $L_{00}$. The route's citation of S2904(1) is not used.
- Weight-7 alignment is impossible: $\tau_1\equiv1$ forces $x\in K$.

## Still open (D)

None of the three cards.

## Flags not chased

1. S3401 lists S3400 in `uses`. Deprecating S3400 taints it unless the edge is dropped. Its proof does not use the table, and S4380 cites S3401(2), so the edge would otherwise be a cycle. Its Statement's "14 of the 15 Class II profiles" is stale.
2. The corank-1 regime at $M=7$ is still open in three places: Class I weight 4 with $\epsilon(A_6)=6$ (S3795 needs $\varpi^4c'\in R^M$), weight 2 with the input of S3794 underived, and Class III at $\epsilon_0=2$. For $(1^6,2)$ one computes $k=2^{c-1}$ with $c$ the number of components of the 6-edge row graph, so $\epsilon_0=2$ there means the taken rows form two blocks of three columns. Not carded.
3. Lemma 9.1 of `attacks/round35-repair/W2-A-note.md` has no card of its own. S4383 reproves the case it needs.
4. S3406 (M=8) was not read against these results. The density method should cut its profile list too.
