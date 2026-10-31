# Round 38: prove the stated cards

Date 2026-10-31, branch `helium`. After rounds 36 and 37 every `proved` theorem, proposition and lemma has had a referee. This round attacks the 57 theorems, propositions and lemmas that are `stated`. Conjectures and questions are out of scope.

Most of these cards once had a proof that a referee rejected. Each card's History says what was missing. Read that as a lead, not as settled fact: the reviewer may be wrong about what is needed.

## Tools

**Bash is forbidden and is blocked outright.** Use Read, several calls in one message, and Glob and Grep if you have them. Use Write and Edit for your own files only. Never touch `ledger/`: the coordinator applies your plan. Do not open `attacks/dicke-program/` or `writeup/dicke-proxy/`. No computation is available, so everything must be proved by hand.

Skeleton file first, every write at most 80 lines. Append in small pieces.

## Before you start

Read `ledger/README.md`. For each object involved, search `ledger/INDEX.md` and `ledger/cards/` first. Many results you need are already sealed, and many cards here have a sound core on another card.

## Outcomes

Give every card in your list exactly one outcome.

- **A. Proved as sealed.** A complete proof of the exact sealed Statement.
- **B. True core.** The sealed text is false, meaningless or overclaims, and a narrower statement holds. If a live card already holds it, name that card. If not, write and prove a successor card.
- **C. Refuted.** An explicit counterexample to the sealed Statement, which you have attacked yourself.
- **D. Still open.** State the exact missing lemma, what you tried, and why it failed. If you proved something partial and useful, card it.

An honest D is a good result. A proof with a gap is not: an independent referee reads every claim, and a false proof costs more than an open card. Do not write "clearly", "similarly" or "by the same argument" over a step you have not checked.

## Proof rules

- Cite only cards with status `proved` or `refereed`, each with the exact clause used, after reading that clause. A `stated` card may be used only if you prove it first in your own group.
- Never cite a refuted or deprecated card. Check its `superseded_by`, and read the successor.
- If a card's setting leaves a term undefined, say which reading you take. If two readings differ in truth value, treat that as a fault of the card under outcome B.
- Test each new statement on a small example before relying on it.
- Respect ranges: check $k=1$, $k=2$, $M=1$, empty cells, zero targets and $\psi=0$ where the statement allows them.

## Output

All in `attacks/round38-prove/`, where Pnn is your group:

- `Pnn-report.md`, at most 150 lines: the table `| card | outcome | target | reason, at most 25 words |`, then each D with its missing lemma, then flags not chased.
- `Pnn-note.md`: every proof, each under a heading with the card's id. A reader must be able to check it without your report.
- `plan-Pnn.jsonl`: one JSON object per line, one line per card acted on.
- `cards-Pnn/`: your new cards, one file each, named `S0000-slug.md` with the real id, following `ledger/TEMPLATE.md`. Use `status: proved`, `date: 2026-10-31`, `round: attacks/round38-prove`, `proofs` pointing at your note, `related` including the root, and exact `uses`.

## Plan line fields

- `id`: the card acted on. For a new card, set `new_card: true`.
- `source`: your report file name.
- `outcome`: "A", "B", "C" or "D".
- `claim`: "proved" for outcome A. The coordinator sends it to a referee before anything changes.
- `proofs_add`: list of paths, for outcome A.
- `status`: omit for A and D. Use "deprecated" with `superseded_by` for B, and "refuted" for C.
- `superseded_by`: one id, or omit.
- `uses_remove`, `uses_add`, `related_add`: lists of ids, or [].
- `note`: one sentence, at most 40 words, for the card's History, naming your report by full path. LaTeX in $...$.
- `doubt`: omit, or a short string if the coordinator must decide.

Your final message: the outcome of each card, the missing lemmas, and the flags not chased.
