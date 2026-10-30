# W3-A report (round 35, wave 3)

Id block S4030-S4039; used S4030, S4031. Plan: `attacks/round35-repair/plan-W3-A.jsonl`, 32 lines. Cards: `attacks/round35-repair/cards-W3-A/`. No `W3-A-note.md`: the proofs are in route 17 Theorem 3.1 and `referee-X4.md`, and the cards write out the one repaired step.

Headline: no live user needs a false clause of S2622 or S2344. Most `uses` edges were bookkeeping: of the 20 users of S2622, 12 never invoke it. The one demotion is the computation S3247.

## Roots and successors

| root | verdict | fate of each clause | `superseded_by` |
|---|---|---|---|
| S2622 | Wrong (X4), closed form only | (1) new S4030; (2) with recursion, plus the true closed form, new S4031; (3) already held by S3971(2),(3) | S4031 (new line) |
| S2344 | Wrong (X4), clause 3 second bullet | (1) S2400(1); (2) S2400(2); (3) profile S2401(1); (3) gap $\ge3$ bullet S2401(2) | S2401 (new line) |
| S2641 | Wrong (X4), clause 2 | W2-L's S4026, S4027, S4028 | S4027, already set |

Why S3971 and no third card. S3971(2) is $|P|\ge2$, $\rho_P(F)\le|P|-1$, and S3971(3) is the deletion identity, on any flat $F\subseteq A_T$. With $F=A_{T'}$ this is S2622(3), pointwise as well (W2-J note section 4 uses it that way). The parity remark of S2622(3) has no user here; it is proved in W2-J note section 2 (S3976).

S4031 keeps the clause number that matters: its clause (2) is the induction, on the recursion in the preamble, so S3982's sealed "as in [[S2622]](2)" becomes "as in [[S4031]](2)" and stays meaningful.

## Table

Actions: **re-point**, **drop** (edge not really invoked), **stated**. "In uses" means the target is already in the card's `uses`.

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2622 | (2) notation | S2623 | re-point | S4031 | Sealed "as in S2622(2)" names $d_{\mathrm{cut}}$; the proof is a union bound with S2420. |
| S2622 | (2) notation | S2625 | re-point | S4031 | (1c) prints $d_{\mathrm{cut}}(3)=T_*+6+\lceil\log_2M\rceil+2$, the recursion value. The false closed form would give something else. |
| S2622 | none | S2962 | drop | related S4031 | Only parenthetical (i), which is $\dim(E\cap A_{T'})\le\dim A_{T'}$. No proof step invokes it. |
| S2622 | none | S2964 | drop | | Route 34 section 5 does not cite it; rests on S2962(2) (R10). |
| S2622 | (2), (3) | S3020 | re-point | S4031, S3971 | (3) compares with the recursion and reruns its proof; (2) needs $\rho\le s-1$, which is S3971(2). |
| S2622 | (3) | S3021 | re-point | S3971 | Clause 1 is cancellation on $F$, S3971(3). |
| S2622 | none | S3022 | drop | | Route 37 Thm 2.2 uses S3020, S3021, S2881 only. |
| S2622 | none | S3042 | drop | | Route 38 Thm 3.1 proves its induction directly; S2622 is in the route summary only. |
| S2622 | (3) | S3066 | re-point | S3971 | Route 39 subcase 2b, cancellation on a subflat $B$. Card stays stated. |
| S2622 | (1) | S3163 | re-point | S4030 | Clause 3 repeats the proof of S2622(1) with $\psi_{\mathrm{rel}}$. |
| S2622 | none | S3240 | drop | | S2761, S2621(1), S2620(1) suffice (R20); route heading only. |
| S2622 | (3), audited | S3247 | stated | S3971 | Audit, not a dependency. Deletion cited for its definitions. See real losses. |
| S2622 | none | S3361 | drop | | Thm 1.2 is rank subadditivity; route 06 never cites S2622. |
| S2622 | none | S3366 | drop | | Thm 3.2 phantom reset is subtraction; route 06 never cites S2622. Stays stated. |
| S2622 | none | S3368 | drop | | Thm 5.1 is a same-side functional argument; route 06 never cites S2622. |
| S2622 | none | S3369 | drop | | Thm 6.1 sums S3367(3); no S2622. Stays stated. |
| S2622 | none | S3460 | drop | related S4030 | Clause 2 has no thresholds: S2621(2) plus a union bound. S2621 is in uses. |
| S2622 | none | S3562 | drop | | Clause 2 uses S2621, S3761 (W2-J); route 16 never cites S2622. |
| S2622 | none | S3856 | drop (new card) | | W2-D note section 6 gets the identities by additivity. |
| S2622 | (2) notation | S3982 | re-point (new card) | S4031 | Note section 5 uses the recursion only. `statement_replace` S2622 to S4031. |
| S2344 | (3) profile and $\delta\ge3$ | S2625 | re-point | S2401, in uses | (1a) is S2401(1); (1b) needs the gap $\ge3$ bullet, S2401(2), which stands. |
| S2344 | none | S2643 | drop | S2400, in uses | Route 18 never names S2344 (W2-L: proof uses S2342, S2343, S2402(3), S0052). |
| S2344 | (1) | S2660 | re-point | S2400, in uses | Even multiplicity only. |
| S2344 | (1) | S2680 | re-point | S2400, in uses | Clause 1 parity; the 4-atom law has true phases: $-1$, $\pm i$, $+1$. |
| S2344 | (1) | S2684 | re-point | S2400, in uses | Through S2680; bridges at gaps 1, 2 use $H_{12}^{\mathrm{odd}}$, $Q_{12}(+1)$, the true atoms. |
| S2344 | (1), (3) profile | S2705 | re-point | S2400, S2401 | Clause 3 profile S2401(1); $H_{\max}$ equality S2400(1), per R05. |
| S2344 | (3) profile | S2784 | re-point | S2401 | W2-C: first sentence suffices; gap locks proved directly. |
| S2344 | (3) $\delta\ge3$ | S2880 | re-point | S2401, in uses | Type II edge has $e_1\ge e_3+3$; the route already cites S2401(2) beside it. |
| S2344 | (1) | S2943 | re-point | S2400, in uses | Clause 1, even leaders. |
| S2344 | (1) | S2952 | re-point | S2400 | R09: recomputed from S2342, S2344(1), S2683(3b). |
| S2344 | none | S3066 | drop | | Range citation S2340-S2345 only; route 39 never names S2344. |
| S2344 | (1), (2) | S3651 | re-point (new card) | S2400 | Description only; the Statement does not cite S2344. |
| S2641 | audited | S3247 | stated | related | Not invoked: the card audits it. Sealed "confirms" cannot cover clause 2. |

## Real losses

- **S3247** (computation, was `proved`) goes to `stated`. Not because a theorem needed a false clause: it audits S3246, S2641, S2622(3), so those edges are not dependencies, and leaving them out would make it look clean. R20 found it Overclaimed and W2-L adds that clause 1 counts configurations after an unstated alignment filter, with the four-set lock failing unfiltered (the $\delta=3$ example in S4029). Missing step: rerun Experiment 4 without the filter, test flat-closure and $d_{\mathrm{cut}}$ in clause 2, and keep a log. W2-L said to keep `uses` and leave it tainted; the wave-3 brief wants the edge gone, so I followed the brief and recorded a `doubt`. The coordinator should make this line agree with W3-E's line for the S3246 edge.

Nothing else is lost. The false closed form has no live user: every sealed use of $d_{\mathrm{cut}}$ that I checked follows the recursion (S2625(1c) is the clearest test, since the two forms differ there). The false bullet of S2344(3) has no live user in this list: the one proof I found that needs it is S2953, already refuted. S2641(2) had S3247 as its only remaining user, consistent with W2-L.

## Flags not chased

1. S2953's proof (route 33 line 450) cites S2344(3) for $\tau_{l_{2j}}=-\tau_{l_{2j-1}}$ at gap $\ge2$, which at gap 2 is the false bullet. Already refuted; its user S3322 is in W3-E.
2. S3143 and S3144 copy the false closed form. Both already refuted.
3. Route 17 Thm 3.1(2) still prints the false closed form, and route 33 line 282 compares against it. Route files stay as they are; S4031's Evidence says so.
4. `writeup/flat_web_slicing_and_log_law.tex` (S3460's proof) was not checked for the closed form.
5. Sealed texts that keep naming a root, all still meaningful: S2623, S2962, S3020(3) name S2622(2), where the recursion stands; S2625(1a), S2705(3), S2784 name the profile sentence of S2344(3); S2943(1) names S2344(1). S3066's and S3247's sealed citations stay too.
6. S2625 and S3021 also use cards in other groups (S2345, S2346; S2883). Their second plan lines come from W3-D and W3-B.
7. S3982 is listed under W3-D as citing a rejected card, but the only rejected citation in its Statement is S2622, handled here.
8. S3970's own text was not opened. The re-points to S3971 rest on S3971's Statement and on W2-J note sections 2 and 4, which take $T$ and $F$ the same way.
9. S3020's route statement has $\min(d_{\mathrm{cut}}(m),\dots)$. It holds for the recursion; against the false form it would be off by $3(m-1)$. The sealed S3020(3) says only $\Theta(\mu_0^2)$ to $\tilde O(\mu_0^{3/2})$, which is unaffected.

## Plan checks

- 32 lines: 2 roots and 30 users. The 33 root-user pairs of the brief map to 30 cards because S2625 and S3066 are in two lists and S3247 in two.
- Each `uses_remove` compared by eye with the `uses` line printed from the scratch copy: all present.
- Ids: S2400, S2401, S3971, S4030, S4031 exist. S2400, S2401 are `refereed` in the scratch copy; S3971 is `proved` with `uses: [S3970]`.
- Cycles: S4030, S4031 use only S0041, S2621, which predate every user. S2400, S2401 use S0052, S2140, S2240-S2242. S3970's `uses` was not read, but S3163 uses S3970, so S3970 does not rest on it, and it is a definitions card. No cycle found.
- JSON was checked by reading only, not by a parser: the round's rules allow no scripts.

## Process note

Two read-only Bash commands were denied at the prompt. I did not retry them and worked with Read after that. Lost by this: a look at the sibling W3 reports, the slug and text of S3970, and flag 4. The first two are why flags 7 and 8 and the `doubt` on S3247 are stated as they are.
