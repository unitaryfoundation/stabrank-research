# Round 35, wave 2, agent W2-I: report

Date 2026-10-30. Id block S3950-S3969. Route files: attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md, attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md.

## Report table

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S3125 | Wrong | S3957 | refuted, `superseded_by: S3957` | | | (2) refuted by R16 Ex B; the sum in (1) has no proof (in-layer counts). Only the per-cell minimum survives. |
| S3140 | Wrong | S3958, S3959, S3960 | refuted, `superseded_by: S3959` | | | Only "even" in (3) is false. (1), (2), corrected (3) are cards. |
| S3141 | Wrong | S3961, S3962, S3963 | refuted, `superseded_by: S3963` | | | The link $b \le c$ is false at $k = 4, 5$. $a \le b$ and $a \le c$ are separate cards. |
| S3143 | Wrong | S3964, S3965, S3966 | refuted, `superseded_by: S3966` | | | Cutoff omits $3(m-1)$. S3966 has the correct recursion. Kraft display true, unused, no card. |
| S3144 | Wrong | S3967, S3968 | refuted, `superseded_by: S3967` | | | Inherits the cutoff. Both clauses hold with the raise; $r_1 < k$ added. |
| S3145 | Wrong | none new; true parts are S3959, S3963 | refuted, `superseded_by: S3963` | | | Min fails for $r_1 > 0$. Slicing and "Consequently" have a real gap (off-layer points), no user, no successor. |
| S3120 | Overclaimed | S3950 | deprecated, `superseded_by: S3950` | | | (3) false on the deep branch; (1), (2) already in S3360, S2841, S2822. |
| S3121 | Overclaimed | S3951, S3952 | deprecated, `superseded_by: S3951` | | | Law restated for any flat missing the petals; tripartite proof replaced; $p \ge 4$ for strictness. |
| S3122 | Overclaimed | S3953, S3954 | deprecated, `superseded_by: S3954` | | | (3) needs $d \ge T_*$; skipped small-$p$ case repaired in the note. |
| S3123 | Overclaimed | S3955, S3956 | deprecated, `superseded_by: S3956` | | | Index set of (2) corrected to S2844's. (1) stated for any subset of the layer. |
| S3142 | Minor, yes (R17) | none | status per R17 | S3140, S3141 in `uses` | (b) drop both | S3141 not invoked in route section 3; the one S3140 citation is replaced by R17's repair. |
| S3146 | Overclaimed, computation | none | keeps History note | S3140, S3141, S3143 in `uses` | (a) re-point to S3958, S3959, S3961, S3962, S3964, S3965 | Those are what the script asserts. Clause 1 "trichotomy" stays unverified. |
| S3124 | Minor, no (R16); not in my list | none | stays `proved`, History note | S3120, S3121, S3122, S3123 in `uses` | (a) S3950, S3952, S3955; (b) drop S3122 | Needed or S3957 and S3708 taint. Link in (2) false at $5 \le p \le 8$. |
| S3126 | Overclaimed, computation | none | keeps History note | S3120, S3121, S3123 in `uses` | (a) re-point to S3950, S3951, S3956 | Not in my list; deprecation would taint it. |
| S3360 | refereed | none | status kept | S3120 in `uses` | (b) drop, **required** | Proof repeats the one-line argument; S2841 is in `uses`. S3950 uses S3360, so keeping it is a cycle. |
| S3361 | refereed | none | status kept | S3120 in `uses` | (b) drop | No step of Theorem 1.2 invokes it. |
| S3362 | see succ-07 | none | per succ-07 | S3120 in `uses` | (b) drop | Step cites S2841(1) as well. |
| S3363 | refereed | none | status kept | S3120, S3121 in `uses` | (b) drop S3120; (a) S3121 to S3951 | Only the case $s_l = 0$ is used. |
| S3364 | refereed | none | status kept | S3120, S3121 in `uses` | (b) drop S3120; (a) S3121 to S3951, S3952 | Tripartite bound applied to the missed petals, a sub-sunflower. |
| S3365 | proved | none | status kept | S3120, S3122 in `uses` | (b) drop both | S3122 is cited as motivation only. Steps use S3360(1), S3703. |
| S3366 | stated | none | stays `stated` | S3120, S3122 in `uses` | (a) S3120 to S2822; (b) drop S3122 | Step cites the outside subflat, which is S2822(2) with S3360(1). |
| S3368 | refereed | none | status kept | S3123 in `uses` | (a) S3956 | Only core disjointness is cited. |
| S3369 | stated | none | stays `stated` | S3125 in `uses` | (b) drop | Named in a preamble only; no step uses S3125(2). |
| S3370 | stated | none | stays `stated` | S3120, S3121 in `uses` | (b) drop S3120; (a) S3121 to S3951, S3952 | Computation listing. |
| S3542, S3543 | stated | none | stay `stated` | S3120-S3126, S3140-S3146 | (b) drop | Proof withdrawn; they cite ranges with no step. Verdict Unverifiable in the review. |

S3367 is held by succ-07 and S3482, S3483, S3484 are already refuted, so nothing is needed there. No dependent is demoted or refuted by this report. Ids S3950-S3968 used, S3969 free.

## Wrong cards

