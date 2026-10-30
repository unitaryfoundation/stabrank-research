# Round 35: repair of rounds 31 and 32

Date 2026-10-30, branch `krypton`. Brief, with all three waves: `00-brief.md`. Working card copies and per-agent action files were removed at close: the cards are in `ledger/cards/`, and each action is recorded in the card's History.

## What was done

- Refereed the 185 cards whose blanket round-32 promotion was discarded (`referee-R01.md` to `referee-R20.md`).
- Refereed 22 already-refereed cards that the repair flagged (`referee-X1.md` to `referee-X4.md`).
- Wrote successors for the 48 refuted round-32 roots (`succ-*-report.md`), re-carded route 35 Theorem 2.1 (`recard-35-report.md`), then repaired the older cards the referees rejected (`W2-*-report.md`, `W3-*-report.md`).

## Verdicts

| batch | Correct | Minor | Overclaimed | Gap | Wrong |
|---|---|---|---|---|---|
| R01-R20 (185 cards) | 27 | 41 | 43 | 5 | 69 |
| X1-X4 (22 cards) | 0 | 0 | 1 | 3 | 18 |

Most failures are sealed cards that misstate a sound route theorem: a dropped hypothesis, an in-layer count where the proof gives a Hilbert function, or a clause the route never proves. The route files are often right where the card is wrong.

## Ledger after the round

| | before | after |
|---|---|---|
| cards | 1237 | 1570 |
| tainted | 60 | 0 |
| effective refereed | 486 | 542 |
| effective proved | 449 | 597 |
| refuted | 59 | 162 |
| deprecated | 44 | 120 |

Status changes on existing cards: proved to refereed 66, proved to refuted 73, proved to deprecated 37, proved to stated 7, refereed to refuted 19, refereed to stated 6, refereed to deprecated 5, refereed to proved 1 (S2687, proof replaced), stated to deprecated 32, stated to refuted 11, refuted to deprecated 2.

Zero taint does not mean the ledger is sound. It means every live card now points at a live card. See "Limits".

## What was lost

- **k = 7.** The route does not reach S0622 as carded. S3625 survives as an unconditional structure theorem: for $M=o(n^{7/3})$ the residual is the jump 4-atoms plus $\mathrm{Ov}_5$. S3627 only restates S0622 at $k=7$ and is parked.
- **S3103 to S0622.** S3103 bounds a layer count and the closure pairing needs a Hilbert function, and S3909 shows the two can differ. S3910 is the Hilbert restatement, and S3911 proves its reduction.
- **S2149 to the goal.** No proved chain remains: S2150 is stated. S3221 stands, with hypothesis S4063.
- **S2345(1).** False in the in-layer form: an exact decomposition can have layer count 0 and large Hilbert function. S4060 is the true form. S2346's rates fall to $(n/\log n)^k$ (S4062).
- **S0351.** Not settled. S2645, S2956 and S3005 claimed it with $\Omega_\delta(n^3/\log n)$ or $\Omega((n/\log n)^3)$, while S0351 asks $\Omega(n^3)$.
- **S2107 at $M=7,8$.** Open for $\mu_4$ phases. S2942 and S2949 hold for $\mu_0\le6$ (S3840).
- **S2802, S2805.** Emptiness of high hulls is gone. S3876, S3878, S3879 hold what remains.
- **S2883(2).** The slicing display with $|L(F)|$ alone is false in general. S4041 keeps the bounds on $M$ at $a_{\mathrm{full}}\le2$. S2890 and S3225 Routes C, D are unproved.
- **S3528.** The depth bound $2\log_2M+2$ on phantom-collapsible hypergraphs is refuted by the $L=5$ chain ($M=22$, depth 12).

- **S2670, S2671.** Their displays and rates used false capacities, and the truth is unknown. S4065 holds what remains.
- **S2826(1).** The unconditional hull gain now pays a Hilbert term not known to be small (S4066).

The hub-tree group reports no change to any exponent of $n$. That is a statement about that group, not about the whole ledger. Route 14 had established nothing new on S0925 or S1322, so nothing was lost there.

## Gains

- S3620-S3623: per-piece closure with the correct exactness hypothesis. S3622 gives the per-atom depth, $e_{\mathrm{sh}}+2$, or $e_{\mathrm{sh}}+4$ on Hadamard atoms. S3631 removes a $\log n$ from S0620.
- S3640: the Low-Hull / High-Flat gap on $\mathrm{Ov}_4\setminus\mathrm{Ov}_5$ closes by the method of S3000.
- S3689: the floor $e_1\ge e_{\mathrm{sh}}+3$ is sharp. S3688: a realization lemma turning local patterns into exact decompositions.
- S3774, S3775: $D_T^*\le3m-4$ for all $m\ge2$, which S2981 asserted without proof.

All of these are unrefereed.

## Limits

- **333 new cards, none refereed.** 318 are `proved` on their authors' word, 13 `stated`, 2 `refuted`. Given the failure rate above, treat them as candidates. Start with S3620-S3623, S3640, S3774, S3775, S4041, S4060.
- **Older refereed cards were not re-checked.** Only flagged ones were. The X batches rejected 18 of 22 flagged cards, so unflagged cards of rounds 25-31 may hold more errors.
- **`proved` cards with Overclaimed verdicts.** Where no successor was written, CLAUDE.md leaves the status alone, and the verdict is in History.
- **Scripts were not re-run.** Computation cards were judged by reading the code. Many have no log, and several test less than they claim.
- **Sealed texts still name rejected cards** in places, e.g. S2888, S3002, S3369, S3388, S3463. `uses` is correct; the prose cannot change.

## Flags recorded, not chased

- S2902 Case C at $M=8$: may be one power of $\varpi$ short.
- S2108: reported false at $\mu=8$ (`referee-X3.md`, Example E).
- S2221(3): arithmetic slip behind the $\mu_0=8$ claims.
- S3406(2): same failed lift as S2900(3).
- S2580(3) last sentence, S2405(3), S2424, S3220(1) last clause, S2643(3): same layer-versus-Hilbert or capacity concern as S2150.
- S2625(3), S2424(3), S3221: the bound on $\chi$ needs a rank-attaining decomposition.
- S3000 and S2982: $\Omega_T^\circ$ is not defined on the card. S3870 fixes S3000's reading.
- S1927 and similar reductions: not checked.
- Route 17 Theorem 3.1(2) and route 33 still print the false closed form of S2622.

## Drafts

`writeup/flat_web_slicing_and_log_law.tex` cites 32 rejected cards and `writeup/dicke_hull_codes_and_sunflowers.tex` cites 8. Both carry a warning in their first line. `writeup/mod3_dicke_extent_rank.tex` cites one, S0348, for a missing range ($n\ge3$, S3796). `writeup/diagonal_clifford_intrinsic_qup.tex` cites S3441.
