# Round 35: repair of round 32 and referee pass on the discarded promotions

Date 2026-10-30. Branch `krypton`, on top of commit 1de1032. Coordinator: Claude, for Farrokh Labib.

## Purpose

1. Successor cards for the refuted round-32 roots, and corrected forms where the review names one, so that the 60 tainted cards can be re-pointed or honestly demoted.
2. Independent referee of the 185 cards whose round-32 blanket promotion to `refereed` was discarded (list: `attacks/round32-krypton/cards-15/REFEREE-PROMOTIONS.md` minus S3540-S3553, S2981, S3025).
3. Re-card route 35 (argon) Theorem 2.1 to replace S2981.

## Rules for every agent

- Tools: Read, Write, Edit, and Bash for read-only search only (grep, find, ls, sed -n). Run nothing else: no scripts, no builds, no git.
- Do not open `attacks/dicke-program/` or `writeup/dicke-proxy/`: they are private. Where a card points there, use its other pointers; if none suffices, the verdict is Unverifiable.
- First action: Write your output file as a skeleton (headers only). Every later write or edit is at most 80 lines; append in pieces. An agent that reads long files and then writes everything in one turn dies at the output cap.
- Never touch `ledger/`. Only the coordinator edits cards. Write only into `attacks/round35-repair/`, under the file names your prompt gives.
- Read `ledger/README.md` first. `## Statement` sections are immutable: cite cards by id, never restate them. Grep `ledger/INDEX.md` for an object before stating anything new.
- Cards outrank route files, PDFs and drafts.
- Math in `$...$`; card titles in plain ASCII.
- The coordinator review `attacks/round32-krypton/17-referee-coordinator-review.md` gives, for every round-32 card, the verdict and the decisive reason (section 3 tables). A refuted card's `## Evidence` holds the counterexample.

## Referee agents (R01 to R20)

Output: `attacks/round35-repair/referee-RNN.md`, at most 160 lines.

For each card in your batch:

1. Read the card: Statement, `uses`, `proofs`.
2. Open the proof pointer (route file; section or anchor). Read enough of the route file to check every clause of the Statement against what the route proves. Open cards in `uses` when a step rests on them.
3. Verdict, one of:
   - Correct: every clause is proved by the pointer, relying only on cards in `uses`.
   - Minor: a slip you repaired in at most three lines; the sealed Statement holds.
   - Gap: a step is missing or unjustified; the Statement may still be true.
   - Overclaimed: a clause of the Statement is not what the proof proves (wrong range, extra claim).
   - Wrong: a counterexample; give it explicitly.
   - Unverifiable: a computation with no runnable evidence, or a pointer that cannot be found.
4. Record one table row per card, `| id | verdict | holds as sealed? (yes/no/unknown) | decisive reason, at most 40 words |`, and below the table at most 8 lines per card: the step checked, the counterexample or the missing step, the clause at fault.

No status edits. The coordinator applies: Correct, and Minor with "yes", become `refereed` with your file as referee; Wrong becomes `refuted`; every other verdict is recorded in History with the status unchanged.

Be adversarial. These cards were promoted once without a check. The question is whether the proof proves the sealed text, clause by clause.

## Successor agents (succ-01, succ-0203, succ-04, succ-05a, succ-05b, succ-07, succ-14, succ-13-15, succ-10-12)

Output: `attacks/round35-repair/succ-XX-report.md` (at most 160 lines); card files in `attacks/round35-repair/cards-succ-XX/`, one file per card from `ledger/TEMPLATE.md`, at most 80 lines each; and, when a corrected statement needs a proof that is not in the route file, a note `attacks/round35-repair/succ-XX-note.md` holding that proof (append in pieces of at most 80 lines).

For each refuted root in your list:

