# Round 36, group Z3: successors and re-pointing

Date 2026-10-30. Referee file `attacks/round36-referee/referee-N03.md`. Ids used S4100-S4104 of the block S4100-S4109. Cards in `attacks/round36-referee/cards-Z3/`, plan in `attacks/round36-referee/plan-Z3.jsonl` (36 lines). No note file: every repair is in the route files, in referee-N03, or in a card's Description.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2540 | - | - | refute | S4100 | Tail $\le D_2(d)-1$ false at $d=0,1,2$. Successor has $\le D_2(d)$, and the old tail for $d\ge3$. |
| S2541 | - | - | refute | S4101 | Clause 3 clique inclusion false on matchings; tail as S4100. Successor needs a fiber of size $\ge3$ for $\subseteq A^{(2)}$, else $\subseteq A$. |
| S2543 | - | - | refute | S4102 | Both inequalities false. Successor holds only the containment, the dimension bound and the algebraic split. |
| S2545 | - | - | refute | S4103 | $\xi=O_k(n)$ false. Clause 3 split: (a) support bound on any flat, (b) needs all terms on $A$. $O(1)$ is $O_k(1)$. |
| S2580 | - | - | refute | S4104 | $s_{\mu_4}=4$ false at $\mu_0=4,5$. Ceilings now matrix ceilings; S2149 implication removed; relative-parity sub-flats. |
| S2540 | notation $\sigma,\sigma_*$ | S2542 | re-point | S4100 | Sealed text borrows these definitions; no clause invoked. Also S2242 removed. |
| S2540 | (2), (3) counts | S2701 | re-point | S4100 | $\Lambda_2$ counts are clique and biclique counts; route reaches them through S2700's proof, whose statement omits them. |
| S2540 | $G_2(A)$, (2), (3) | S2704 | re-point | S4100 | Graph and classification named in sealed text; tail not used. |
| S2540 | none | S2820 | drop | - | N11: never invoked. |
| S2540 | none | S2821 | drop | - | N11: never invoked. |
| S2540 | none | S3043 | drop | - | Route 38 never cites it; $\Lambda_2$ counts come from S2721, S2743. |
| S2541 | definition, (1) | S2820 | re-point | S4101 | Hull and $A\cap\Lambda_k=A^{(k)}\cap\Lambda_k$; clause 1 stands. |
| S2541 | definition, (1) | S2821 | re-point | S4101 | Hull, and the support bound on $\bar A\cap\Lambda_3$; clause 1 stands. |
| S2541 | definition | S2822 | re-point | S4101 | N11: only the definition of $A^{(k)}$. |
| S2541 | definition, (1) | S2824 | re-point | S4101 | Hull only; real inputs are S2420(1), S2820(2). |
| S2541 | definition | S2840 | re-point | S4101 | N12: supplies $A^{(k)}$ only. |
| S2541 | definition | S2841 | re-point | S4101 | N12: supplies $A^{(k)}$ only. |
| S2541 | none | S2964 | drop | - | Route 34 Theorem 5.1 never cites it; sealed text defines its hulls, works through S2820, S2821. |
| S2541 | none | S3360 | drop | - | No hull in the sealed text or route 06 section 1; edge inherited from S3120. |
| S2543 | (1), both halves | S2544 | re-point, stays stated | S4102 | Low half stands. Shallow high capacity needs the false clause: real loss. |
| S2545 | (3) second inequality | S2782 | re-point | S4103 | Route 25 "S2303(2) / S2545(3)" on $F$, $W$; pull-back to a flat is (3)(a). |
| S2545 | (3) second inequality | S2882 | re-point | S4103 | Support bound on subflat $F$. |
| S2545 | none | S2962 | drop | - | Route 34 cites it only inside S2961's proof; bound comes through S3854. |
| S2545 | none | S2963 | drop | - | Same as S2962. |
| S2545 | (3) second inequality | S3020 | re-point | S4103 | Support bound on a $\rho$-term basis. |
| S2545 | (3) second inequality | S3042 | re-point | S4103 | R13's repair of "Moreover" on $Q^+$. |
| S2545 | (3) second inequality | S3163 | re-point | S4103 | $\rho$-term sum on $F$. |
| S2545 | none | S3366 | drop, stays stated | - | Route 06 Theorem 3.2 goes through S2620, S2882(1). Own Gap unchanged. |
| S2545 | comparison only | S3426 | drop, related | S4103 | Proof rests on S3421; S2545 is named only for the denominator. See flag 1. |
| S2580 | (3) display | S2150 | re-point, stays stated | S4104 | Display stands. Missing step unchanged: Hilbert bound on the overlap from sealed S2149. |
| S2580 | (1) acell ceilings | S3463 | re-point, stays stated | S4104 | Depth ceilings with true $s_{\mathbb R}$; sealed 8 at $\mu_0=8$ stays unproved. |
| S2580 | superseded_by | S2906 | move | S4104 | Refuted card; its true display moves with S2580(3). Not in my list. |
| S2580 | superseded_by | S3224 | move | S4104 | Refuted card, same chain. Not in my list. |

