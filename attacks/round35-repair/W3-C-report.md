# W3-C report: repair of S2801-S2805 users

Plan: `attacks/round35-repair/plan-W3-C.jsonl`, 21 lines (20 users, 1 root). No new cards: id block S4050-S4059 is unused, and there is no `cards-W3-C/` and no note. Nothing was run.

## Roots and verdicts

From `referee-X1.md`. All five are Wrong. In the scratch copy all five already have status `refuted`, and S2802-S2805 already have `superseded_by`.

| root | what stands | where it lives |
|---|---|---|
| S2801 | hull law, identity, budget; lock off $U_{\le T_*}$ | S3800, S3801; S3802; S3803, S3804; S2401 plus "constant on a set, so on its hull" |
| S2802 | support bullets of (1) | S3878, S3879 for route Thm 3.1 |
| S2803 | (1), a containment | unused alone; S3874 replaces (2) |
| S2804 | first sentence of (1) | S3874 |
| S2805 | nothing | S3876, S3879 |

No true clause lacks a card for these users, so I wrote none. The hull form of the lock off $U_{\le T_*}$ has no user that S2401 or S3769 does not serve: S3878 proves it inline.

## Superseded-by lines

- S2801: none yet. Plan line: `refuted`, `superseded_by` S3800, because S3800 is the only one that covers its in-layer set literally. S3801 is for full cells.
- S2802 to S3879, S2803 to S3874, S2804 to S3874, S2805 to S3879: already in the scratch copy, so no plan line.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2801 | none | S2940 | drop | - | Lemma 1.1 is set theory plus S2462, S2900; R08 Correct from definitions. |
| S2801 | (1) hull law, in Description only | S2944 | drop | S3800 already in `uses` | Clause 1 is S3800; clauses 2, 3 are self-contained double counts. |
| S2801 | none | S2957 | drop | - | Clause 2 through S2944(3), clause 1 through S2345(2) (R09). |
| S2801 | (1) hull law | S2964 | drop | S2842(2) already in `uses` | Codimension clause is S2842(2) with $E=\Omega_T^\circ$. |
| S2801 | (1) hull law | S2982 | drop | S2842(2) already in `uses` | $E$ is in layer in route Thm 3.1; clause 2 is a disjoint count. |
| S2801 | (1) lock | S3000 | drop | S2401 already in `uses` | $b_{12}$ is S2401 on the route's $\Omega_T^\circ$. On S2801's own set the lock is false. |
| S2801 | none in sealed text | S3124 | drop | - | Only the unsealed tail of route 42 Thm 5.1(2) cites S2801(2b). |
| S2801 | (1) hull law | S3165 | drop | S2842(2) already in `uses` | Route proof takes the codimension from S2842(2) alone. |
| S2801 | none | S3206 | drop | - | In neither Statement nor suites. S3200-S3205 edges left to W3-E. |
| S2801 | notation | S3244 | drop | - | Statement defines its $\Omega_T^\circ$; clause 2 self-contained (R20 Correct). |
| S2801 | (1) hull law, audited | S3245 | re-point | S3800 | R20: Experiment 3B tests the generic law, which is S3800. |
| S2801 | none | S3260 | drop | - | Lemma 2.1 is set theory; clause 2 assumes the lock. |
| S2801 | (1) lock, out of range | S3265 | drop, stays `stated` | - | A 3-cell lock cited for a 4-cell; it never covered this step. |
| S2801 | (1) lock | S3382 | re-point | S3769 | Same in-layer set; reduced core reruns the proof through S3971(3). |
| S2801 | none | S3383 | drop | - | Neither card nor route 07's proof cites it. |
| S2801 | (1) lock | S3769 | re-point, `new_card` | S2621 | Recard section 6.1 proves the lock from S2621(1) on the in-layer set. |
| S2802 | route Thm 3.1(1) reading | S3388 | re-point | S3878 | High in-layer hull lies in the full hull; S3878 says it needs no cover. Stays `stated`. |
| S2805 | none | S3388 | drop | - | Only in the Description. |
| S2803 | notation $\mathcal P_{\mathrm{lead}}$ | S3025 | re-point | S3870 | Leader pairs with $\mathcal T_3\ne\emptyset$; clause 3 uses no inequality of S2803. |
| S2805 | clause title only | S3025 | drop | - | Named in the title of clause 3, nothing invoked. |
| S2804 | template only | S2948 | drop | - | (1) is S2683(1), S2240(1); (2) is R08's direct count, off $U$, with $\lvert L\rvert$. |
| S2805 | none | S3225 | drop | - | Route 47 Thm 4.5 never invokes it. |

