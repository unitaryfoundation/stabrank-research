# Round 36 Z2 report

Group Z2, id block S4090-S4099, used S4090-S4093. Roots S2420, S2421 (Wrong); Gap cards S2422, S2424, both corrected. Referee file: `attacks/round36-referee/referee-N02.md`. Proofs not in a repository file: `attacks/round36-referee/Z2-note.md`. Plan: `attacks/round36-referee/plan-Z2.jsonl`, 64 lines. Cards: `attacks/round36-referee/cards-Z2/`.

Successors: S2420 to S4090; S2421 to S4091; S2422 to S4092; S2424 to S4093. Clause numbers are kept, so sealed citations such as S2422(2) read across.

"Drop" means the edge goes: a referee says never invoked, or the route never cites the card and the card has no such step. Each user's route was searched for citations of S2420, S2421, S2422.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2420 | (1) | S2422 | deprecate | S4092 | Gap card; S4092 cites S4090(1) in clause 2. |
| S2420 | none | S2423 | drop | - | Needs $h_A(k)\le D_k(\dim A)$, which is S0047 (N02). Also drop S0065, S2140. |
| S2420 | none | S2424 | deprecate | S4093 | S2420 not needed (N02). |
| S2420 | none | S2620 | drop | - | Never invoked (N05). |
| S2420 | (1) | S2621 | re-point | S4090 | Clause 2 support count (N05). |
| S2420 | none | S2625 | drop | - | Never invoked (N05); route's parenthesis is only the definition of $D_k$. |
| S2420 | (1) | S2687 | re-point | S4090 | In-layer size of a low 3-cell. |
| S2420 | none | S2702 | drop | - | Route 21 does its own RREF on $A_{\mathrm{red}}$. |
| S2420 | none | S2727 | drop | - | $\binom{s_0}k$ is a direct count; route 22 section 7 never cites it. |
| S2420 | (1) | S2782 | re-point | S4090 | $|W\cap\Lambda_k|\le D_k(d_0)$ in route 25. |
| S2420 | (1) | S2820 | re-point | S4090 | Clause 3 on the projected flat (N11). |
| S2420 | (1) | S2824 | re-point | S4090 | Pivot bijection (N11). |
| S2420 | (1) | S2863 | re-point | S4090 | Bound on $|A_{12}\cap\Lambda_k|$ under $2^{d_{12}}\ge16D_k(d_{12})$. |
| S2420 | (1) | S2882 | re-point | S4090 | Clause 2: $|F\cap\Lambda_k|\le D_k(d)$. |
| S2420 | none | S2944 | drop | - | No layer count; clause 1 is S3800, the rest double counts. |
| S2420 | none | S2958 | drop | - | No layer count; route 33 never cites it. |
| S2420 | none | S2959 | drop | - | Its $D_k$ is the S2140 formula (route 33 line 254), a different function. |
| S2420 | none | S2962 | drop | - | $|E_0\cap\Lambda_k|=1$ replaces $D_k$; route 34 never cites it. |
| S2420 | none | S2964 | drop | - | Rests on S2962(2), S2821, S2842 (R10). |
| S2420 | (1) | S3020 | re-point | S4090 | Route 37 line 97. |
| S2420 | (1) | S3021 | re-point | S4090 | $|F\cap\Lambda_k|\le|L(F)|D_k(T_*)$. |
| S2420 | none | S3022 | drop | - | Uses S3020, S3021, S2881 only (W3-A). |
| S2420 | none | S3042 | drop | - | Singleton pin, no $D_k$; route 38 never cites it. |
| S2420 | none | S3043 | drop | - | Double counting (R13). |
| S2420 | (1) | S3124 | re-point | S4090 | Term $D_k(d_T^{(k)})$ of clause 1 (R16). |
| S2420 | (1) | S3163 | re-point | S4090 | Route 44 line 216. |
| S2420 | (1) | S3165 | re-point | S4090 | Named in sealed clause 1; route 44 line 291. |
| S2420 | none | S3240 | drop | - | R20: follows from S2761, S2621(1), S2620(1). |
| S2420 | none | S3244 | drop | - | Self-contained (R20). |
| S2420 | none | S3381 | drop | - | Route never cites it; no layer count. |
| S2420 | none | S3382 | drop | - | Route never cites it; no layer count. |
| S2420 | none | S3383 | drop | - | Route never cites it; no layer count. |
| S2420 | none | S3562 | drop | - | Route never cites it; no $D_k$. |
| S2420 | (1) | S3842 | re-point | S4090 | Named in Description. |
| S2420 | (1) | S3861 | re-point | S4090 | Named in Description. |
| S2420 | (1) | S3862 | re-point | S4090 | $|W\cap\Lambda_k|\le D_k(d_0)$. |
| S2420 | (1) | S3863 | re-point | S4090 | $2^{d-D}\le D_k(d)$. |
| S2420 | (1) | S3867 | re-point | S4090 | Support count. |
| S2420 | (1) | S3869 | re-point | S4090 | $2^{d_J}\omega\le D_k(d_J)$. |
| S2420 | (1) | S3887 | re-point | S4090 | Low leaf cost. |
| S2420 | definition | S3891 | re-point | S4090 | Sealed "$D_k$ as in S2420"; same definition. |
| S2420 | definition | S3892 | re-point | S4090 | Same. |
| S2420 | definition | S3893 | re-point | S4090 | Same. |
| S2420 | definition | S3894 | re-point | S4090 | Same. |
| S2420 | (1) | S3955 | re-point | S4090 | Pinned section of $\Lambda_{k-1}$. |
| S2420 | none | S3961 | drop | - | $\mathrm{proj}_P$ bijective is a hypothesis. |
| S2420 | (1) | S3982 | re-point | S4090 | Term $D_k(d)$ of clause 1. |
| S2420 | (1) | S3986 | re-point | S4090 | Each cell on its hull. |
| S2420 | definition | S4010 | re-point | S4090 | Sealed "$D_j$ of S2420"; same definition. |
| S2420 | (1) | S4015 | re-point | S4090 | Core-reduced flat. |
| S2420 | (1) | S4043 | re-point | S4090 | Low leaf cost. |
| S2420 | definition | S4045 | re-point | S4090 | Description only. |
| S2421 | (2), false (3) | S2422 | deprecate | S4092 | Sentence 1 needs (2), stands; "in particular" needs (3), repaired by S4091(3b). |
| S2421 | none | S2621 | drop | - | Never invoked (N05). |
| S2421 | (2), reads (3) | S2625 | re-point | S4091 | (1c). Depth $\le4$ holds only in $L_S(V_T)$; see flags. |
| S2421 | none | S2687 | drop | - | Reaches it only through S2422. |
| S2421 | setting | S2727 | re-point | S4091 | Sealed "in the setting of S2421"; rest is Reed-Muller distance. |
| S2421 | none | S2781 | drop | - | Comparison only (N10). |
| S2421 | none | S2782 | drop | - | Not invoked (N10). |
| S2421 | none | S2824 | drop | - | Never invoked (N11). |
| S2421 | none | S2882 | drop | - | Route's "S2421(1)" means Reed-Muller distance only; degree is S2620 (N14). |
| S2421 | none | S2920 | drop | - | Route 32 never cites it. |
| S2421 | none | S2921 | drop | - | Comparison only. |
| S2421 | none | S2962 | drop | - | Route 34 never cites it. |
| S2421 | none | S3020 | drop | - | Route 37 never cites it. |
| S2421 | none | S3042 | drop | - | Route 38 never cites it. |
| S2421 | none | S3240 | drop | - | R20. |
| S2421 | none | S3244 | drop | - | R20. |
| S2421 | none | S3789 | drop | - | Textbook distance of $\mathrm{RM}(2,m)$ (N16). |
| S2422 | (2) | S2687 | re-point | S4092 | Sentence on $g_T^H$; display is by W3-D-note section 5. |
| S2422 | setting | S2727 | re-point | S4092 | Sealed "in the setting of S2422". |
| S2422 | (2) | S2882 | re-point | S4092 | Clause 3 sharpens it. |
| S2422 | none | S2920 | drop | - | Comparison only. |
| S2422 | none | S2921 | drop | - | Comparison only. |
| S2422 | none | S2962 | drop | - | Comparison only. |
| S2422 | none | S3020 | drop | - | Route 37 never cites it. |
| S2422 | none | S3042 | drop | - | Route 38 never cites it. |
| S2422 | none | S3066 | drop | - | Stated card; route 39 never cites it. Outside my list. |
| S2422 | none | S3221 | drop | - | Never invoked (N10). Outside my list. |

