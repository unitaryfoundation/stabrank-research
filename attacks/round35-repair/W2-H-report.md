# Round 35 wave 2, agent W2-H: report

Id block S3920-S3949. Route file: `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md`.

Cards S3920-S3934 in `attacks/round35-repair/cards-W2-H/`, 15 cards, all `proved` except the definition S3920, none refereed. Proofs in `attacks/round35-repair/W2-H-note.md`. S3935-S3949 are free. Nothing was run; `ledger/` was not touched.

## Report table

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S3080 | Wrong | S3921, S3922 | refuted, `superseded_by` S3922 | S3081, S3085, S3087-S3093, S3545 | map to S3921, S3922 | Web and inequality restated at a dimension cutoff. Clause 1 true, unused, no card. Carry degree false or unproved, unused, no card. |
| S3081 | Wrong | S3750 (succ-10-12), S3923 | refuted, `superseded_by` S3750 | S3082-S3093 family | map to S3750; S3923 for the table | Clauses 1, 3, 4 are S3750. False table replaced by route values under $\varpi^3$ normalization. |
| S3082 | Wrong | S3924 | refuted, `superseded_by` S3924 | S3088, S3090 | superseded | Residue bullet false, unnormalized third piece fails. Route's "moreover $\epsilon_{12}=0$" dropped: exponent one short. |
| S3083 | Wrong | S3925 | refuted, `superseded_by` S3925 | S3090 | superseded | Clause 2 false by R14's pure in-layer point. Branchwise dichotomy survives, on the full-web cell. |
| S3084 | Wrong | S3926 | refuted, `superseded_by` S3926 | S3085, S3090 | see S3085 row | Clause 1, and clause 2 with all pieces normalized. Clause 3 false; its true form is S3085(1). |
| S3088 | Wrong | S3927 | refuted, `superseded_by` S3927 | S3090 | superseded | $\zeta=+1$ has gap 2, atoms are not flats. Pointwise classification extended to boundary shells; rest of route 9.1 already carded. |
| S3089 | Wrong | S3928; S3664, S3667 (succ-04) | refuted, `superseded_by` S3928 | S3090-S3093 | superseded | Clauses 2, 3 false by R15. Type 2+1+1 lock is S3928. Type 2+2 and Type 4 are succ-04's cards. |
| S3090 | Wrong | S3931 | refuted, `superseded_by` S3931 | S3091-S3093 | superseded | CE-A. Dimension cutoff, any admissible shift, and the 4-overlap term keeps points on corrected hulls. |
| S3091 | Wrong | S3932 | refuted, `superseded_by` S3932 | none in my list | - | CE-A at $k=5$. Clause 1 unsourced. Conditional bound now $\Omega_\delta(n^5)$. |
| S3092 | Wrong | S3933 | refuted, `superseded_by` S3933 | none in my list | - | CE-A at $k=3$. S3931 has no degree hypothesis, so $k=3$ is an instance. |
| S3093 | Wrong | S3934 | refuted, `superseded_by` S3934 | S3268 | see below | CE-A at $k=7$. Carry degree false. $H_{\ge3}$ pairs with $a_\#+24$. Conditional $n^{7/3}$ bound. |
| S3087 | Overclaimed | S3929, S3930, S3931 | deprecated, `superseded_by` S3931 | S3090-S3093 | superseded | Sealed flat hypothesis and disjointness are not proved; rank-one formula, parity separation, zero-cost correction hold in corrected form. |
| S3080, S3081, S3084 | Wrong | S3750, S3926 | as above | S3085 | (a) re-point | R14 Minor, yes. `uses`: drop S3080, S3081, S3084; add S2342, S3750, S3926. Read $\mathcal S_b$ as S3926's star. |
| S3081 | Wrong | S3750, S3926 | as above | S3086 | (a) re-point | R15 Minor, yes. `uses`: drop S3081; add S2342, S3750, S3926. S3085 stays. |
| S3093 | Wrong | none needed | as above | S3268 | (b) drop `uses` entry | Proof is pairwise intersection plus Kraft; route cites S3093 only as a tool being lifted. |
| S3081 | Wrong | S3660, S3661 (succ-04) | as above | S3321 | (a) re-point | As in `succ-04-report.md`: `uses` becomes S2342, S2680, S2940, S3660, S3661. Note section 2 replaces S3081(1). |
| S3089 | Wrong | S3660 | as above | S3565 | (a) re-point | Computation, Overclaimed, no successor. S3089(2) supplies only the branch set-up; replace by S3660. Stays `stated` through S3564. |

