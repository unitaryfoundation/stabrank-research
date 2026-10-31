# Y11 report: successors and re-pointing (round 36, second step)

Id block S4270-S4279; used S4270-S4276. Plan: `attacks/round36-referee/plan-Y11.jsonl`, 25 lines. Cards: `attacks/round36-referee/cards-Y11/`. Proofs not in a route: `attacks/round36-referee/Y11-note.md`.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2380 | - | - | refuted | S4270 | Spurious $(-1)^{u\cdot v}$ in $\zeta$ removed. Regimes kept, Regime II signs keyed to true $\zeta$. |
| S2380 | $v=0$, symbol $g_1$ | S2381 | re-point | S4270 | Formula right at $v=0$. Pass 4 Correct. |
| S2380 | regimes up to scalar | S2383 | re-point | S4270 | Sealed text cites the regimes only. Pass 4 Minor. |
| S2380 | action up to scalar, regime names | S3440 | re-point | S4270 | Proof has $\lvert\chi\rvert=1$ only; sign of $\zeta$ unused. Stays stated. |
| S2380 | Regimes I, II keep full support | S3443 | re-point | S4270 | Support claim unaffected by the sign. Stays stated. |
| S2382 | - | - | refuted | S4271 | Chain link for every $r$ false at $r=s=4$. Endpoint is now its own clause, via a good $r$. |
| S2382 | $\Lambda_{\mathrm{fs}}$ | S2383 | re-point | S4271 | Definition kept. Pass 4 Minor. |
| S2382 | $(4^q-1)/3$ | S2384 | re-point | S4271 | Clause 2 of S4271. Pass 4 Minor. |
| S2382 | first link, $(4^s-1)/3$ | S2385 | re-point | S4271 | $L^*$ uses the $\min_r$ display, kept verbatim. |
| S2382 | $\Lambda_{\mathrm{fs}}$, state bound | S3442 | re-point | S4271 | Own $r$, own recursion; false link unused. Pass 4 Minor. |
| S2509 | - | - | refuted | S4273 | Constancy on $N_p$ false for $r_p\ge3$; $c^{\mathrm{cut}}\le2$ false. Firewall, per-cell constancy, deficit bounds kept. |
| S2509 | clause 1 constancy, last inequality | S2510 | stated | S4273 | Needs the false clause for $r_p\ge3$. Real loss; see below. |
| S2509 | regrouping, first inequality | S3527 | re-point | S4273 | Interior saving stands. Stays stated with its own gap. |
| S2509 | saving per interior cluster | S3534 | re-point | S4273 | First inequality stands. Stays stated. |
| S3525 | - | - | refuted | S4275 | Definition split to S4274. Clause 1 on tight links; clause 2 with enlarged links and no minimality. |
| S3525 | definition | S3526 | re-point, deprecated | S4274 | Root replaced by S4276; see Gap row. |
| S3525 | none | S3527 | drop | - | Sealed text and summary never invoke it; only the same route theorem. |
| S3525 | definition | S3538 | re-point | S4274 | Hypothesis (3) is the definition. Stays stated. |
| S2202 | - | - | refuted | S4272 | Flag confirmed, Y11-note N1. Cost bound restricted to two cases; last inequality conditional. |
| S2202 | level cuts, $c\le2$ | S2203 | re-point | S4272 | Boundary has $\mathrm{ch}(p)\cap\mathcal I_k=\emptyset$. Clause needed stands. |
| S2202 | none | S2510 | drop | - | N69: never invoked. Route uses S2509. |
| S2202 | interior gluing | S3527 | re-point | S4272 | Regrouping stands. |
| S2202 | saving per interior block | S3534 | re-point | S4272 | First inequality stands. |
| S2385 | Gap | S3444 | no change | - | Holds as sealed with N79's repair. S2385 stays; S3444 is unaffected. Plan line re-points S2385 only. |
| S2510 | Gap | - | stated | - | Five gaps, no one-line fix, so no corrected card. |
| S3526 | Gap | - | deprecated | S4276 | Strict reading of N74 makes both clauses true; proof in N74 notes. No live users. |
| S2203 | flag | S2510, S3527, S3534 | none | - | Gap, no counterexample. Card stays; users unchanged. Y11-note N3. |
| S2205 | flag | S2507, S2508, S2510 | none | - | Clause 1 vacuous, so true; clause 2 true. Card stays, no plan line. Y11-note N4. |

## Flagged cards

- **S2202: Wrong, confirmed.** I rechecked counterexample B of N69 against the sealed S2200 and S2202: legal forest, independent basis, every hypothesis met, $c^{\mathrm{cut}}_p=\chi(W_5)=3$, last link $8\ge10$. Refuted, successor S4272.
- **S2203: left alone apart from the edge.** The flag names a gap, and it is real (Y11-note N3): terminal blocks, and level ideals of $\mathcal T$ against those of $\mathcal F$. It gives no counterexample, and I found none: one needs an exact lower bound on $\chi$. A `doubt` asks the coordinator whether it may stay `refereed`.
- **S2205: left alone.** The size count makes the hypothesis of clause 1 unsatisfiable. A vacuous clause is not a false one, so the flag does not hold as a refutation.

## Real losses

1. **S2510** (S0925 on loopy cluster hypergraphs): proof lost, card now `stated`. Missing: $t|_{N_p}$ constant on blocks with $r_p\ge3$; hypotheses at terminal blocks; $c^{\mathrm{cut}}_p$ on level cuts for $r_p\ge3$, where only $\le r_p$ holds; depth at most $2$ at terminals. Clause 1 stands by a size count (N69). No live card rests on it: S3528 is already refuted.
2. **S2509:** "$t|_{N_p}$ constant" for $r_p\ge3$, and $c^{\mathrm{cut}}_p\le2$ on partial cuts, are gone. S4273 gives constancy cell by cell, and $c^{\mathrm{cut}}_p\le r_p$ on level cuts.
3. **S2202:** $c^{\mathrm{cut}}_p\le2$ on arbitrary ideals is gone. No live user needs it.
4. **S3525:** holonomy through 3-cell pairs of step 1 or 2 is gone: it is false, and the chain has that chord as its step. The shift argument is gone too. The step clause now speaks of a larger graph; users of the old component must use S4275's.

## Flags not chased

- S2203: see Y11-note N3. The candidate there has $M=4$, $\chi(t)\le4$; if $\chi(t)=4$, clause 1 fails. S2510 and S3534 keep their edges to it.
- S2385's Description: "$s\le830$" is false, from $s=131$ (N79); route Section 4's "$n\le2490$" falls with it. S3427's card text repeats neither; I did not read further.
- S3534's Statement and S3538's proof summary cite S3528, refuted, with no `uses` edge. Both are `stated`.
- S4273's bound $c^{\mathrm{cut}}_p\le r_p$ gives $M-\chi(t)\ge\sum_{\mathcal I^\circ}(r_p-1)-|\partial\mathcal I|$ on level cuts, which may close gap 4 of S2510. Not pursued.
- S2508: "allowing arbitrary cycles" is vacuous (N69). Definition untouched.
