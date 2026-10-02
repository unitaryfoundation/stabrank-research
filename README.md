# Stabilizer rank: towards a super-quadratic lower bound

Research notes (an Obsidian vault) on the stabilizer rank $\chi$ of magic states,
Dicke states and related targets. Goal: $\chi(T^{\otimes n})\ge n^{2+\epsilon}$;
current working form: exact $\chi(D^n_5)\ge n^{2+\epsilon}$ (ledger S0045), which
suffices by the exact transfer (S0043).

**Start with the ledger.** `ledger/` is the project's shared state, modelled on
the statement-DAG approach of the Prove2Me FLT formalization: one immutable card
per mathematical statement, proofs attached as pointers, status computed from the
dependency graph.

- `ledger/README.md`: the protocol.
- `ledger/FRONTIER.md`: what is open, tainted, or awaiting a referee (generated).
- `ledger/INDEX.md`, `ledger/GRAPH.md`: every card; the DAG (Mermaid, renders in Obsidian).
- `ledger/cards/`: the statements. Cards outrank everything else, PDFs included.

Rebuild after editing cards: `uv run python ledger/build.py`
(`--handoff ledger/handoff` writes a minimal bundle for a collaborator).

## Layout

| path | content |
|---|---|
| `ledger/` | statements, status, dependency graph, builder |
| `attacks/` | attack rounds: `roundNN-*/00-brief.md` (task), route files `NN-*.md` (agent reports), `NN-referee-MM.md`, `REPORT.md` (coordinator verdicts), `README.md` (table, resume notes). Cards cite these as proofs. |
| `writeup/` | paper drafts (`wstate/`, `dicke/`, `tclass/`, `paper/`). Some statements in older drafts are refuted or tainted; the ledger says which. |
| `literature/`, `LITERATURE.md` | literature notes and scoreboard |
| `scripts/` | verification scripts referenced by cards and papers |
| `dicke/` | the Dicke-state program (Russo): `paper/` (results-first manuscript, current PDF in `drafts/`), `notes/series/` (one vetted note per result, with the index in its README), `proofs/` (source proofs, exact certificates, search records), `computations/private_dicke/` (the exclusion pipelines, the Lean library sources, design notes, records). `dicke/README.md` has the status. |

Not in the repository: agent transcripts (`attacks/logs/`), third-party PDFs
(`literature/sources/`), the C++ search toolchain (separate repo `stabrank`),
and generated handoff bundles.

## History

This repository previously held the July–August 2026 notes on `frank_3`, the
quadratic uncertainty principle and $r(n)$ (2-adic rigidity, circuit ideal,
folding; see the git history before the ledger). Those lines were capped at
linear bounds and are superseded by the present programme; their results that
are still used are cited from cards.
