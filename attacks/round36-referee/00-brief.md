# Round 36: referee of the foundations

Date 2026-10-30. Branch `neon`, from `main` at a1ddc37. Coordinator: Claude, for Farrokh Labib.

## Why

Round 35 (`attacks/round35-repair/README.md`) rejected about 40 percent of the 207 cards it checked. Two groups remain unchecked and carry most of the ledger:

- **Group A:** 105 refereed round-31 cards that nobody rechecked. 104 of them rest on one referee file, which also passed cards round 35 rejected. S2400, S2420 and S2401 each have over 400 cards downstream.
- **Group B:** the 28 most-used of the 318 unrefereed cards written in round 35, including S4060 with 214 cards downstream.

A second pass (batches N19 and up) covers three more groups, each batch with a list file giving every card and proof pointer by absolute path:

- **New cards:** the 90 most-used of the 337 unrefereed cards from rounds 35 and 36.
- **Top old cards:** the 30 most-used refereed cards of rounds 1-30 without a Lean proof.
- **Sample:** 24 cards drawn at random from the other 173 such cards, to estimate an unbiased error rate. Check them as carefully as any other, however minor they look.

## Rules

- **Bash is forbidden and blocked.** Use Read, several calls in one message, and Write and Edit for your own file. Use Glob and Grep if you have them. Run no scripts, no builds, no git.
- Never touch `ledger/`. Write only your own file, `attacks/round36-referee/referee-NNN.md`, at most 200 lines. Skeleton file first, every write at most 80 lines.
- Do not open `attacks/dicke-program/` or `writeup/dicke-proxy/`: they are private. Where a card points there, use its other pointers; if none suffices, the verdict is Unverifiable.
- Read `ledger/README.md` first. Math in `$...$`. Cards outrank route files, PDFs and drafts.
- **Judge independently.** Do not open `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md` or any other referee file, and do not read a card's History, until your own verdict on that card is written. Group B: do not read the author's report on a card before your verdict either; its proof pointer is what you check.

## Method

For each card in your batch:

1. Read the Statement, `uses` and `proofs`. Open the proof pointer and read enough to check every clause of the sealed Statement against what the proof proves. Open a card in `uses` when a step rests on it.
2. Verdict, one of:
   - Correct: every clause is proved by the pointer, relying only on cards in `uses`.
   - Minor: a slip you repaired in at most three lines; the sealed Statement holds.
   - Gap: a step is missing or unjustified; the Statement may still be true.
   - Overclaimed: a clause is not what the proof proves (wrong range, extra claim), and you found no counterexample.
   - Wrong: an explicit counterexample to a clause of the sealed text.
   - Unverifiable: a computation with no runnable evidence, or a pointer that cannot be found.
3. A Wrong verdict on these cards is expensive, so attack your own counterexample before recording it. It must be a legal decomposition or object meeting every hypothesis as sealed, and the sealed conclusion must really fail. Non-minimal decompositions are legal unless the card assumes minimality. Check small cases by hand, and write the check so a reader can repeat it.
4. Common failures in round 31, worth checking first: a hypothesis in the proof that the card drops; an in-layer count where the proof gives a Hilbert function; a sealed clause that is not in the route; a closed form that disagrees with its recursion; undefined symbols; cited cards that do not say what is claimed.

Be adversarial. The question is whether the proof proves the sealed text, clause by clause, not whether the result looks true.

## Report format

1. Table, one row per card: `| id | verdict | holds as sealed? (yes/no/unknown) | decisive reason, at most 40 words |`.
2. **Clauses that stand:** for each card that is not Correct or Minor, list the clauses that hold, since users may need only those.
3. **`uses` corrections:** for each card, any card invoked but not listed, and any listed but never invoked.
4. **Notes:** at most 8 lines per card: the step checked, the counterexample, or the missing step.
5. **Flags outside the batch:** one line each. Do not chase them.

Your final message: the table and the flags.

## Batches

Group A:

| batch | cards | proof file in `attacks/round31-argon/` |
|---|---|---|
| N01 | S2400-S2405 | 06-outside-layer-3cell-protrusion.md |
| N02 | S2420-S2424 | 07-repair-s2144-outside-layer-carry.md |
| N03 | S2540-S2545, S2580 | 13-dicke-k2-k3-outside-protrusion.md, 15-referee-round30-waves22-31.md |
| N04 | S2560-S2569 | 14-extremal-flats-krawtchouk-fanout.md |
| N05 | S2620-S2625, S2640-S2644 | 17-s2422-zero-vanishing-lowdim-cells.md, 18-iterated-component-collapse-3cells.md |
| N06 | S2660-S2669 | 19-top-shell-valuation-induction.md |
| N07 | S2680-S2686, S2800 | 20-top-shell-4overlap-parity-hyperplane.md, 26-point-anchored-hyperplane-ov3.md |
| N08 | S2740-S2746 | 23-lower-weight-shells-pinning.md |
| N09 | S2760-S2766 | 24-swap-pair-subcube-protrusion.md |
| N10 | S2780-S2785, S3220-S3223 | 25-local-sl-punctured-kraft-slicing.md, and each card's own pointer |
| N11 | S2820-S2827 | 27-layer-hull-compression-k2-k3.md |
| N12 | S2840-S2845 | 28-affine-plane-3point-protrusion-k3-k5.md |
| N13 | S2860-S2865 | 29-quadric-atom-bent-cover-obstruction.md |
| N14 | S2880-S2888, S2901-S2903 | 30-telescoping-coset-hub-elimination.md, 31-single-flat-l1-m7-m8-s2108.md |

