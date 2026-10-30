# W3-B report: round 35, wave 3 (S2883, S2884, S2886, S2887, S2889)

## Summary

Id block S4040-S4049, used S4040-S4047. Cards: `attacks/round35-repair/cards-W3-B/` (8 files, all `proved`, none refereed). Proofs: `attacks/round35-repair/W3-B-note.md`. Plan: `attacks/round35-repair/plan-W3-B.jsonl`, 33 lines. Read, not run.

Result, over the 24 distinct users. 11 used a root for notation or setting only: S3002, S3021, S3881-S3887, S3889, S3893. 8 used a true clause and re-point: S2888, S3024, S3025, S3223, S3744, S3875, S3880, S3888. 2 had an edge that nothing invokes: S3066, S3180. 2 go to `stated`: S2890, S3225. 1 is refuted: S4006. S4007, not in the list, falls with S4006.

Consequence of X2: bounds on $M$ survive; bounds on $|L(F)|$ alone do not. So the repair pays for the full sector: S4041(2) has $(|L(F)|+\rho)D_k(T_*)$ in place of $|L(F)|D_k(T_*)$ and needs $a_{\mathrm{full}}(F)\le2$.

## Roots and verdicts

| root | stands | false | successors | `superseded_by` |
|---|---|---|---|---|
| S2883 | (1) | (2) | S4040 inclusion, S3880 degree and emptiness, S3797 notation, S4041 repair | S4041 (new line) |
| S2884 | (1), (2) | (3) | S4042 is (1); S3888 is (2) in sharper form; S4045 the bound on $M$ | S4042 (new line) |
| S2886 | (1), (2), (3b) | (3a) | S4045; (1), (2), (3b) have no user, so no card | S4045 (new line) |
| S2887 | (1) first sentence | (2), (1) last sentence | S2881(2), (3); S3887 display under a leaf hypothesis; S4043 bound on $M$ | S3887 (new line) |
| S2889 | (1) | (2), (3) | S3883, S3884 (W2-F); S4044 the $(B+1)M$ form; (1) has no user left | S3883 (already set) |

New cards: S4040 (inclusion), S4041 (repair), S4042 (free-cone subcube), S4043 (tree, leaves pay $M$), S4044 (hub tree, nodes pay $M$), S4045 (coordinate subcube, bound on $M$), S4046 (corrected S4006), S4047 (corrected S4007).

S3880 needs care. W2-F's Statement omits the inclusion that its proof takes from S2883(1), and W2-A's re-point of S2888 to S3880 misses it too. S4040 fills both.

`statement_replace` for hypothesis 1 of S3744: "hypotheses of [[S2883]](2)" becomes "hypotheses of [[S4041]](2)". Clause (2) of S4041 is numbered so that the sentence stays meaningful.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2883 | notation | S3002 | re-point | S3797 | R11: only S3000, S2401, dimension counts. |
| S2883 | notation | S3021 | re-point | S3797 | Route 37 names S2883(2) as motivation; $g\equiv0$ needs no exchange. |
| S2883 | (1) inclusion | S3024 | re-point | S3797, S4040 | Clause (1) needs the inclusion, not the degree of S2883. |
| S2883 | (1), notation | S3025 | re-point, stays stated | S3797, S3880, S4040 | Clause (3) uses bad-locus inclusion and degree. |
| S2883 | range only | S3066 | drop | none | No proof of the four laws (R14); nothing invokes it. |
| S2883 | (2) | S3744 | re-point, statement_replace | S3797, S4041 | Same conclusion: proof pays $M$, so $|L|+\rho\le M$ suffices. Hypothesis now $a_{\mathrm{full}}\le2$. |
| S2883 | (2) | S3875 | re-point, statement_replace | S3797, S3881 | Pair hub has $\rho\le2$: S3881(i), at every $k\ge2$. |
| S2883 | (1) inclusion | S3880 | re-point, statement_replace | S3797, S4040 | Proof cites the inclusion only. |
| S2883 | notation | S3881 | re-point, statement_replace | S3797 | Congruence is a hypothesis. |
| S2883 | notation | S3882 | re-point, statement_replace | S3797 | Congruence is a hypothesis. |
| S2883 | notation | S3883 | re-point, statement_replace | S3797 | Slicing is a hypothesis. |
| S2883 | notation | S3884 | re-point | S3797 | Set inclusions only. |
| S2883 | notation | S3885 | re-point, statement_replace | S3797 | Regimes come from S3021, S3881, S3882, S3886. |
| S2883 | notation | S3886 | re-point, statement_replace | S3797 | Congruence is a hypothesis. |
| S2883 | notation | S3887 | re-point, statement_replace | S3797 | Leaf inequality is a hypothesis. |
| S2883 | notation | S3888 | re-point | S3797 | Slicing comes from S3021. |
| S2883 | notation | S3889 | re-point | S3797 | Slicing comes from S3886, S3021. |
| S2883 | notation | S3893 | re-point | S3797 | Slicing comes from S3885. |
| S2883 | (2) | S4006 | refuted, `superseded_by` S4046 | S4046 | False by Example E: right side 0, left 66. |
| S2884 | (3) through S2886 | S2890 | stated | S4045 | Clause (3) of S2890 needs a bound at $a_{\mathrm{full}}\ge3$. |
| S2884 | none | S3180 | drop | none | Lemma 1.1 is linear algebra (R18). |
| S2884 | (1) | S3223 | re-point | S4042 | Forcing step is S2882(2). |
| S2884 | (3) through S2886 | S3225 | stated | S4045 | Route D rests on S2890(3). |
| S2884 | (1) | S3888 | re-point, statement_replace | S4042 | Definitions and the layer count. |
| S2886 | (3a) | S2890 | stated | S4045 | Same; $\sum r_i$ dropped, rate unchanged. |
| S2886 | (3a) | S3225 | stated | S4045 | Route D. |
| S2886 | setting | S3889 | drop, statement_replace | S3797 | Proof needs only a chain of coordinate subcubes. |
| S2887 | tree definition | S2888 | re-point | S3887 | (2) is a path count; (1) also gets S4040. |
| S2887 | (2) In particular | S2890 | stated | S4043 | Proved at $a_{\mathrm{full}}\le2$ or S3885 regimes only. |
| S2887 | (2) In particular | S3225 | stated | S4043 | Route C. |
| S2889 | (2) $(B+1)M$ form | S2890 | stated | S4044 | Proved at $a_{\mathrm{full}}\le2$ or S3885 regimes only. |
| S2889 | (2) $(B+1)M$ form | S3225 | stated | S4044 | Route C. |
| S2889 | subadditivity step | S3744 | drop | none | Step is S0047 and $h_X(k)\le|X|$, in its own proof. |
| S2889 | subadditivity step | S4006 | none | none | Card refuted above. |

