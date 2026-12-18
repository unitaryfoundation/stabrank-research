# Stabilizer rank of magic states

Both superquadratic questions for the stabilizer rank of $T^{\otimes n}$ are settled, each with an exponential bound. What is left is to improve the constants.

- **Exact rank.** Liu and Zhou proved that the exact stabilizer rank of $T^{\otimes n}$ grows exponentially, settling the original superquadratic goal. Their Proposition A.1 gives the explicit lower bound $c_T\ge 0.065626\ldots$ (card S43103), which rests on a lower bound on rectangular matrix multiplication that this project has not checked (S43101); the best bound free of that import is the ledger's own $c_T>0.0134620017$ (S41816).
- **Approximate rank.** Labib and Russo proved that for every $m\ge1$, every vector whose squared fidelity with $T^{\otimes m}$ is at least $2^{-m/3000}$ has stabilizer rank at least $2^{m/3000}$ (card S47913; [manuscript source](attacks/auto-S41800-projector-chain/projector-paper.tex)). So $\chi_\delta(T^{\otimes n})$ grows exponentially at every fixed error $\delta<1$, which settles the fixed-error goal S41800. The proof rests on Theorem 8.1 of the OpenAI preprint *Arithmetic tensor geometry*, which this project has not checked (S47912). Every step from that theorem to the bound is refereed twice in the ledger, apart from the Garcia–Stichtenoth tower, which is cited from the literature (S47909).
  The paper is [arXiv:2612.22763](https://arxiv.org/abs/2612.22763). It states the bound as $\chi_\delta\ge(1-\delta^2)\,2^{cm}$ for every $m\ge1$ and $0\le\delta<1$, with $c=0.003403$ for $T^{\otimes m}$ and $c=0.013612$ for $\mathrm{CCZ}^{\otimes m}$. That theorem is card S47921, proved through S47915 to S47920 and refereed twice as an implication from the same unchecked preprint (S47912). The bounds of its Theorem 1 are formalized in Lean 4 in [`lean-projector/`](lean-projector/README.md), conditional on a geometric interface taken from *Arithmetic tensor geometry* that the formalization does not prove.

The constants to improve are the exact exponent, with target $0.07$ (S43105), and the rate at fixed error: $0.003403$ for $T$ states and $0.013612$ for CCZ states (S47921; the first version of the proof gave $1/3000$, S47913). The argument of S47913 gives rate $0.01455$ at exponentially small error (S47914).

The [projector-chain notes](attacks/auto-S41800-projector-chain/README.md) map the cards of the approximate-rank proof. The [Round 65 guide](attacks/round65-exponent/README.md) covers the exact rank and the nine cards of its explicit lower bound. The [frontier](ledger/FRONTIER.md) lists what is open; its one goal card is now S43105, and the rate at fixed error has no goal card yet.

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
| `lean-projector/` | Lean 4 formalization of the approximate-rank bounds of [arXiv:2612.22763](https://arxiv.org/abs/2612.22763) |
| `scripts/` | verification scripts referenced by cards and papers |

## License

Copyright 2026 the stabrank-research contributors.

Unless otherwise indicated, the project's original code, Lean formalizations,
ledger entries, research notes, and documentation are licensed under the
[Apache License, Version 2.0](LICENSE) (`Apache-2.0`). This grant excludes
paper manuscripts and third-party material, which retain their own terms.

Unless you explicitly state otherwise, contributions you intentionally submit
for inclusion in the licensed work are covered by the same license, as
described in Section 5.