## Hull threshold decision

This is the choice everything else in the group follows from. Full reasoning: note section 0.

- The sealed $T_*(e_{\mathrm{cut}})$ of S3080, S3090-S3093 is a hull parameter, with $L$ all pieces. CE-A shows that no inequality of that shape can hold, whatever the rest of the proof does. So the hull parameter is dropped.
- The threshold is a dimension cutoff on pieces: $L=\{\dim A_l\le T_*\}$, for every $T_*\ge T^\flat(k,e_{\mathrm{cut}}):=a_\#-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$, $a_\#=\min(k,\lceil\log_2\binom nk\rceil)$. This is the route's shape.
- $a_\#$ replaces the route's $a_{N_{\mathrm{eff}}}$, whose index has no definition anywhere. S3621 (succ-01) gives it: closure with an exception set, isolating a layer point by the subcube $W_y$ at codimension $k$. $T^\flat=T_*(e_{\mathrm{sh}}+2)$ of S3624. Since the results hold for all $T_*\ge T^\flat$, they include $a_N$ with $a_N=\lceil\log_2\binom nk\rceil$.
- Consequence: for large $n$, $T^\flat$ is a constant ($17$, $22$ at $k=5$; $10$, $13$ at $k=3$; $31$ at $k=7$), and the conditional bounds lose no logarithm.
- $D_k=\sum_{j\le k}\binom dj$ (S0041). The sealed sum to $k-1$ and the route's $O(\log^2n)$ for $D_5$ have no proof.
- A hull survives only as a test, $\dim F(T,\zeta)>T_*$: above it a branch is corrected at no cost, below it the branch is paid for.

One finding goes beyond the referees. Route Theorems 8.1(3) and 11.1(2) are not right as stated. A correction on a hull changes the web at points of $\mathrm{Ov}_4$ where the discrepancy was $0$, so the "excludes linked 4-cells" list fails on hulls. S3931 keeps those points in $\mathcal O(d)$. Route 26 Theorem 3.1 has this right because it keeps all of $\mathrm{Ov}_4$.

## Wrong cards

- **S3080.** Three clauses, none the route's. Clause 1 (expansion of $|\sum g_l|^2$) is true and unused, so no card. Clause 2 (carry degree) is false at $e_{\mathrm{cut}}=1,2$; at $0$ it is S2668(2); closure never uses it. Clause 3 is CE-A. S3921 states route 1.1(1)-(2) for every admissible shift. S3922 states route 1.1(3).
- **S3081.** S3750 holds clauses 1, 3, 4. S3923 holds the true table: $\eta(i)=-(-1)^\epsilon$, $\eta(-i)=-i\eta(i)$, $\eta(1)\equiv i-\varpi(r_1+r_2)$. Checked on R14's example $u=(1,-1+2i,1)$.
- **S3082.** S3924 has the difference formula and the dual-branch leader congruence. The route's remainder lock is dropped: from $c_{l_1}-c_{l_2}=\varpi^{-(e_1-3)}(r_1-r_2)$ one gets exponent $e_3-e_{\mathrm{sh}}-3$, so nothing at $e_3=e_{\mathrm{sh}}+3$.
- **S3083.** S3925 keeps "no branch is mixed", on the full-web cell $C_T^H$. It does not apply to a branch of S3920 at $e_{\mathrm{cut}}=2$ with shallow pieces active, so the parenthesis of route 11.1(1) is dropped.
- **S3084.** S3926. Clause 1 of the seal was true, clause 2 needs all third pieces normalized.
- **S3088.** S3927 is new content only for boundary shells. The rest of route 9.1 is S2681(3), S2682(1)-(2), S2683(3a), S3924, S3926, so no restatement.
- **S3089.** Route 10.1 is sound where it hedges with "component-linked". (1) is S2683(3b), S3664, S3667. (2) is S3928, wider than S3660-S3661 in $e_{l_4}$. (3) is S2683(2), S3667.
- **S3090.** S3931. Proof in note section 5 is a full case split, not the route's "immediate combination".
- **S3091-S3093.** S3932-S3934 are numeric instances with the conditional bounds. The "settling S0045, S0351, S0622, S0023" claims are not carried: their hypotheses are open and no card proves them. No reduction card, since the hypothesis is not an open card.

