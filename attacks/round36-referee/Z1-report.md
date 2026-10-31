# Round 36 Z1 report

Group Z1, id block S4080-S4089, referee file `attacks/round36-referee/referee-N01.md`. Used S4080, S4081, S4082; S4083-S4089 are free.

| new card | replaces | what changed |
|---|---|---|
| S4080 | S2401, Wrong | 4(b) density gone, sign exponent corrected to $(1+s)/2$; clause 3 single atom at every $e_3\ge e_{\mathrm{sh}}+1$; profile and leader parity stated |
| S4081 | S2402, Wrong | $e_3\in\{-1,0,1,2\}$, $e_3=-1$ only at $\delta=2$, $e_1=1$; $Q_{12},Q_{13}$ defined locally |
| S4082 | S2405, Gap | $a_N=\lceil\log_2\binom nk\rceil$; Hilbert bound is the hypothesis of the conditional; displays through S4060, no $D_{k-1}(n)$ |

## Table

Clause numbers for S2401 users are those of S4080: (0) unit pair profile, (1) hierarchy, (2)-(4a) atoms, (4b) sign lock, (5) leader parity.

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2401 | (0), setting | S2403 | re-point | S4080 | Minor in N01. Clause 1 proved directly from the profile. |
| S2401 | (0), setting | S2404 | re-point | S4080 | Minor in N01. Clause 2 atoms come from the profile. |
| S2401 | (1) | S2405 | re-point, deprecate | S4080, S4082 | Web needs only the hierarchy. Corrected card S4082; no live user of S2405. |
| S2401 | (1), (2) | S2625 | re-point | S4080 | (1a), (1b) as in round 35 note. |
| S2401 | (1)-(4a) | S2642 | re-point | S4080 | Gap 2 at $e_3=e_{\mathrm{sh}}+1$ exceeded sealed S2401(3); S4080(3) supplies it (N05). |
| S2401 | (2) | S2643 | re-point | S4080 | Gap at least 3 phase, in the parenthesis of clause 2. |
| S2401 | none | S2665 | drop | | N06: never invoked. |
| S2401 | none | S2666 | drop | | N06: never invoked; phase step is S2662. |
| S2401 | none | S2680 | drop | | N07: direct from the decomposition. |
| S2401 | none | S2681 | drop | | N07: never invoked. (4c) is proved directly, with the correct sign; agrees with S4080(4b). |
| S2401 | (2) | S2682 | re-point | S4080 | Route 20 line 207, the only citation. |
| S2401 | (1) | S2687 | re-point | S4080 | Route 20 lines 368-391, hierarchy only. |
| S2401 | (1) | S2705 | re-point | S4080 | Clause 3. |
| S2401 | none | S2863 | drop | | N13: reaches it only through S2861, S2862. |
| S2401 | (2) | S2880 | re-point | S4080 | Regime-A edges. |
| S2401 | none | S2922 | drop | | R07: from S2240(1) and normalization; route only names $\zeta_{12}$. |
| S2401 | none | S2923 | drop | | Audit of S2400, S2922. No step rests on S2401. |
| S2401 | none | S2926 | drop | | Lemma on one quadratic form, Dickson. |
| S2401 | (0), (2) | S2943 | re-point | S4080 | Route 33 clause 3 forces $\tau_{l_2}=-\tau_{l_1}$ mod $\varpi^3$. |
| S2401 | (1), (5) | S3000 | re-point | S4080 | Hierarchy and $b_{12}$; round 35 note. |
| S2401 | none | S3085 | drop | | Route 40 section 6 cites neither root. |
| S2401 | none | S3086 | drop | | Route 40 section 7 cites neither root. |
| S2401 | (1)-(4a) | S3247 | re-point | S4080 | Audit, stays stated. |
| S2401 | (1) | S3382 | re-point | S4080 | Route 07 line 151. |
| S2401 | none | S3564 | drop | | Route 16 never names it; stays stated. |
| S2401 | (1) | S3769 | re-point | S4080 | Depth pattern. |
| S2401 | (1) | S3820 | re-point | S4080 | Its clause 2 is now also S4080(3). |
| S2401 | (5) | S3852 | re-point | S4080 | Two fibres per triple. |
| S2401 | (5) | S3853 | re-point | S4080 | Two fibres per triple. |
| S2401 | (1), $\zeta_{12}$ | S3870 | re-point | S4080 | Definition card, ordering and root. |
| S2401 | (1), (5) | S3874 | re-point | S4080 | Leaders and $b_{12}$. |
| S2401 | (1) | S3876 | re-point | S4080 | Leader pair exists. |
| S2401 | (5) | S3878 | re-point | S4080 | Leader parity; second parity is the slice. |
| S2401 | (1), (5) | S3907 | re-point | S4080 | W2-G note line 81. |
| S2401 | (1) | S3912 | re-point | S4080 | Leaders of equal depth. |
| S2401 | (1) | S3931 | re-point | S4080 | W2-H note line 118. |
| S2401 | (1) | S4017 | re-point | S4080 | Vanishing is reduced directly mod $\varpi^3$, no sign lock quoted. |
| S2401 | (2) | S4026 | re-point | S4080 | Gap at least 3. |
| S2401 | (3) | S4027 | re-point | S4080 | Gap 2. |
| S2401 | (4a) | S4028 | re-point | S4080 | Third-phase lock derived directly in W2-L note; checked against S4080(4b). |
| S2401 | (2)-(4a) | S4029 | re-point | S4080 | Values of $\rho$. |
| S2402 | (3), cap $e_3\le2$ | S2643 | re-point | S4081 | Route 18 line 253 quotes $\{0,1,2\}$ but uses only the cap. |
| S2402 | none | S2682 | drop | | N07: never invoked. |
| S2402 | none | S2741 | drop | | N08: invokes S2740 only. |
| S2402 | none | S2863 | drop | | N13: never invoked. |
| S2402 | none | S3041 | drop | | Route 38 Theorem 2.1 never names it. |
| S2402 | none | S3085 | drop | | Route 40 section 6 cites neither root. |
| S2402 | none | S3086 | drop | | Route 40 section 7 cites neither root. |
| S2402 | none | S3368 | drop | | Round 32 route 06 never names it. |