**S3125.** Clause (2) is false (R16 Ex B) and I see no true replacement: the step S3122(3) needs $\dim(A_{T'} \cap F_p)$, and $A_{T'} \cap F_p$ has no layer points, so a bound on $p_{\max}(T')$ gives nothing. The induction does not exist. S3954 is the single step, and the conditional half of (2) is S3124(3). The sum in (1) replaces route 26's full-cell covers by in-layer sets $E_T$, which the pairing behind S0052 does not allow (R11, conditions on citing S3000; R16). The provable inequality is route 26 Theorem 3.1(2), with W2-E. So this is a real loss: S3125 gave $\mathrm{polylog}$ cell sizes for free, and nothing replaces that.

**S3140.** R17's verdict stands, and I re-derived the proof of (3) with "even" deleted. S3960 is that form. No card used the word.

**S3141.** Both outer bounds and (1) hold. I checked $b > c$ at $k = 4$: $D_2(2) + \frac13\binom{2}{2} = 13/3$ against $D_3(2) = 4$. S3963 records why the bound at $r_1 \ge 1$ comes from S2820(3) and not from $b$.

**S3143.** I checked R17's arithmetic: $d^{\mathrm{rel}}_{\mathrm{cut}}(m) - d^{\mathrm{rel}}_{\mathrm{cut}}(m + 1) = 3m + \lceil \log_2 M \rceil + 1$, so the raised $\bar{d}$ of S3966 has the exact recursion, with $\bar{d}(\mu_0 + 1) = T_*$. The note redoes the count, with the case of the term 1 for $x_0$ and of $\bar{d}(m + 1) \ge T_*$. The cap needs $|T| \le \mu_0$, now explicit. "$O(\log nM)$" needs $T_* = O(\log nM)$, moved to the Description.

**S3144.** S3967 is the substitution with $B$ named in each item and $r_1 < k$ required. S3968 is the single step: both cases are in the note, including $d \le k + r$, which the route leaves out. The restriction to $k \in \{3, 5, 7\}$ was never used.

**S3145.** No new card, on purpose.

- (2): the first term is S3963 at $k = 3$ and the second is S3959 at $k = 3$, $r_1 = 0$. A card would only restate them.
- (2), "Consequently": rests on S2708, which R05 rates Gap for the same reason as below. W2-C holds S2708. If W2-C proves a repaired S2708, the two terms above plug in at once.
- (1), the sharpened slicing: needs the per-cell cost $|A_T \cap \Lambda_k|$. R17 checked this through the proof of S2826(1), but that proof reads $h$ as an in-layer count. See Notes, item 1. No proof, no user, so no successor.
- (1), the first display: the hull part is S2820(3) and S3962 at $A = F_*(T)$. The bound $d_*(T) \le T_* + 1$ is S2802(2) in the strong form, which R11 says is not in route 26 and W2-E is re-refereeing.

## Overclaimed or Gap cards

**S3120.** Wrong only in (3) on the deep branch and in the chain through the full-cell hull. Clauses (1), (2) were already in refereed cards, so S3950 holds only the cell content, on the index set $\mathcal{E}$ of S2844.

**S3121.** The law needs only $A \cap \mathcal{X} = \emptyset$, so S3951 drops the decomposition. On the deep branch it applies to $\mathcal{E}$ via S3950. The tripartite bound had no proof; `W2-I-note.md` section 1 writes out R16's argument, and I checked each step. The first bullet of (3) has no user and no card.

**S3122.** (1), (2) go to S3953, unchanged. (3) needs $d \ge T_*$, a hypothesis the route has and the card lost. The route also skips $p - 1 < r_T + 2$. The note closes that case with $p \le 3m - 1 \le 3M$.

**S3123.** Only the index set was wrong. S3955 and S3956 are the route with S2844's set. The $\nu \le 3$ branch of (3) is S3955.

## Dependents

**S3142.** R17 says Minor, yes, so the coordinator makes it `refereed`. For that it must not rest on refuted cards. Route section 3 never invokes S3141. It cites S3140(2) once, for a link that card does not give; R17's three-line repair replaces the citation, and I checked that repair, including the case $s < 3$. The last link needs only S2820(3). So drop both entries.

**S3146.** No successor (computation). Re-point so that it is not tainted. Its History should say that clause 1 tested a weaker statement than sealed S3140(3), that the corrected S3960 was not what the script asserted either (`(single class) or (even and singletons)` rejects $s_0 = 3$ with singletons), and that the link in clause 2 was never asserted.

## Notes

1. **S2826(1) has the gap of S2708.** Outside my batch, and it is `refereed`. Its proof goes from $h_{\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k)$ to a sum of per-triple $\Lambda_k$ counts on the hull. That is the Hilbert function of a set with off-layer points, and it reads $h_E(k) = |E \cap \Lambda_k|$ as sealed in S2345. R05 (S2708), R11 (conditions on S3000) and R16 (collateral) all reject that reading. R17 passed the step for S3145, but what it checked was the per-$T$ arithmetic. I recommend a re-referee of S2826(1) and of S2345's identity. I did not attempt it.
2. **S3360 must drop S3120 before S3950 is added**, or the graph has a cycle. S3124 must be re-pointed or S3957 and wave-1's S3708 taint.
3. **S3124** is not in my list, and its verdict is Minor with "no". Its clause (2) keeps a false link after the coordinator's History note. Nobody uses that clause, so I wrote no card. If you want it clean, one id remains, S3969.
4. `superseded_by` takes one id. I named one per root; the others carry the root in `related`.
5. No script was run and nothing in `ledger/` was touched. No private directory was opened. W2-E's and W2-C's reports were empty when I read them, so S3957 and this report rely on R11, R16, R17 alone for S2802 and S2708.
6. Files: `attacks/round35-repair/cards-W2-I/` (19 cards), `attacks/round35-repair/W2-I-note.md`.
7. The final `SubagentHandback` call was refused by the harness ("Only the auto-mode classifier can allow SubagentHandback: the session is not in auto mode"). This file is therefore the delivered report; the table above is the message that could not be sent.
