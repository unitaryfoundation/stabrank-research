# Y4 report: successors and re-pointing for S0346, S0349, S3512

Round 36, second step. Agent Y4. Id block S4200-S4209; used S4200, S4201, S4202. Plan: `attacks/round36-referee/plan-Y4.jsonl`, 35 lines. Cards: `attacks/round36-referee/cards-Y4/`. Proofs not in a route: `attacks/round36-referee/Y4-note.md` (S4202 only).

## Which reading each user needs

No user invokes the five-cell "every minimal decomposition" clause of S0346, in either reading. The users reach those cells through S0346(1) with $\rho_2>\chi$, which is the true reading ($r=\chi$).

- Clause (1), no optimality hypothesis: S0721, S0722, S0723, S0724, S0762, S0767, S1429.
- Level relations and normal form: S0347, S1180, S1181, S1182, S1622, S1623, S1624. S1180 also uses the five-term $(7,2)$ clause, which stands.
- Item (3): S1346, S1349, S1422.
- Definitions only: S1484, S1485.

Non-rank-attaining decompositions do occur, but only under clauses with no optimality hypothesis. S0762 covers $r=4$ against $\chi(D^8_4)=3$. S0767 covers $r=6$, not optimal if $\chi(D^7_2)=5$. S0347, S1182, S1346, S1622, S1623, S1624 take arbitrary decompositions. All rest on (1), (3) or the level relations.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0346 | - | - | refuted | S4200 | Point masses of $\delta_{5,2}$: irredundant, depth 0. "Minimal" becomes optimal; all else kept with its numbers. |
| S0346 | relations (0)-(2) | S0347 | re-point | S4200 | Theorem 6 of Note 8f; no depth clause. |
| S0346 | (1) | S0721 | re-point | S4200 | Lower bound $\rho_2=3>2=\chi$; rank-attaining anyway. |
| S0346 | (1) | S0722 | re-point | S4200 | $\rho_2=4>3=\chi$. |
| S0346 | (1) | S0723 | re-point | S4200 | $\rho_2=3>2=\chi$. |
| S0346 | (1) | S0724 | re-point | S4200 | $\rho_2=5>3=\chi$. |
| S0346 | (1) | S0762 | re-point | S4200 | Consequence clause; $r\le4$ need not be optimal; (1) does not ask it. |
| S0346 | (1) | S0767 | re-point | S4200 | $\rho_2=7$ forces depth $\ge2$ for $r\le6$; (1) has no optimality hypothesis. |
| S0346 | relations, $(7,2)$ clause | S1180 | re-point | S4200 | Relation (0) shapes; the depth $\ge2$ half; both stand. |
| S0346 | depth, levels, relations | S1181 | re-point | S4200 | Lemmas 2.3, 2.5 use normal form and homogeneous relations; depth bound comes from S0767, S1180. |
| S0346 | relations (0)-(2) | S1182 | re-point | S4200 | 0/1 vector, sealed cites normal form; both now sealed in S4200. |
| S0346 | (3) | S1346 | re-point | S4200 | Item 3 on $t_{3,0}$, majority; route 40 checked; S4200(3) seals every 0/1 vector. |
| S0346 | (3) | S1349 | re-point | S4200 | Question about the item 3 relation for $t_{3,0}$. |
| S0346 | (3) | S1422 | re-point | S4200 | Upper bound for the relation; defined through S1349. |
| S0346 | (1) | S1429 | re-point | S4200 | $n=5,6$, $r\le3<4=\rho_2$; 0/1 target, now sealed. |
| S0346 | definitions | S1484 | re-point | S4200 | Primitive state and depth, as in route 44; preamble stands. |
| S0346 | definitions | S1485 | re-point | S4200 | Depth, as in route 44; preamble stands. |
| S0346 | relations (0)-(2) | S1622 | re-point | S4200 | Sealed text says "relations (0), (1), (2) of S0346": read (L0)-(L2). |
| S0346 | relations (0)-(2) | S1623 | re-point | S4200 | Multiplies (2) by $\mathbf 1_H$, uses (1). |
| S0346 | relations (0)-(2) | S1624 | re-point | S4200 | (a)-(c) read off (0)-(2). |
| S0349 | - | - | refuted | S4201 | $k\le n/2$ restored; $(2,2)$, $(5,3)$ were unlisted equalities, "fifteen" infinite without it. |
| S0349 | equality at $(4,2)$ | S0720 | re-point | S4201 | $\chi=2$ cited from S0349 in route 06 Proved 3.2; S0371 not in `uses`. |
| S0349 | none | S0721 | drop | - | N47: never invoked; $\chi$ from S0371. |
| S0349 | none | S0722 | drop | - | N47: never invoked; $\chi$ from S0371. |
| S0349 | equality at $(6,3)$ | S0723 | re-point | S4201 | Needs $\chi(D^6_3)=2$; S0371 not in `uses`, so the edge carries it. |
| S0349 | none | S0724 | drop | - | Route 06 cites S0349 only at $(4,2)$ and $W_n$; $\chi=3$ from S0371 in `uses`. |
| S0349 | none | S0725 | drop | - | Same; $\chi=3$ and uniqueness from S0371. |
| S0349 | $k=1$ row, six cells | S0726 | re-point | S4201 | All cells have $k\le n/2$; the "many" of the $W_n$ row is Note 6h's matchings, kept in S4201's Description. |
| S3512 | - | - | deprecated | S4202 | Clause 1 kept; depth clause split into $a_{\max}$ on every subflat and clearing depth for independent terms. |
| S3512 | clause 1 | S3513 | re-point | S4202 | Uses the level-$n$ relation restricted, same coefficients. Sealed text has no depth bound. Stands. |
| S3512 | clause 1, bound | S3519 | re-point | S4202 | `stated`, proof withdrawn. Bound is S4202 clauses 2, 3. |
| `uses` | N44 | S0014 | add | S0005 | $\chi(T^{\otimes3})\le3$ in the last clause. |
| `uses` | N44 | S3502 | remove | S0047, S2320 | Never invoked. |
| `uses` | N45 | S1665 | remove | S0373 | Enters only through S1664. |
| `uses` | N45 | S3769 | remove | S4080 | Hypothesis, not a step; moved to `related`. |
| `uses` | N45 | S4061 | remove | S0041 | Flats only. |
| `uses` | N44 | S0346 | applied in successor | S0341 | S4200 lists S0341, and `proofs` gains Note 8b, for $\rho_2(\delta_{n,2})\le n^2/8+O(n\log n)$. |

