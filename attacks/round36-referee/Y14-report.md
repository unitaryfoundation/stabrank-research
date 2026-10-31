# Y14 report: successors and re-pointing (round 36, second step)

Group Y14, id block S4300-S4309 (used S4300-S4303), referee file `attacks/round36-referee/referee-N122.md`. Cards in `attacks/round36-referee/cards-Y14/`, plan in `attacks/round36-referee/plan-Y14.jsonl` (16 lines). No `Y14-note.md`: every repair is already in N122. Step 4 skipped, as the list says. Date 2026-10-31.

New cards:

| card | replaces | what changed |
|---|---|---|
| S4300 | S2440 (refuted) | The min in (2) becomes the two cases; the $\gamma$ display is added; $C_k$ is defined inline; S4090 added for the pivot bound. |
| S4301 | S2441 (refuted) | True ranges in (1), (2), (3); general-$p$ witness line added; $1/F_S=\Omega(n^{1/2})$ by N122's repair. |
| S4302 | S3124 (refuted) | Clause 2 chain split in two true inequalities; clause 3 is a plain substitution; Erdos-Rado sentence for any subset of the layer. |
| S4303 | S2443 (deprecated) | Closing "requires" dropped; S2305 added; $k'=k_*-m$ and the bit flip restored; $F$ increasing stated. |

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2440 | (1), route's $\gamma$ display | S2442 | re-point | S4300 | Part (2) splits at $n/12$; uses the case-split bound, not the false min. |
| S2441 | (3) lower bound | S2442 | re-point | S4301 | Needs $\log_2\xi\ge c_1L$ off a finite set; $(2,1)$ absorbed by $c_0$. |
| S2440 | route's $\gamma$ display at $c'<c^*$ | S2443 | re-point, deprecate | S4300 | Clause (1) stands; root replaced by S4303. |
| S2441 | (3) $\xi\le\binom nk$ | S2443 | re-point, deprecate | S4301 | Clause (2) upper bound stands; root replaced by S4303. |
| S2440 | (3) rate $\gamma$ | S3423 | re-point | S4300 | Only the limit $\gamma(c)$, unchanged. |
| S2440 | none | S3425 | drop | - | Neither sealed statement nor proof invokes fidelity. |
| S2441 | (1), general-$p$ step of (2) | S3424 | re-point | S4301 | Uses $q_{\pi/4}$ with its max and the witness bound; never $q\le\cos^2(\pi/8)$. |
| S2441 | general-$p$ step of (2) | S3425 | re-point | S4301 | Chain ends in $\max_p$ with $q_{\pi/4}(p)$, true for all $p$. |
| S2443 | none | S3425 | drop | - | Subcube boost is in tex Theorem 1.4(iii), not in sealed S3425. |
| S3124 | (1) Erdos-Rado | S3366 | re-point | S4302 | Route 06 Theorem 3.2(1) cites S3124(1) only; applied to a non-cell, hence the added sentence. |
| S3124 | none directly | S3369 | drop | - | Named in a preamble only; the sum uses S3708, already in `uses`. |
| S3124 | (1) Erdos-Rado | S3708 | re-point | S4302 | succ-07 note section 6 uses classical Erdos-Rado on a non-cell. |
| S3124 | (1) | S3957 | re-point | S4302 | Term $k!\,p_{\max}^k$; the rest is S3955 and S2820, S2821. |

Plan statuses: S2440, S2441, S3124 go to `refuted`, each with a `superseded_by` and N122's explicit counterexample. S2443 goes to `deprecated`, superseded by S4303. No user gets `stated` or `refuted`. S2442 and S3423 (Minor in pass 4 or in N102) are re-pointed only. S3424, S3425, S3366, S3369 stay `stated` for their own reviews. S3708 stays `refereed`.

## Real losses

None among users: no listed user needed a false clause.

What leaves the ledger, with no user affected:

- S2440(2): the second numerator for $c<c^*$. False.
- S2441(1): $q_{\pi/4}\le\cos^2(\pi/8)$ for $p<\sin^2(\pi/8)$. False.
- S2441(2): second term and minorant for $c<p_M$. False. The true form at such $c$ is the general-$p$ line, with $q_{\pi/4}(c)=1-c$.
- S2441(3): the $\Theta$ law at $(2,1)$. False, $D^2_1$ is a stabilizer state.
- S3124(2): the link $9(p-1)(p-2)/(2p^2)\ge3$ at $5\le p\le8$. False; the conclusion $N_{\mathrm{ext}}\ge3$ survives.
- S2443(2): the claim that S0045 or S0622 "requires" clustering plus flat geometry. Unproved, neither proved nor refuted; open as a heuristic. No user invokes it.

## Choices the coordinator may want to check

- S4300 adds S4090 to `uses` beyond N122's "none". S3796's Statement does not carry the pivot bound (same finding as S4283 in Y12).
- S4301 keeps S0032 as N122 asks, though the repair's small cases go through S0315 alone. Harmless: S0032 is refereed.
- S4301(2) adds the general-$p$ line and S4302(1) the "any subset of the layer" sentence. Both go beyond the literal sealed clauses. Both are in the route's proofs, and users cite those forms. Neither was seen by N122 as a separate clause.
- S3369: dropped rather than re-pointed. S3708 is its real source and reaches S4302 itself.
- S2443 is both deprecated and re-pointed, so the record keeps clean edges.

## Flags not chased

- `writeup/mod3_dicke_extent_rank.tex` Theorems `thm:dicke-fidelity-main` and `thm:dicke-extent-main` repeat all the false clauses: the min, $q\le\cos^2(\pi/8)$, the second term for all $c$, the $\Theta$ law "for all $n\ge2$". It is the `proofs` pointer of S3423, S3424, S3425, and its header already says the ledger outranks it. Needs the same repairs before any submission.
- S3424, S3425: wrong numerical constants ($\beta_{\mathrm{oct}}(c_M^*)$, $\beta(1/3)$, $\beta(1/7)$) per the round-32 review. N102 also flags possible unsigned squarings of S3425 type. Not checked.
- S4302(3): no card proves $p_{\max}(T)=O(\log nM)$. S3125(2) is refuted and S3954 does not iterate. The clause has no live user with the hypothesis discharged.
- S4303 keeps the sealed $m$. The optimal choice, ratio $\tan^2(\pi/8)$ with exponent $\approx0.2716$, is not carded; no user needs it.
- S2442: its Description still cites S2440, S2441, and its `uses` corrections (S2301, S2305 missing, S0314 unused) belong to the step-4 agent. S2443's removal of S2442 and move of S1120 are in S4303 only.
- S3367 (deprecated), S3484 and S3125 (refuted) still list S3124 in `uses`. Not live, not in my list, left alone.
- `scripts/r31_08_dicke_extent_check.py`: not read or run here. N122 says line 66 tests $p=\max(c,p_M)$, not the sealed form.
- N122's other flags on S2521 are outside this group.