1. Read the refuted card (Statement and Evidence), its verdict row in the review (section 3), and the route section its `proofs` point at.
2. Decide the corrected statement: what the route actually proves, or the weakest true and useful form. The review often names it ("route Thm 1.1 is the intended version", "true for d >= 3", "needs e_sh + 3"). One claim per card. If the root was compound, write one successor per surviving clause and drop the false clauses. Write no successor for a clause that has neither a proof nor a use.
3. Write the successor card: next id from your block; `kind`; ASCII `title`; `status: proved` with a `proofs` pointer to the route section or to your note, else `status: stated` with the missing step named in Description; `uses` listing every card the proof invokes, definitions included; `related` including the refuted root; `tags`; `date: 2026-10-30`; `round: attacks/round35-repair`. The Description says what was wrong with the root and what changed.
4. Verdict on the root: `refuted` (a clause of the sealed statement is false; status stays, the coordinator adds `superseded_by`) or `deprecated` (the statement is at fault only in its range or a definition, no clause false).
5. For every dependent listed in your prompt (cards whose weakest link is this root): read its Statement and the step where it invokes the root. Say one of: (a) re-point, the proof goes through with the successor in place of the root; (b) demote to stated, the successor is weaker than the step needs, name the missing step; (c) refute, the dependent is false, give the counterexample; (d) deprecate, the dependent restates the root. Fold in the review's own verdict on the dependent; many are already `stated` or `refuted` on their own account.
6. Report table: `| root | successor id(s) | root verdict | dependent | action | reason, at most 30 words |`.

Id blocks: succ-01 S3620-S3639; succ-0203 S3640-S3659; succ-04 S3660-S3679; succ-05a S3680-S3689; succ-05b S3690-S3699; succ-07 S3700-S3719; succ-14 S3720-S3739; succ-13-15 S3740-S3749; succ-10-12 S3750-S3759; recard-35 S3760-S3779. Take ids in order from the start of your block.

## Re-card agent (recard-35)