## Real losses

1. **The slicing display with $|L(F)|$ alone, for general $a_{\mathrm{full}}$.** S2883(2), S2884(3), S2886(3a), first display of S2887(2), first display of S2889(2). False by Examples E, E', E''. It survives only where a card proves it: S3881, S3882, S3885, S3886, S3798. Elsewhere only $(|L(F)|+\rho)D_k(T_*)$ at $a_{\mathrm{full}}\le2$ (S4041).
2. **S2889(3), outside-layer confinement.** False by Example E'''. No successor.
3. **S4006, and the first conclusion of S4007.** False by Example E. Both bound the wrong side: they need $|L|$ and only $M$ is bounded. S4046, S4047 keep the $M$ forms. The rank inequality of S4007 keeps its shape, under a narrower hypothesis.
4. **The term $+\sum r_i$ in S2886(3a), S2890(3).** Gone: the weaker $M\ge\dots+\sum r_i$ fails too (X2, $n=301$). It never affected a rate.
5. **S2890 and S3225 Routes C, D.** Not false: $M$ is optimal, so Example E does not apply. Unproved as sealed, since the sealed hypotheses put no bound on $a_{\mathrm{full}}$. The missing step, for all three clauses: bound $|F\cap\Lambda_k|$ by $MD_k(T_*)+h_{\Delta_3}(k)$ on a node with $a_{\mathrm{full}}\ge3$ outside the regimes of S3885. S4041(1) gives only $\rho D_k(\tau_a-1)$ there, which is the same rate only if $a_{\mathrm{full}}=O(\log n)$.
6. **S3744 and S3745 narrow.** Hypothesis 1 of S3744 now asks for $a_{\mathrm{full}}(\mathcal Q)\le2$, not the threshold in $a_{\mathrm{full}}(\mathcal Q)$. Its conclusion is unchanged. S3745 reads those hypotheses, so that conjecture is now stronger, and the implication S3746 stands.

No exponent of $n$ changes in any conditional criterion.

## Flags not chased

- S4041 is new. X2 gave the sketch and I wrote it out; nobody has checked it independently.
- S4041, S3881, S3886 take the transfer of S2880 to a flat from R12 and X2. Not re-derived. S2880 has S2344 in `uses` (W3-A).
- S3021 has S2622, S2624, S2643, S2669 in `uses`, for displays of its clause (2) (W3-A, W3-D). S3885(a), S3888 and the main display of S3887 use its first display, which needs only S2880; S3887's last sentence uses the second display, so S2643, S2669.
- S3882 has S2900 in `uses`, for clause (1). X3's counterexample is against clause (3) (W3-E).
- S3024 still has S2902, S2904 in `uses`, and S2904 is demoted (W2-A).
- S3025(3): X2's caveat on reading S2803 for $\mathbf 1_{\Lambda_k}$; `uses` still has S2803, S2805 (W3-C).
- S3548 and S3553 use S3225, which is now `stated`.
- Sealed text of S2888, S3002, S2890, S3225 still names S2883-S2889. History notes cover it.
- S3875's Description and S3744's note step cite S2883(2): plan `doubt` asks to add `W3-B-note.md#sec-5` to `proofs`. S3798's Description says S2883(2) is not refuted: plan line added.
- S3891, S3892 keep a stronger node hypothesis than S4043, S4044 need. Left as they are.
- S4006, S4007 are unsealed, so the coordinator may drop them instead of adding them as `refuted`. S3187's `superseded_by` then still goes to S4047.