## Real losses

None. Every edge of S0346 and S0349 rests on a clause that stands. S3513 stands as sealed. S3519 was already `stated`.

What is lost is only text: the "known minimal decompositions" sentence, and S3512's unconditional $v_\varpi(\alpha_W)\le M'\log_2M'$ for a non-independent reduction, which N45's example shows has no bound. S2323(2) supplies an independent reduction, so S4202 clause 3 serves the pipeline.

## For the coordinator to decide

- **S4200 goes beyond the one-clause fix, on purpose.** Its preamble and items (1)-(3) are for every nonzero 0/1 vector, and the level relations are sealed as (L0)-(L2). The reason: S1182, S1346, S1349, S1429, S1622 apply S0346 to non-Dicke targets, and S0347, S1180, S1182, S1622, S1623, S1624 cite relations that S0346 never sealed. Re-pointing to a narrow copy would keep "cited cards that do not say what is claimed". Both widenings are proved by the same lines of Note 8f; `attacks/round29-depth/42-referee-29.md` line 30 and `attacks/round29-depth/40-referee-37.md` Step 1 record that, and line 210 of route 42 asked for this card. If you prefer the strict fix, restrict to $\delta_{n,k}$ and delete (L0)-(L2); the plan is unchanged. The `doubt` field on S4200 says so.
- **S3512 is `deprecated`, not `refuted`**: N45 recorded Overclaimed, with no counterexample under the independent reading. N45 notes that reading "Reduction" as the spanning family gives a counterexample.
- **S4202 clause 2 is my addition** to N45's fix. It is what S0420 actually gives on $\mathbb F_2^d$, with no independence. Proof in Y4-note N1.
- Sealed texts of S1182, S1622 still name [[S0346]] (immutable). The History notes point readers to S4200.

## Flags not chased

- **S0342**: its sealed last clause "every minimal decomposition ... has a coefficient of negative $\pi$-adic valuation" fails on the same point masses (N44 flag). It is in no Y list. Ten cards use S0342, now also S4200, all for $\rho_2$ values and the $(\rho_2,\chi)$ table. Same one-word fix: "optimal".
- `writeup/series/08f_filtration.tex`: abstract, Corollary `cor:depth2` and the rest keep "minimal". The source of S0342's clause (Note 8c) likely does too.
- S0345 line 24 uses "minimal decomposition"; not checked.
- S0371: public proof text describes a computation, scripts private (N47 flag). S4200, S4201, S0721, S0722, S0724, S0725 rest on it.
- S0341: `proved`, unrefereed; its sealed text lacks the $\rho_2$ upper bound, now sealed in S4200(4).
- S3513 lists S0420, which its sealed text never invokes; route Theorem 5.2(3)'s unsealed cleared relation would need S4202 clause 3. Left alone.
- S0349 carries `lean: partial`; `ledger/build.py` allows it on a refuted card, but both S0349 and S4201 would then show under Formalized. Consider clearing it on S0349.
- Cards with S0346 or S0349 only in `related` or prose (S0371, S0327, S0727, S1125, S1350, S0311, S0316 and others) read clauses that stand; left alone.
- N45's other flags are untouched: S2880 and S4147 cite different cards for one step; S3769's Description cites refuted S2401(1), S2801(1) in prose; S4147 rests on S4170, `proved`.