Root verdicts: all eleven `refuted`, each has a false clause.

## Overclaimed or Gap cards

**S3087.** Recommend `deprecated`, `superseded_by` S3931. Sealed clause 1 holds if the slice is a flat. Clause 2's disjointness of $F_*(T)$ from every other $A_l$ is not proved and is unknown as sealed. The fix is within reach, in three cards: S3929 (rank-one formula on $\Omega_{T,\zeta}$ with no flatness hypothesis), S3930 (parity separation including $e_{l_3}=e_{\mathrm{cut}}+2$, the case R15 found uncovered), S3931 (zero-cost correction).

## Dependents

- **S3085, S3086.** R14 and R15 rate them Minor, yes, and the step needs only S3750, S2342. S3926 is added because their Statements speak of branch stars defined in S3084. Note for History: their shifts use $c'=c+d$, opposite to S3920; read so, they are admissible shifts wherever $d$ is constant on 2-cell edges.
- **S3268.** Elementary. `uses` keeps its other entries. Its remaining taint (weakest link S3261) is not mine.
- **S3321.** No new card. It is succ-04's re-pointing.
- **S3565.** Computation, no successor (brief item 4). Only the `uses` entry changes.
- **S3087** as a dependent of S3080, S3081: superseded, see above.

## Notes

Mapping for `uses` of cards outside my list, where a re-point is wanted. The holders decide per card.

| old | new |
|---|---|
| S3080 | S3921 (web), S3922 (inequality), S3920 (notation) |
| S3081 | S3750, S3923 |
| S3082 | S3924 |
| S3083 | S3925 |
| S3084 | S3926 |
| S3087 | S3929, S3930, S3931 |
| S3088 | S3927 |
| S3089 | S3928, S3664, S3667 |
| S3090 | S3931 |
| S3091, S3092, S3093 | S3932, S3933, S3934 |

Users still listing them: S3322-S3333, S3335, S3336, S3339, S3357, S3369, S3461, S3520, S3523, S3525, S3537, S3545, S3564. Most are `stated`, `refuted` or held by succ-04, succ-10-12.

For the coordinator.
- Add order: S3621 (succ-01) and S3750 (succ-10-12) first, since S3922, S3931 and S3923-S3930 use them. S3660, S3664, S3667 are cited only in Descriptions or `related`, and in S3565's re-point.
- S3931 and S3922 rest on S3621, which nobody has refereed. I read its proof and found it sound.
- The route file is left as it is. Its errors are in note section 7.
- Nothing here bounds $\mathcal E^{\mathrm{lo}}(d)$ or $\mathcal O(d)$, so route 40 gives no unconditional lower bound on $\chi(D^n_k)$. It gives a local algebra, and an exact statement of what must be bounded.
- `attacks/dicke-program/` and `writeup/dicke-proxy/` were not opened.