Read `ledger/cards/S2981-*.md` (Statement and History), the paragraph on S2981 in section 2 of the review, and Theorem 2.1 and Section 7 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`. Write cards in `attacks/round35-repair/cards-recard-35/` stating exactly what Theorem 2.1 proves, one claim per card, `status: proved` with the pointer to the route theorem, `uses` as in S2981 minus what the proof does not invoke, `related: [S2981]`. Then, for each card that uses S2981 (S2983, S2984, S2985, S2986, S3380, S3381, S3382, S3383, S3389, S3460, S3541, S3562, S3563), find the step where S2981 is invoked and say whether a successor covers it (re-point, naming the successor) or not (demote to stated, naming the clause). Report: `attacks/round35-repair/recard-35-report.md`.

## Coordinator afterwards

Adds the cards to `ledger/cards/` with the recommended statuses, sets `superseded_by` on the roots, re-points `uses`, applies the referee verdicts, rebuilds with `uv run python ledger/build.py`, and commits on `krypton`.

## Wave 2: repair of the older cards the referees rejected

Date 2026-10-30. ## Why

Referees R01-R20 (`attacks/round35-repair/referee-R*.md`) checked 185 round-31 and older cards: 69 Wrong, 43 Overclaimed, 5 Gap. In many cases the route theorem is sound and only the sealed card misstates it. Refuting the Wrong cards taints about 170 more, including cards already refereed, so each Wrong card needs a successor stating what is actually true.

### What each W2 agent does

Output: `attacks/round35-repair/W2-X-report.md` (at most 200 lines), cards in `attacks/round35-repair/cards-W2-X/`, and a note `attacks/round35-repair/W2-X-note.md` only if a proof is not already in a route file.

1. **Wrong cards.** Read the referee's row and notes for the card. Read the route theorem. Write a successor stating what the route proves with the false clause dropped or corrected, one claim per card. Set `status: proved` and point `proofs` at the route section or your note when every step is there; else `stated`, naming the missing step. A card with several true clauses that different dependents use gets one successor per clause in use. A clause nobody uses and that has no proof gets no successor.
2. **Overclaimed or Gap cards.** If the sealed Statement is false, or a one-line change of hypothesis makes it true and proved, write the corrected card and recommend `deprecated` with `superseded_by`. If the fix is not within reach, say so and leave it.
3. **Dependents.** For each dependent listed for you, find the step that invokes the rejected card and say which clause it needs. Action: (a) re-point, naming the successor; (b) drop the `uses` entry, the card is not really invoked; (c) demote to stated, naming the missing step; (d) refute, with the counterexample.
4. Computation cards rated Overclaimed: no successor. They keep their History note.
5. Check `attacks/round35-repair/cards-*/` and `attacks/round35-repair/*-report.md` before writing a successor another agent may already hold. Wave-1 agents hold the refuted round-32 cards; recard-35 holds S2981 with ids from S3760.

Report table: `| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |`.

Be exact and modest. A dependent that needed a false clause is a real loss, and saying so is the right result. Do not state anything beyond what a proof in the repository supports.

### Groups

#### W2-A

Id block S3780-S3799. Route files: attacks/round31-argon/04-telescoping-block-elimination-dicke.md, attacks/round31-argon/09-single-flat-l1-code-merging.md, writeup/series/03_linear_lower_bound.tex, writeup/series/07_fidelity_and_blocks.tex, writeup/series/08e_free_weights_norms.tex.

- Wrong cards: S2361, S2362, S2363, S2460, S2461, S2463, S2464, S2466.
- Overclaimed or Gap, not computations: S0348, S2465.
- Dependents to classify: S2465, S2764, S2766, S2881, S2883, S2884, S2887, S2888, S2889, S2903, S2904, S2941, S3021, S3022, S3023, S3024, S3025, S3027, S3224, S3401.

#### W2-B

Id block S3800-S3819. Route files: attacks/round31-argon/10-punctured-cell-l2-kraft.md, attacks/round31-argon/11-loopy-hypergraph-01-depth.md, attacks/round31-argon/12-approx-degree-feature-clustering.md.

- Wrong cards: S2484, S2502, S2504, S2520.
- Overclaimed or Gap, not computations: S2483, S2506.
- Dependents to classify: S2485, S2486, S2488, S2503, S2505, S2506, S2507, S2509, S2510, S2521, S2683, S2784, S2801, S2802, S2842, S2843, S2844, S2860, S2864, S2865, S2905, S2944, S2950, S2957, S2964, S2980, S2982, S3060, S3121, S3224, S3363, S3522, S3524.

#### W2-C

Id block S3820-S3839. Route files: attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-2, attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-4, attacks/round31-argon/21-column-class-meet-3way-k3.md, attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md, attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-1, attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-2, attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-3, attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-4.

- Wrong cards: S2602, S2706, S2723.
- Overclaimed or Gap, not computations: S2707, S2708, S2726.
- Dependents to classify: S2726, S2728, S2784, S2922, S2923, S3242.

#### W2-D

Id block S3840-S3859. Route files: attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md, attacks/round31-argon/34-singleton-pinning-downward-cascade.md.

- Wrong cards: S2945, S2946, S2947, S2953, S2954, S2961.
- Overclaimed or Gap, not computations: S2942, S2949, S2950, S2951, S2955, S2956.
- Dependents to classify: S2949, S2955, S2956, S2958, S2959, S2962, S2963, S2964, S2965, S3275, S3277, S3462.

#### W2-E

Id block S3860-S3879. Route files: attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md, attacks/round31-argon/36-leader-pair-absorption-k3-k5.md.

- Wrong cards: S2983, S2984, S2985, S2986, S3001, S3003, S3004.
- Overclaimed or Gap, not computations: S2980, S3005.
- Dependents to classify: S3005.

#### W2-F

Id block S3880-S3899. Route files: attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md, attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md.

- Wrong cards: S3026, S3028, S3029, S3044.
- Overclaimed or Gap, not computations: S3023, S3027, S3040.
- Dependents to classify: S3045.

#### W2-G

Id block S3900-S3919. Route files: attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md, attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md.

- Wrong cards: S3063, S3064, S3065.
- Overclaimed or Gap, not computations: S3060, S3061, S3062, S3066, S3100, S3101, S3102, S3104, S3105, S3106.
- Dependents to classify: S3066.

#### W2-H

Id block S3920-S3949. Route files: attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md.

- Wrong cards: S3080, S3081, S3082, S3083, S3084, S3088, S3089, S3090, S3091, S3092, S3093.
- Overclaimed or Gap, not computations: S3087.
- Dependents to classify: S3085, S3086, S3087, S3268, S3321, S3565.

#### W2-I

Id block S3950-S3969. Route files: attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#sec-7, attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-11, attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-21, attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-31, attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-41, attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-51, attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-61, attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md.

- Wrong cards: S3125, S3140, S3141, S3143, S3144, S3145.
- Overclaimed or Gap, not computations: S3120, S3121, S3122, S3123.
- Dependents to classify: S3142, S3146.

#### W2-J

Id block S3970-S3989. Route files: attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md.

- Wrong cards: S3160, S3161, S3162, S3166, S3167.
- Overclaimed or Gap, not computations: S3164.
- Dependents to classify: S3163, S3164, S3380, S3381, S3382, S3383, S3522.

#### W2-K

Id block S3990-S4009. Route files: attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-1, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-2, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-3, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-4, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-5, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-6, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-7, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-8, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-9.

- Wrong cards: S3182, S3183, S3185, S3186, S3188.
- Overclaimed or Gap, not computations: S3181, S3184, S3187.
- Dependents to classify: S3184, S3187, S3562, S3563.

#### W2-L

Id block S4010-S4029. Route files: attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md, attacks/round31-argon/48-computational-wave3-chained-pipeline.md.

- Wrong cards: S3200, S3201, S3202, S3203, S3204, S3205, S3246.
- Overclaimed or Gap, not computations: none.
- Dependents to classify: S3206, S3247, S3382, S3383.

### Extra checks

- W2-A: S0348 is overclaimed only by a missing range ($n\ge3$); write the corrected card. Do not open private directories.
- W2-E: also re-referee `ledger/cards/S2802-*.md` against route 26 Theorem 3.1. R11 reports (`referee-R11.md`) that the route passes but the sealed card uses an in-layer $\Omega_T^\circ$ and applies S0052 locally to one hull, which is the S3261 gap. S2804 uses S2802(2) in the strong form. Record the verdict in your report; write a successor if needed.
- W2-L: also referee `ledger/cards/S2641-*.md`: R20 reports that S2641(2) fails (`referee-R20.md`, S3246).

## Wave 3: repair of the foundation cards

Date 2026-10-30. ## Why

Referees X1-X4 (`attacks/round35-repair/referee-X*.md`) checked already-refereed cards the repair had flagged, and rejected most. After wave 2's plan, 90 live cards still use a rejected card directly.

### Stop rule

This is the last wave. Do not referee further cards. If a user's proof turns out to rest on some other doubtful card, record the flag in your report and move on. Do not chase it.

### What each W3 agent does

Output: `W3-X-report.md` (at most 150 lines), `plan-W3-X.jsonl` (one JSON action per card, read by the coordinator's script), cards in `cards-W3-X/`, and `W3-X-note.md` only if a proof is not already in a repository file. All in `attacks/round35-repair/`.

1. For each root, read its verdict in `referee-X*.md` or `referee-R*.md`, and the successors other agents already wrote: grep `cards-*/` and the `*-report.md` files. Reuse them. Write a new card only for a true clause that users need and no card holds.
2. For each live user listed for you, find the step that invokes the root and which clause it needs. Then emit one plan line: re-point (`uses_remove` the root, `uses_add` the target), drop the edge if it is not really invoked, or `status: stated` naming the missing step. A user that needed a false clause is a real loss: say so. Use `refuted` only with an explicit counterexample.
3. A user may be a new card under `cards-*/`: then set `new_card: true`. If its Statement text cites a rejected card, add `statement_replace`: a list of `[old, new]` id pairs, which the coordinator applies before sealing. The replacement must keep the Statement true and meaningful.
4. Give each root a `superseded_by` line if it has none and a successor exists.

Report table: `| root | clause used | user | action | target | reason, at most 25 words |`, then a short list of real losses and of flags not chased.

Be exact and modest. Check your plan lines: JSON valid, each `uses_remove` is in the card's current `uses`, each id exists, no cycle.

### Groups

#### W3-A

Id block S4030-S4039. S2344: X4 says its true clauses are already in S2400(1),(2) and S2401(1),(2), so most users are a mechanical re-point. S2622: only the closed form for $d_{\mathrm{cut}}(m)$ is false; recursion and clauses 1, 3 stand (`referee-X4.md`).

Live users by root:

- S2622: S2623, S2625, S2962, S2964, S3020, S3021, S3022, S3042, S3066, S3163, S3240, S3247, S3361, S3366, S3368, S3369, S3460, S3562, S3856, S3982.
- S2344: S2625, S2643, S2660, S2680, S2684, S2705, S2784, S2880, S2943, S2952, S3066, S3651.
- S2641: S3247.

#### W3-B

Id block S4040-S4049. W2-A wrote S3797 (notation and sectors) and S3798 (corrected slicing). `referee-X2.md` lists the clauses that stand and gives a repair that keeps the lower bounds on $M$; card that repair if users need it, marked as new. Many users are new cards whose Statement names S2883 only for notation.

Live users by root:

- S2883: S3002, S3021, S3024, S3025, S3066, S3744, S3875, S3880, S3881, S3882, S3883, S3884, S3885, S3886, S3887, S3888, S3889, S3893, S4006.
- S2884: S2890, S3180, S3223, S3225, S3888.
- S2886: S2890, S3225, S3889.
- S2887: S2888, S2890, S3225.
- S2889: S2890, S3225, S3744, S4006.

New cards whose Statement cites a rejected card: S3744, S3875, S3880, S3881, S3882, S3883, S3885, S3886, S3887, S3888, S3889, S4006.

#### W3-C

Id block S4050-S4059. S2801: only the last clause of (3) is false, and the lock in (1) needs $\Omega_T^\circ\setminus U_{\le T_*}$; hull law, identity and budget stand. S3800-S3804 and W2-E's S3874, S3876, S3878, S3879 are candidate targets. `referee-X1.md` has the detail. No clause of S2805 stands.

Live users by root:

- S2801: S2940, S2944, S2957, S2964, S2982, S3000, S3124, S3165, S3206, S3244, S3245, S3260, S3265, S3382, S3383, S3769.
- S2802: S3388.
- S2803: S3025.
- S2804: S2948.
- S2805: S3025, S3225, S3388.

#### W3-D

Id block S4060-S4069. S2345(1) is false in the in-layer form (Example E of `referee-X4.md`). The true form has S0041's $D_k$, Hilbert $h$, and every high piece above the threshold, shallow included: write it. Check S2880(3) and S3220(2), which may hold it already. S2346 stands only with S0041's $D_k$, Hilbert $h$ and rate $(n/\log n)^k$, and the implication from S2149 is not proved: write the correct card and say what happens to the `assumes`/`concludes` chain to S0622 and S0023. Treat S2244 and S2826(1) the same way.

Live users by root:

- S2345: S2346, S2624, S2625, S2643, S2645, S2669, S2670, S2671, S2705, S2865, S2890, S2941, S2957, S3066, S3560.
- S2346: none left.
- S2826: S3225.
- S2244: none left.

New cards whose Statement cites a rejected card: S3906, S3982.

#### W3-E

Id block S4070-S4079. `referee-X3.md` lists the clauses of S2905, S2906, S3224 that stand. Also verify X3's counterexample to S2900(3) ($M=2$, $\tau_2=i^x(-1)^y$, $v=(\frac12,\frac12)$) and report its users; S2902 Case C at $M=8$, S2108 and S2221(3) are recorded flags only. Most other roots here have one user, already treated by a wave-2 agent as a stated card: finish the re-point or drop the edge. The Statements of S3700, S3701 cite S3164 and S3707 cites S3160, and all should cite S3970.

Live users by root:

- S2905: S3369, S3463.
- S2906: S3369, S3383, S3463.
- S3224: S3400, S3406, S3564, S3565.
- S3386: S3388, S3389.
- S3387: S3388, S3389.
- S3044: S3303.
- S3144: S3303.
- S3301: S3303.
- S2953: S3322.
- S3362: S3369.
- S3246: S3247.
- S3166: S3388.
- S3162: S3522.
- S2463: S3463.
- S3001: S3325.
- S3101: S3278.
- S3060: S3066.
- S3061: S3066.
- S3062: S3066.
- S3063: S3066.
- S3064: S3066.
- S3065: S3066.
- S3200: S3206.
- S3201: S3206.
- S3202: S3206.
- S3203: S3206.
- S3204: S3206.
- S3205: S3206.
- S3384: S3389.
- S3100: S3831.

New cards whose Statement cites a rejected card: S3700, S3701, S3707.