## `uses` corrections

Root lines leave the roots' `uses` alone, since they go refuted; each correction sits on the successor.

- S4100: S0052 gone, S1120 to `related`, S0041 added.
- S4101: S0052 gone, S0041 added, S2540 replaced by S4100.
- S4102: S1120, S1121, S1142 to `related`; S0047 not needed since $h$ is gone; S0041 added; S2541 replaced by S4101.
- S4103: S0047 gone with the false claim, S2306 to `related`, S0041 added for notation.
- S4104: S2100, S2243, S0623 gone; S0620, S0047 added; S0425, S2161, S2162, S2221 to `related` as optional sharper ceilings. No `assumes` or `concludes`, since the implication is removed.
- S2542: S2242 removed. S2240 stays: the sealed text names it, though N03 says it does not state the step; the fix is N03's repair (b).

## Real losses

1. **S2544**, already stated. The capacity $D_k(T_*)$ of a shallow high piece with $d_l^{(k)}>T_*$ rested on S2543(1), which is false. Missing step: a hull-clipped capacity bound for such pieces. N03 notes true depth does not supply it. No status change.
2. **The hull-clipped closure sum of S2543** has no replacement, so the elimination of S1142 phantom pieces is unproved. S1120 gives $D_k(d_l)$, not $D_k(d_l^{(k)})$.
3. **S2149 implies S0622, S0023**, the last sentence of S2580(3), is gone. S2150 already stated, so nothing new turns stated.
4. **$s_{\mu_4}=4$ at $\mu_0=4,5$.** The bound is now 5 at $\mu_0=4$ (S0425) and 9 at $\mu_0=5$ (formula). It raises $T_*$ by $O_k(1)$; no listed user needs the old value.

No listed user needed the $D_2-1$ tail, the matching half of S2541(3), or $\xi=O_k(n)$ (a grep of the cards finds that claim only in S2545).

## Flags not chased

1. **S3426(3)** repeats the S2545(3) wording: "$s_A\ge1$ terms share the flat". N03's $D^5_2$ example breaks the first inequality for a proper subset of the terms. Put in the plan as `doubt`; the sealed text cannot change.
2. **S3463(2)** seals $s_{\mathbb R}(m)=(0,2,4,4,6,6,8,10)$ as exact values. A $3\times3$ $\pm1$ matrix has Smith form $(1,2,2)$, so $m=3$ gives 2, and S0425 gives 4 at $m=5$. Stated, left alone.
3. **Cross-group ids.** Successors of S2624 (Z4), S2743 (Z6), S2783, S2825 (Z7) should cite S4104, S4100, S4103, not the roots. N11 says S2825 does not need S2545.
4. **Overlap with Z7** (N10, N11 corrections): the removals of S2540 on S2820, S2821 and of S2545 on S2782 may appear twice; merge them. N10 calls S2545 redundant on S2782; I re-point, since S2303(2) alone is on $\mathbb F_2^n$.
5. **S2102**: N03 says $\bar e(4)=4$ looks below the matrix ceiling 5. S4104 uses S2102 only for the Boolean identity.
6. **S2221(1)** has a partly computational proof and a round 35 flag on clause 3; S4104 cites it only as an optional input.
7. **S1142**: its level-0 piece may have $d_l^{(2)}=3$ (N03); not checked. The route-file line 165 private $D_2$ stays in place.
8. **S3360** still uses S2843, which N12 rules Wrong; another group's edge.
