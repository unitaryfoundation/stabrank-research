# Group Z9 report (round 36, successors and re-pointing)

Id block S4160-S4169, used S4160-S4163. Referee file: `attacks/round36-referee/referee-N14.md`. Plan: `attacks/round36-referee/plan-Z9.jsonl`, 23 lines. Cards: `attacks/round36-referee/cards-Z9/`. No note file: every proof is in the route, in N14, or in the card's Description.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2881 | tail of (3), false | root | refuted, successor | S4160 | N14 counterexample $n=4$, $k=2$; tail kept as clause 4 with a witness point. |
| S2881 | none | S2882 | drop edge | none | N14: never invoked. |
| S2881 | none | S3020 | drop edge | none | Route 37 names S2881 only in Theorems 2.2 and later, not in Theorem 1.1. |
| S2881 | (1), (3) promotion | S3022 | re-point | S4160 | Clause 2 needs the split and $A_l\cap A_*=A_*$; both stand. |
| S2881 | range citation | S3066 | drop edge | none | Route Theorem 5.2 never names S2881; the card has no proof of its laws. |
| S2881 | (1), (2) | S3165 | re-point | S4160 | Partition and disjointness of outer cosets only. |
| S2881 | (1) | S3887 | re-point | S4160 | Split and leaf partition only. |
| S2881 | none | S4042 | drop edge | none | Defines $F_{\mathrm{full}}$ itself; the proof never invokes S2881. |
| S2881 | (1) | S4043 | re-point | S4160 | Leaf partition only. |
| S2885 | middle link of (1), false | root | refuted, successor | S4161 | N14 counterexample $20>15$; chain now $\binom{s_v}{r_0}<D_k(s_v-1)$, link kept where true. |
| S2885 | (1) equality, setting | S3890 | re-point | S4161 | Uses $|\mathcal P_v(x_0)\cap\Lambda_k|=\binom{s_v}{r_0}$, which stands. |
| S2888 | closed form of (2), false | root | refuted, successor | S4162 | $209>200$; replaced by the hockey-stick form; setting moved to S3797, S3880, S3887. |
| S2888 | none | S3022 | drop edge, related | S4162 | Only a budget comparison; route Theorem 2.2 runs on S3020, S3021, S2881. |
| S2902 | Case C, Gap | none | left, doubt set | none | One-line fix would drop Case C, the regime users need. |
| S2903 | last sentence of (2), Gap | root | deprecated, corrected | S4163 | One-line restriction; dimensions $5,6,7$ at $r_L=3$ dropped. No counterexample, so not refuted. |
| S2903 | (1) | S2904 | re-point | S4163 | Not on my list; deprecation would taint it. Clause 1 is unchanged. |
| S2903 | (1) | S2941 | re-point | S4163 | Not on my list; same reason. Uses $\rho\le3$ and non-$H_4$ depth. |
| S2903 | not named | S3463 | re-point | S4163 | Not on my list; proof withdrawn, card stays stated. |

## uses corrections for the batch

| card | remove | add | reason, at most 25 words |
|---|---|---|---|
| S2880 | S2343 | S3783 | N16 passes S3783; high flats have $\dim\ge a_N+\lceil\frac k2(e+3)\rceil$ with $e=e_{\mathrm{sh}}+2$, so its hypothesis holds at $k=2$ too. |
| S2881 | S2525 | none | Root line. S2242, S2342 stay on the dead card: they serve its false tail. |
| S2882 | S0047, S2881 | none | N14. |
| S2885 | S1640, S2881 | none | Root line. |
| S2888 | S2142, S2421 | none | Root line; S3880 takes over in S4162. |
| S2901 | S0500 | none | N14. S0544 is left, with a doubt: it is invoked, wrongly. |
| S2902 | S0500, S0544 | none | N14: not invoked directly. |
| S2903 | S0500, S0544, S3790 | none | Root line; S4163 keeps S0500 for the restricted sentence only. |

## Choices the coordinator may want to see

- **S4160 clause 4.** N14 says the tail holds when $A_*$ meets the active cell, or when $\zeta_{12}$ is the atom phase. Clause 4 states one witness-point form covering both, in the card's own terms, so S2242 and S2342 leave `uses`. No user needs it.
- **S4160 uses.** S0543 moved to `related`: its statement is on $a_{\max}$ of direct sums and is not invoked; S2360(1) states the partition.
- **S4161.** I added $k\ge2$: at $k=1$, $r_0=1$ the strict bound is an equality. The setting of S2885 never said this; route 30 has $n\ge k\ge2$.
- **S4162.** I wrote the stopping rule $|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)|<\mu_{\max}$ into the loop, since $l'_{i+1}$ is only known to exist then. The proof runs on the contrapositive of S3880. S4040 stays in `uses` as N14 lists it, though S3880 already carries it.
- **S4163.** The sentence on $A_z$ now gives $\le4$ and $=0$, not $\le6$, and no longer needs $r_L\le3$.
- **S2902 left.** Narrowing to Cases A and B is one line and gives a true card. But S2904(1) and S3463 need the full regime (S3564 lists S2902 in `uses` without citing a clause, not chased), so it is no drop-in, and deprecating S2902 would hide an open claim behind a weaker card. The partial Case C ($\min_xv_\varpi(\Sigma_z)\le2$) also rests on S2901, Unverifiable, so it is not proved either.

## Real losses

None. No live user needed a false clause:

- The S2881 tail is used by no listed user. S3022 uses only the promotion part of (3).
- The S2885 middle link is used by nobody; S3890 needs the equality.
- The S2888 closed form appears in no other card.
- The last sentence of S2903(2) is used by nobody; every citation found is of clause 1.

## Flags not chased

- **S2902 Case C** stays open with status `refereed`, and S2901 is Unverifiable. S2901(1) is used at $M=8$, outside its range. S2904(1) is "By S2902" and is already `stated`.
- **S3024** lists S2902 and S2904, while R12 reads its proof as S2620(1), the inclusion of S2883(1) and rank-at-most-3 rays. The edges look droppable. If S2902 moves, S3024 moves with it unless they go.
- **S3022** still lists S2420, S2620, S2621, S2882, though W3-A says route Theorem 2.2 uses S3020, S3021, S2881 only.
- **Sealed citations.** The Statements of S3165, S3887, S4043 (through S3887) and S3890 keep [[S2881]] or [[S2885]] in text. Only the standing clauses are meant, and the notes say so. S3066 keeps the range S2880-S2883.
- **S4162 has no user** after the S3022 edge goes. S3784's Description says the route's count is "kept in S2888(2)"; that is now S4162(2).
- **Dead users left alone:** S2883, S2884, S2887, S3023, S3027, S3028, S3065, S3181, S3224, S3280, S2950, S2905, S2906, S2942, S3105, as refuted or deprecated.
- **N14's own outside flags, unchased:** the S0052 threshold and exceptional set; S2221 prose against its script; `verify_char_ray_spanning` a stub, touching S2904; the closing sentence of route 30 Theorem 3.1(3), not sealed and unproved; S2462 and others citing S0544 for $s_{\mathbb R}(6)=6$. S4163(1) now carries the bound at $\rho_a=6$ by the determinant count.
- **S2885 refuted line** takes S2881 and S1640 off a dead card. This is bookkeeping only.
