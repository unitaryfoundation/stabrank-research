# Stabilizer rank of magic states and Dicke states

Both superquadratic questions for the stabilizer rank of $T^{\otimes n}$ are settled, each with an exponential bound. What is left is to improve the constants.

- **Exact rank.** Liu and Zhou proved that the exact stabilizer rank of $T^{\otimes n}$ grows exponentially, settling the original superquadratic goal. Their Proposition A.1 gives the explicit lower bound $c_T\ge 0.065626\ldots$ (card S43103), which rests on a lower bound on rectangular matrix multiplication that this project has not checked (S43101); the best bound free of that import is the ledger's own $c_T>0.0134620017$ (S41816).
- **Approximate rank.** Labib and Russo proved that for every $m\ge1$, every vector whose squared fidelity with $T^{\otimes m}$ is at least $2^{-m/3000}$ has stabilizer rank at least $2^{m/3000}$ (card S47911; [manuscript source](attacks/auto-S41800-projector-chain/projector-paper.tex)). So $\chi_\delta(T^{\otimes n})$ grows exponentially at every fixed error $\delta<1$, which settles the fixed-error goal S41800. The proof rests on Theorem 8.1 of the OpenAI preprint *Arithmetic tensor geometry*, which this project has not checked (S47901). Every step from that theorem to the bound is refereed twice in the ledger, apart from the Garcia–Stichtenoth tower, which is cited from the literature (S47909).

The constants to improve are the exact exponent, with target $0.07$ (S43105), and the rate $1/3000$ at fixed error (S47911; the same argument gives rate $0.01455$ at exponentially small error, S47908). The fifth Dicke layer remains an independent milestone.

The [projector-chain notes](attacks/auto-S41800-projector-chain/README.md) map the cards of the approximate-rank proof. The [Round 65 guide](attacks/round65-exponent/README.md) covers the exact rank and the nine cards of its explicit lower bound. The [frontier](ledger/FRONTIER.md) lists the full set of reductions; S41800 stays listed there until the preprint theorem behind S47901 is carded.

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
