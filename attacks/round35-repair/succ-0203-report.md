# Round 35, succ-0203: routes 02 and 03 of round 32

## Summary

Twelve cards, S3640-S3651, in `attacks/round35-repair/cards-succ-0203/`; proofs in `attacks/round35-repair/succ-0203-note.md`. No script run. No card outside the cluster S3280-S3286, S3300-S3307 uses any of these ids.

Main result: the Low-Hull / High-Flat gap on $\mathrm{Ov}_4\setminus\mathrm{Ov}_5$, the aim of S3280, does close (S3640), by the method of S3000 and not by the phase identity of S3280(2), which is false. Everything else in routes 02 and 03 that survives is a two-line consequence of S3640 or an elementary lemma. The hub, cascade and $e_{\mathrm{cut}}=2$ layers do not survive.

No reduction here reaches S3103. S3643 reaches S0622 and through S0623 the goal S0023; S3646 reaches S0045.

## Report table

| root | successor id(s) | root verdict | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|
| S3284 | S3640, S3641, S3651 | refuted | none listed | none | Budget is $M^3(\log n)^7$ by S0041. Clause 1 dropped: $T_*(2)$ is a hull parameter. Hub and $e_{\mathrm{cut}}=2$ conditions dropped; domino survives only as S3651. |
| S3285 | S3642, S3643 | refuted | none listed | none | "S3103 holds" dropped. Rate is $(\log n)^{7/3}$. Hypothesis now a conjecture card under `assumes`, as a Hilbert count. Reaches S0622, not S3103. |
| S3286 | S3644, S3645, S3646 | refuted | none listed | none | Cubic costs moved into the remainder. $k=5$ reduces to S0045; $k=7$ clause dropped as useless. Rates lose the false $D_k$. |
| S3302 | S3640, S3641, S3651 | refuted | S3303 | (b) stays stated | S3302 is notation only: drop the edge. Missing: (1) no $\sigma_2$ step in S3025; (2) no cap on $r_1+3m_2$, $m_2$ undefined. |
| S3302 | as above | refuted | S3306 | (d) deprecate, superseded_by S3641 | Landscape restating S3302-S3305; conditional column is not established. |
| S3302 | as above | refuted | S3307 | (d) deprecate, superseded_by S3650 | Tests 3, 4 are arithmetic; tests 1, 2 are sanity checks of S3647, S3650; `uses` backwards. |
| S3304 | S3642, S3643, S3649 | refuted | S3306 | (d) as above | Its Stage 2 "unconditional" needs the $s_1$ cap, which has no source. |
| S3304 | as above | refuted | S3307 | (d) as above | A computation should not `use` the claims it tests. |

## Roots

**S3284** (Theorem 5.1 of route 02). False: $D_7(d)=\Theta(d^3)$ as a capacity, since a $d$-subcube has $\binom d7$ layer points. Clause 1 misreads $T_*(2)$ of S3093, and S3093 itself is Wrong by R15. Clause 2 asserts four mechanisms at once on one web. Sorted:
- high 4-cells, ambient form: holds, S3640;
- low triples: holds, S3641, at the correct cost;
- domino: holds for paired fibres with no realized 3-subcell, S3651; at $\delta=2$ it stays open (R09);
- hub: not available. S3025(1) is a local inequality for layer points of $A_{12}$, and taking a hub cell out of the exceptional set needs the identity at its off-layer points.

**S3285**. The successor hypothesis S3642 is a Hilbert count of a subset of $\mathbb F_2^n$, the only count the closure pairing gives. S3642 is implied by its conclusion, so S3643 is an equivalence with S0622 at $k=7$ and is not a weakening.

**S3286**. Its budget omitted costs S3284 charges. S3644 keeps a quadratic budget by leaving all 3-cells and 4-cells on high pairs in the remainder. The $k=7$ clause has no successor, because S3643 already reaches S0622 at $k=7$.

**S3302**. Clause 4 display is false at $M=n^{7/3}/\log n$, where $M^3\log^7n=n^7\log^4n$. Clause 1 rests on S3090, S3093, Wrong by R15. Clause 2 is S2941(3), now implied by S3640. Clause 3 rests on S3089, Wrong by R15; S3651 is what remains. Clause 4 is S3641.

**S3304**. Clause 1 inclusion is backwards (S3102(2) has $\mathcal E_4^{\mathrm{cut}}\subseteq\mathcal E_4^{\mathrm{strat}}$) and "eliminated at zero cost" is not "empty". The route to S0622 is S3642, S3643, which does not pass through S3103. Clause 2: Regimes I and II are S3649, with the hypothesis on $s_1$ visible and a factor $\mu$ restored. "$R\le2$" stays a hypothesis, and S3187 cannot convert it to a rank bound (R19).

## Dependents