A range names the group A cards in it only: a card in the range that is refuted, deprecated, or not `refereed` is not in the batch.

Group B:

| batch | cards | proof pointers |
|---|---|---|
| N15 | S3620, S3621, S3622, S3623, S3640, S4041, S4060 | each card's `proofs` |
| N16 | S3783, S3785, S3786, S3787, S3788, S3789, S3790, S3795, S4070, S4071 | each card's `proofs` |
| N17 | S3800, S3801, S3805, S3806, S3971, S4031 | each card's `proofs` |
| N18 | S3750, S3923, S3926, S3774, S3775 | each card's `proofs` |

## Coordinator afterwards

Correct, and Minor with "yes", move a card to or keep it at `refereed`. Wrong makes it `refuted`, with the counterexample pointer in Evidence. Any other verdict goes in History. Wrong cards then get successors and their users are re-pointed, as in round 35, before the build, the round README and the PR.

## Second step: successors and re-pointing

Date 2026-10-30. The referees rejected 39 of the 105 round-31 cards as sealed. Most failures are one clause of a compound card, and most users need only the clauses that stand. The 28 round-35 cards all held. Your job is to keep the ledger honest with the least change: narrow successors, exact re-points.

### Tools

**Bash is forbidden and is blocked outright.** Use Read, several calls in one message. Use Write and Edit for your own files. Use Glob and Grep if you have them. Every file you need is listed by absolute path in your list file. Never touch `ledger/`: the coordinator applies your plan.

Skeleton file first, every write at most 80 lines. Do not open `attacks/dicke-program/` or `writeup/dicke-proxy/`.

### Output

All in `attacks/round36-referee/`, where X is your group:

- `ZX-report.md`, at most 150 lines: the table `| root | clause used | user | action | target | reason, at most 25 words |`, then real losses, then flags not chased.
- `plan-ZX.jsonl`: one JSON object per line, one line per card acted on.
- `cards-ZX/`: your new cards, one file each, named `S0000-slug.md` with the real id, following `ledger/TEMPLATE.md`.
- `ZX-note.md`: only if a proof is not already in a repository file.

### What to do

1. **Each Wrong card in your list.** Read its row, its "Clauses that stand" and its notes in the referee file. Write one successor stating exactly what stands, with the false clause dropped or corrected as the referee says. Use the next ids in your block. Keep the true clauses together in one successor unless users need them apart: the aim is a drop-in replacement. `status: proved` with `proofs` pointing at the route file and, if the repair is in a referee file or your note, at that file too. Write `kind`, an ASCII `title`, `date: 2026-10-30`, `round: attacks/round36-referee`, `related` including the root, and `uses` as in the root minus what the proof does not invoke, with any correction from the referee's report. The Description says what was wrong and what changed.
2. **Each listed user.** Read the user card and find which clause of the root it invokes. Then emit a plan line: re-point to the successor if the clause stands, drop the edge if nothing is really invoked, or set `status: stated` and name the missing step if it needs the false clause. Use `status: refuted` only with an explicit counterexample. A user that needed a false clause is a real loss: say so.
3. **Overclaimed or Gap cards in your list.** If a one-line change makes the card true and proved, write the corrected card and recommend `deprecated` with `superseded_by`. Otherwise leave it.
4. **`uses` corrections.** The referee file lists cards invoked but not listed, and cards listed but never invoked, for your whole batch. Emit a plan line for each.

Reuse existing cards when one already holds the claim. Do not referee further cards. If a user's proof rests on some other doubtful card, record it under flags and move on.

### Plan line fields

- `id`: the card acted on. For a new card of yours, set `new_card: true`.
- `source`: your report file name.
- `status`: omit if unchanged, else "refuted", "deprecated" or "stated".
- `superseded_by`: omit if none, else one id. Give one for each root. Required with "deprecated".
- `uses_remove`, `uses_add`, `related_add`: lists of ids, or [].
- `note`: one sentence, at most 40 words, for the card's History, naming your report by full path, e.g. `attacks/round36-referee/Z1-report.md`. LaTeX in $...$.
- `doubt`: omit, or a short string if the coordinator must decide.

Check your lines: JSON valid, each `uses_remove` in the card's current `uses`, each id exists, no cycle.

Be exact and modest. Your final message: the number of plan lines, the real losses, and the flags not chased.
