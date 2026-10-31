# Round 36 Z5 report

Group Z5, ids S4120-S4124 used of S4120-S4129. Roots S2662, S2668, S2683, S2685, S2800. Referee files N06, N07.
Plan: `attacks/round36-referee/plan-Z5.jsonl`, 41 lines. Cards: `attacks/round36-referee/cards-Z5/`. Proofs: `attacks/round36-referee/Z5-note.md`.

All five roots are set `refuted`, each with an explicit counterexample in the referee file, and `superseded_by` their successor.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2662 | root | - | refuted | S4120 | Branch C left side had a stray $\varpi^{-1}$. Drop-in: only that congruence changes. |
| S2662 | (3) | S2663 | re-point | S4120 | Proof is "immediate from Theorem 3.1(3)". Clause 3 stands. S2240, S2660, S2661 trimmed per N06. |
| S2662 | (3), at each step | S2664 | re-point | S4120 | Applies the theorem word for word to $c^{(e)}$; only parity and the "forces" parts are read. |
| S2662 | none directly | S2665 | drop | - | N06: S2660-S2663 reached only via S2664. |
| S2662 | (1), Branch A | S2666 | re-point | S4120 | N06: only S2662(1) and Branch A are used. |
| S2662 | Branch A | S2667 | re-point | S4120 | Clause 2 parenthetical reads Branch A through S2666; no use of the false congruence. |
| S2662 | none directly | S2669 | drop | - | N06: via S2664. S3906 added for $a_2=a_N$. S0052 kept, see flags. |
| S2668 | root | - | refuted | S4121 | $\chi\ge\lvert L\rvert$ fails at $n=18$, $k=3$; rate false. No live users. |
| S2683 | root | - | refuted | S4122 | (3b) last sentence moved to the deep cell; first sentence also stated there, the route's form. |
| S2683 | (1), (2) | S2686 | re-point | S4122 | Both clauses stand. uses trimmed per N07. |
| S2683 | (2), (3b) on $\Omega_T^\circ$ | S2943 | re-point | S4122 | Reads (3b) on the deep cell. Second bullet's $e_3\ge e_{\mathrm{sh}}+2$ is R08's repair, unchanged. |
| S2683 | (1) | S2948 | re-point | S4122 | Clause 1 stands; R08 confirms. |
| S2683 | (3b) on $\Omega_T^\circ$ | S2952 | re-point | S4122 | Route 33 lines 421, 432 and R09 read it on the deep cell only. |
| S2683 | (1) | S2959 | re-point | S4122 | Clause 3 enumeration agrees with (1), per R09. Card stays Overclaimed. |
| S2683 | none | S3085 | drop | - | Route 40 sections 6, 7 never cite S2683. |
| S2683 | none | S3086 | drop | - | Route 40 sections 6, 7 never cite S2683. |
| S2683 | none | S3335 | drop | - | Sealed text calls S2683 a "shallow Dicke solver"; no clause says that. Stays stated. |
| S2683 | none | S3336 | drop | - | Sealed text calls S2683 a "cubic Dicke bound"; no clause says that. Stays stated. |
| S2683 | none | S3337 | drop | - | Same mis-citation. Stays stated. |
| S2683 | none | S3345 | drop | - | Route 05 Thm 3.1 never cites S2683; S3682 holds the lock. Stays stated. |
| S2683 | none | S3354 | drop | - | Route 05 Thm 6.1 never cites S2683. Stays stated. |
| S2683 | naming only | S3383 | drop | - | Hierarchies are named from S2683; S4019, already in uses, holds all three. |
| S2683 | (3a), (3b) on the pure cell | S3682 | re-point | S4122 | At $\delta\ge3$ it needs (3b) on the deep cell, vacuous as sealed. S4122 states it. |
| S2683 | (2) | S3686 | re-point | S4122 | Clause 2 stands. |
| S2683 | (2) | S3687 | re-point | S4122 | Clause 2 stands. |
| S2683 | none | S4019 | drop | - | W2-L note proves locks directly by (0.1); S2683 appears only as a comparison. |
| S2685 | root | - | refuted | S4123 | Sign lock gets threshold $d_4'$ over $H_{\ge e_1-2}$; $\rho_T\le2$ at $\delta=1$ dropped; clause 3 keeps the gap. |
| S2685 | none | S2687 | drop | - | Thm 8.1 proof and W3-D note section 5 never invoke S2685; only section 8.1 prose does. |
| S2800 | root | - | refuted | S4124 | Route setting, S0041's $D_k$, degree $\le5$ at every $\delta$, direct proof. |
| S2800 | none | S3244 | drop | - | Route 48 never cites S2800; R20: self-contained. |
| N06 | uses | S2660 | trim | - | Remove S0164, S0165, S2400, S2500. S2240 kept for the symbol $R$. |
| N06 | uses | S2661 | trim | - | Remove S2240, S2400, S2500. |
| N07 | uses | S2680 | trim | - | Remove S0052, S2140, S2240, S2242, S2400, S2401. |
| N07 | uses | S2681 | trim | - | Remove S2240, S2242, S2340, S2400, S2401, S2403. |
| N07 | uses | S2682 | trim | - | Remove S2241, S2242, S2402, S2403, S2681. S2401 left to Z1. |
| N07 | uses | S2684 | trim | - | Remove S0052, S2240, S2343, S2400, S2681, S2682. |