Other lines: S2401, S2402 `refuted` with `superseded_by`, and N01's unused entries removed. S2400: `uses_remove` S0052, S2140 (N01). S2403, S2404: N01 has no `uses` correction. S2405: S0420, S2103 removed; S2244 not added, since S4060 replaces the "just as in S2244" step.

## Real losses

None. No user needs a false clause.

- S2401(4), second bullet: no card in `ledger/cards/` other than S2401 quotes the density or the exponent $(1-s)/2$. S2681(4c) and S4028 prove their locks directly, with the correct sign.
- S2402(3): only S2643 uses clause 3, and only through the cap $e_3\le2$. No other card quotes the set $\{0,1,2\}$.

One gain: S2642 at $\delta=2$, $e_3=e_{\mathrm{sh}}+1$ went beyond sealed S2401(3) (N05). S4080(3) now states it, so that edge is exact.

## Checks

JSON written by hand: 50 lines, one object each, backslashes doubled. Every `uses_remove` was read off the card's current `uses` line in this session. Every id exists, S4080-S4082 once the coordinator adds them from `cards-Z1/`. No cycle: S4080 rests on S2240, S2400; S4081 on S2240, S2241, S2400; S4082 adds S0041, S0047, S0425, S2100, S2102, S2243, S2260, S4060, all older or round 35 cards that do not reach a user here. No script was run, so the coordinator's build is the first mechanical check.

## Flags not chased

1. S2344 has `superseded_by: S2401`, now refuted. The chain still reaches S4080, but the pointer could move to S4080.
2. Sealed Statements of S2403, S2682, S2687, S2705, S3382, S3769, S3820, S4026-S4029 still name S2401 in the text, and S2643 names S2402(3). They cannot change. Read them as S4080, S4081. Clause numbers 1 to 3 and 4(a) agree.
3. `uses` overlap with other groups: Z5 on S2665, S2666, S2680, S2681, S2682 (N06, N07), Z8 on S2863, S3368 (N13), Z2, Z4, Z6 on S2625, S2643, S3041. Treat `uses_remove` as idempotent, and take the union.
4. S2405 line carries a `doubt`: the repair is two one-line changes, not one. S2405 has no live user, so deprecation costs nothing. If the coordinator prefers to keep it as Gap, S4082 still stands alone.
5. Route 26 line 109 (S2800, group Z5) and route 29 lines 30, 130 (S2860, S2861, group Z8) quote the S2401(4) sign lock. They need only constancy of a form, which the corrected S4080(4b) gives, but I did not check them.
6. S4082 clause 4 is not a reduction from S2149. The step from S2149 to the Hilbert bound is still missing, as in S2150 (N01 flags). `assumes`, `concludes` are left empty on purpose.
7. N01 flags: any card with an $M$-based $a_N$ applied through S0052 may share the S2405 gap. Not chased.
8. S2404's Clifford form of $\tau_l$ is not in S4080's setting. N01 imports it from route section 1.1; S3870 states the form. S2404 stays Minor.
9. S2642, S2625, S2643, S2863 carry other verdicts or `uses` issues (N05, N13). Only the S2401, S2402 edges are treated here.
10. S2923 stays Overclaimed and S3247, S3564 stay stated; no change of status from this group.
