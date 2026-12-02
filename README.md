# Stabilizer rank of magic states and Dicke states

Liu and Zhou proved that the exact stabilizer rank of $T^{\otimes n}$ grows exponentially, settling the original superquadratic goal. Their Proposition A.1 gives the explicit lower bound $c_T\ge 0.065626\ldots$ (card S43103), which rests on a lower bound on rectangular matrix multiplication that this project has not checked (S43101); the best bound free of that import is the ledger's own $c_T>0.0134620017$ (S41816). The two open goals are to raise the exponent to $0.07$ (S43105) and to establish superquadratic rank at fixed approximation error (S41800). The fifth Dicke layer remains an independent milestone.

The [Round 65 guide](attacks/round65-exponent/README.md) links the settled goal, the two open questions, and the nine cards of the explicit lower bound. The [frontier](ledger/FRONTIER.md) lists the full set of reductions.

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
| `attacks/` | attack rounds (`attacks/dicke-program/` holds the Dicke program's proofs, exact certificates, search records, and pipelines; see its README): `roundNN-*/00-brief.md` (task), route files `NN-*.md` (agent reports), `NN-referee-MM.md`, `REPORT.md` (coordinator verdicts), `README.md` (table, resume notes). Cards cite these as proofs. |
| `scripts/` | verification scripts referenced by cards and papers |