N02's `uses` corrections: S2420 in S4090 (only S0041); S2421 in S4091 (S0100, S2100 added; S2420, S0420, S0425 out); S2422 in S4092 (S2100 added; S2240 only through S4091; S2620(2) replaces S2142 for $P_T^{\ne0}$); S2423 has its own line; S2424 in S4093 (S2100, S0047 added; S2243, S2260, S2420, S0425, S0420, S2102 out; S0622 in `related`, see flag 4).

## Real losses

None. No live user needed a false clause.

- First display of S2420(2) at $d\le T_*$: no user. Every user takes clause 1, or only the definition of $D_k$.
- S2421(3): only S2422 (repaired by S4091(3b)) and S2625(1c) (below).
- S2424 at $\mu_0=4$: $T_*$ grows by at most $\lceil k/2\rceil$. The rate in clause 3 keeps its form.
- S2422 "in particular": it gains an explicit band hypothesis and uses $\bar s(4)\ge5$. No live user in this list cites it.

## Flags not chased

1. **Other groups' successors.** Any new card listing S2420, S2421, S2422 or S2424 in `uses` must list S4090, S4091, S4092, S4093 instead. None does so yet in the `cards-Z*` files I could see. Roots affected: S2623, S2624, S2644 (Z4), S2685 (Z5), S2742, S2762, S2763 (Z6), S2783, S2784, S2825 (Z7), S2844, S2862, S2865 (Z8), S2888 (Z9). The successor of S2624 should recheck any $\mu_0=4$ exponent.
2. **Corrections that add these cards.** N17 says S4031 needs S2420 (support form), and N07 says S2800 invokes S2420, S2421. Use S4090, S4091. Neither card is in my batch, and neither has a line here.
3. **S2625(1c).** The route proves it by S2421(2)-(3) with $a_{\max}\le2$, the false reading. As sealed, "depth $\le4$" is true only in $L_S(V_T)$ (S4091(3a) with S0183), and those pieces may leave $A_{123}$. On $A_{123}$ itself S4091(3b) gives depth $\le2+s(3)\le5$, which is still $\le e_*=5$ at $\mu_0=3$, so the conclusion stands. Z4 holds this card (Overclaimed) and should merge my line.
4. **S0622 in S4093.** N02 lists it as missing from `uses`. I put it in `related`: it is the conclusion of a conditional clause, and in `uses` it would make S4093 conditional. Coordinator's call.
5. **S4092 is slightly stronger than S2422.** The overlap hypothesis moved to the "in particular", since sentence 1 and clause 2 never use it and S2687 applies clause 2 without it. S4093(2) drops the root's $+D_{k-1}(n)$. Both are proved; both are worth a referee's look.
6. **Effective status.** S4090-S4093 are `proved`, so refereed users that re-point here show `proved` until these cards are refereed. N02 already checked the content of S4090 and of S4091 clauses 1, 2.
7. **S2102.** N02 flags $\bar e(4)=4$ as unsupported under truncation. S4093 avoids S2102; S2102 itself is unchanged, and the cards using its $\bar e$ were not checked.
8. **S2240.** Sealed with $T_*\ge k$. S4091 uses clause 1 at $T_*\ge0$, whose proof needs no such bound. S4091's Description says so.
9. **S2142.** Its Statement has neither atom degrees nor $P_T^{\ne0}$. S4091 points at its Description and the route.
10. **Monotonicity of $s$.** The bordering sentence in route 22 Lemma 1.4 is loose. Z2-note section 1 gives a full proof; S4093 needs it at $\mu_0\ge5$.
11. **Route citations.** Route 26 line 278 cites `S2420(2)` with a $\frac1{16}$ count, and route 07 says $2^d>8D_k(d)$ suffices for $\frac78$; it gives only $\frac{13}{16}$. Not traced to any card in my list.
12. **Dead citations in sealed text.** S2621, S2625, S2727, S2882, S3165, S3891-S3894, S4010 still name S2420, S2421 or S2422 in sealed text. Each note says what the citation now means.