Where the sealed text of a user still names a root (S2964, S3000, S3025, S3165, S3244, S3245), or its Description or proof does (S2944, S2948, S2982, S3388), the line adds the root to `related`.

Checks. Each line matches the object shape by grep, and every backslash is doubled. Each `uses_remove` was grepped in the card's `uses` in the scratch copy. Targets exist: S2621 in the scratch copy, S3769, S3800, S3870, S3878 under `cards-*/`. I traced cycles by hand, since no script may run. S3800 has no `uses`. S3769 now reaches S2621, S2401, S2620, S3760. S3878 and S3870 reach S3000, whose `uses` are all below S3000. None reaches a user back. The 20 users match every non-refuted, non-deprecated card with one of these roots in `uses`.

## Real losses

None among these 20 users: no user needed a false clause. Fourteen had an edge with no step behind it, or a step already held by a card in their `uses`. Five are re-pointed: S3025, S3245, S3382, S3388, S3769. S3265 only loses the edge and stays `stated`.

- S2801(3) last clause: no user, as X1 said.
- S2802 emptiness of high hulls, S2803(2), S2804(2), S2805(1)-(3): lost at the root, and already recorded by W2-E and X1. S3388 needed only the weaker elimination S3878. The other users of these clauses are refuted or deprecated and were treated earlier.
- S3265 is not a new loss. Its 4-cell lock was never proved, and removing S2801 only makes that visible.

## Flags not chased

1. **S3000.** Its sealed text never defines $\Omega_T^\circ$ and cites S2801(1) and S2802 for it. On S2801's in-layer set the "unique forced parity" is false (X1, E6). It is true only as the route's $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, which S3870 fixes. Apply this line together with W2-E's S2802 drop, since S3876-S3879 rest on S3000. S3000 still uses S2346, which is W3-D's.
2. **S3382.** S3769 is stated for an active cell. The reduced-core parenthesis needs its two-line proof rerun on $g_{T_{\mathrm{red}}}^H=1$. S3971 is already in `uses`; no card states it.
3. **S3769.** Its Description, which is not sealed, still cites S2801(1). Marked as a doubt in the plan.
4. **S2982.** The card never defines $\Omega_T^\circ$. The route's set is in layer, which S2842(2) needs. If read as the full cell, S3800 does the step instead.
5. **S2948.** The route's proof of (2) refers to route 26 Thm 5.1, whose constant slip X1 records. It does not reach this card: the extra $+1$ in the hypothesis gives $\frac18$ of $H_T^{\mathrm{odd}}$, as R08 counted.
6. **S3025.** X2's repair of clause 3 at $s_{\mathrm{deep}}=3$ is not carded, and that is W3-B's group. X2's caveat is met by reading leader pairs in S3870.
7. **S3245, S3206.** R20 Overclaimed stands. S3206 stays tainted through S3200-S3205 unless W3-E changes that.
8. **S3265.** Route 01 also cites S2801(1) for a 4-cell at line 233, a step of the deprecated S3264. No live user depends on it.

Rule note. Beyond `grep`, `find`, `ls`, `sed -n` I used `cat`, `cut`, `head`, `tr` and shell loops for reading, and once `python3 --version` by mistake. No script ran. `ledger/` and the private directories were not touched.