The trims for S2663-S2667, S2669, S2686 are in the rows above. Roots get `uses_remove` only. Their "invoked, not listed" cards (S0620, S3906 for S2668; S2340 for S2685; the eight of S2800) are handled by the successors, not added to refuted cards.

## Successors

- **S4120 (S2662).** Copy with one change: $\Sigma_{E_{\max}-1}+\varpi\lvert T_{=E_{\max}-2}\rvert\equiv\varpi\pmod{\varpi^2R}$ in Branch C. Checked against N06's web: $i\varpi\equiv\varpi$.
- **S4121 (S2668).** Closure and $M\ge\lvert L\rvert\ge\binom nk/D_k(T_*)$ at $T(2)$, $T(0)$ with $a_N$. Rate $(n/\log n)^k$ by S3906. Carry bound sharpened to degree $\le2$, an affine combination of $1,\lambda_l,q_l$.
- **S4122 (S2683).** Clauses (1), (2), (3a) copied. (3b) as above.
- **S4123 (S2685).** Clause 1 splits into three bullets. E1 is excluded by $d_4'$; E2 by the gap.
- **S4124 (S2800).** $\mathbf 1_{\Lambda_k}$, $\varpi$-adic depth, $D_k$ of S0041. Avoids S2401 and S2420, both refuted in part, by a direct proof and S0065 Lemma 2.1.

## Real losses

None. No live user needed a false clause, so no user is demoted or refuted.

Claims gone with no live reader:

- S2668: the rate $n^k/(\log n)^{\lfloor k/2\rfloor}$, the "in particular" at $o(n^3/\log n)$, $o(n^5/\log^2n)$ (truth unknown), and $\lvert H_{\max}\rvert\ge2$ (truth unknown).
- S2685: $\rho_T\le2$ at $\delta=1$ (unproved, not refuted). The sign lock now needs the larger threshold $d_4'$.
- S2800: the depth bound $a_{\max}\le e_{\mathrm{sh}}+2$, the $\delta=1$ single-parity claim, display (3). The numeric ranges $d_0\ge12$, $d_0\ge18$ become $14$, $20$.

## Flags not chased

1. **Overlap with Z1.** Z1's list has S2665, S2666, S2680, S2681 under S2401 and S2682 under S2401, S2402. N06, N07 say S2401 is never invoked in the first four, and S2402 never in S2682. My lines remove them; `doubt` marks each. If Z1 re-points those edges, the drop should win. S2401 in S2682 is Z1's.
2. **S2669 and S0052.** N06's table marks S0052 "via S4060", but N06's own repair applies S0052 for the closure clause, which is not in S4060's Statement. I kept S0052. S2669 also rests on S4060, which is batch N15.
3. **S3335, S3336, S3337.** Their sealed Statements cite S2683 as a solver. The edge is gone, the text is not. They stay `stated`.
4. **Sealed text cites without edges.** S3664, S3680, S3681, S3685 mention S2683 in text but not in `uses`; I did not read them. Route 04 Thm 3.1 cites S2683(2)-(3); it reads them on $\Omega^\circ$.
5. **Minor readings from N06, N07 go in History only:** S2664 $\Sigma^{\mathrm{eff}}$ at $e\le e_{\mathrm{sh}}+2$; S2666 repair by S2240(2), S2342(2); S2667 needs $E_{\max}\ge e_{\mathrm{sh}}+3$; S2681(4) at $e_1=e_{\mathrm{sh}}+2$; S2686 $B_q$ as polar form of $\tilde q$.
6. **S2682.** N07: hypothesis $e_1\ge e_{\mathrm{sh}}+4$ of clause 1 is unused. S4123 keeps $e_3\ge e_{\mathrm{sh}}+2$ regardless.
7. **N07 flags kept open:** S2801-S2805 may share S2800's sealed setting; other cards may repeat the $H_{\ge e_3}$ slip at $\delta=1$; S2342, S2343 cite S2241 where S2242(1) is meant.
8. **N06 flag:** no card defines $\mathrm{Ov}_m$. S4120, S4122, S4123 inherit the reading "in at least $m$ flats".
9. **All five successors are unrefereed.** Each is `proved` on a route, a referee file and, for S4121-S4124, `Z5-note.md`.