**S3303**, already `stated`. Stays `stated`; remove S3302 from `uses`, since only "at $k=7$ under the pruned stratification" refers to it. Clause 1: S3025 has no elementary-symmetric step, so that clause has no proof. Clause 2: the display needs $r_1+3m_2=O(\log n)$ and a definition of $m_2$. A coordinate-subcube $A_{T_4}$ with $d\gg\log n$ breaks it if such a cell exists, since its layer count is $\binom{d+1}7$. S3044 and S3144 in its `uses` are Wrong by R13, R17, so it is tainted either way. Candidate for deprecation; no use.

**S3306**. A landscape, not a theorem. Stage 1 at $k=7$ is S3302-S3304, Stage 2 "unconditional" needs the $s_1$ cap, Stage 3 leans on S3204-S3206 as S3305 does (review of S3305; R20 on S3205, S3206). Recommend `deprecated`, superseded_by S3641.

**S3307**. The review's reason needs a correction: the script's ids S3260-S3266 are stale names for S3300-S3306. Tests 1 and 2 do test drop-out and hull compression at $k=3$ (S3647, S3650); tests 3, 4 are arithmetic. Item 3 of the Statement mentions a Steiner ratio that verifies only $\binom d6/\binom d7=7/(d-6)$. Recommend `deprecated`, superseded_by S3650; S3647 and S3650 cite the script as a sanity check, not re-run.

## Cards stated on their own account

| card | split worthwhile? | cards | recommendation |
|---|---|---|---|
| S3280 | No for (1), contrary to the review's suggestion | none | (1) is S3260(1) (refereed) plus S2940(1),(2); only "codim $\le3$" is new and it is one line; a card would duplicate. (2) is false as written. (3) is S3640. `deprecated`, superseded_by S3640. |
| S3281 | No | remark in S3641 | (1),(2) are two lines of dimension count. "$\le T_*^{(4)}+2$ on coupled fibres" misreads S2943(2), which locks on $F_*(Q)$, not $A_Q$. (3) cost false. `deprecated`, superseded_by S3641. |
| S3282 | No | none | (1),(2) restate S3025(1),(2) at another threshold; "core-regular" undefined here; cost false. `deprecated`, superseded_by S3025. |
| S3283 | No | none | (2) is S3025(3)(b); (3) fails past $s=2$ (review). No use. `deprecated`, superseded_by S3025. |
| S3300 | Yes | S3647, S3648, S3649 | (1) as S3647, in the subset form. (2) as S3648, plain. (3) as S3649, direct proof, so S3182 is not a dependency. `deprecated`, superseded_by S3649. |
| S3301 | Yes for (1) | S3650 | (2) needs $d_{\min}\ge4$, undefined $r_1,m_2$, no use. `deprecated`, superseded_by S3650. |
| S3305 | No | none | Sound part is S3649 at $k\in\{3,5\}$. Rests on S3090, S3092 (R15), S3205 (R20), S3187 (R19). `deprecated`, superseded_by S3649. |

If the coordinator prefers to keep these `stated`, each needs its `uses` trimmed, or it stays tainted by the others in the cluster.

## Reach

- $S3642\Rightarrow S0622\Rightarrow S0023$: S3643 (proved) then S0623 (refereed).
- $S3645\Rightarrow S0045$: S3646 (proved).
- S3103: not reached, and not reachable by these cards. S3642 and S3103 are about different sets, thresholds and counts.
- S3649 reaches nothing by itself: the dimension of the terminal subcube depends on an uncontrolled number of steps.

## Flags for the coordinator

1. **Same false $D_k$ in sealed text outside route 02.** S2345, S2346, S2945, S2954, S2955, S2956 give $D_k$ the degree-$\lfloor k/2\rfloor$ form "by S2140". The slicing inequalities survive with S0041's $D_k$, but the rates do not: S2346's $(\log n)^{\lfloor k/2\rfloor}$ and S2955's $n^{7/3}/\log n$ become $(\log n)^k$ and $n^{7/3}/(\log n)^{7/3}$. These are `proved` or `refereed` cards; S2345 calls the formula "the exact flat-slice maximum of S2140".
2. **S3103 versus S3104.** S3103 defines $h$ as a layer count; S3102's inequality gives only the Hilbert count of S0047 (R15 on S3101; R11's condition 1 on S3000). So $S3103\Rightarrow S0622$ in S3104 is not justified as written, and the FRONTIER weight through S3104 is too optimistic. Same issue at S2345(1) and S3271, S3273. S3642 is stated to avoid it.
3. **Overlap with succ-01.** S3262 has the telescoped web of S3640, with closure on the refuted S3261 and an uncarded depth $e_{\mathrm{sh}}+3$. If succ-01 writes an equivalent, keep one; S3640's uniform depth $e_{\mathrm{sh}}+4$ needs no new lock.
4. **Dependency hygiene.** S3640-S3651 avoid S2947, S3044, S3089-S3093, S3140, S3144, S3163, S3182, S3183, all found Wrong or inapplicable. Their `uses` rest on S2940, S2941, S2952, S2462 (Correct or Minor yes in round 35), S2343, S2240, S0047, S0052, S2344, S2682 (refereed).
5. **Status.** S3642, S3645 are `stated`; the other ten are `proved` with no referee. S3640 is the one that needs an independent referee: every later card rests on it.
