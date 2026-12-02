# Working in this repository

The ledger under `ledger/` is the project's shared state. Cards outrank every PDF and draft.

## Before any mathematical work

1. Read `ledger/README.md` (the protocol). When you work on one card, read its dossier `ledger/dossiers/dossier-<id>.md` instead of the generated reports: it has the statement, every reduction chain from the card to the goal or to a milestone, what it rests on, what uses it, its related cards, and the refuted and deprecated cards linked to it. Chain length never ranks a card.
2. `ledger/FRONTIER.md` (what is open, tainted, or awaiting a referee) and `ledger/INDEX.md` are too long to read in one pass. Open them only to choose what to work on or to coordinate a round, and read the section you need.
3. Before stating anything, check the cards listed in the dossier, then the object index of each definition involved (`ledger/OBJECTS.md` lists them, in `ledger/objects/`). A large object index is split by tag: read the page `object-<id>--<tag>.md` for the topic you need, which the index and the dossier link. Cite an existing card in `uses` instead of restating it.

## When adding or changing cards

- Take new ids from the block the brief assigns you. With no brief, use the next free ids above the highest in `ledger/cards/` and say so in your report.
- The `## Statement` section of a card is immutable. To fix a statement, deprecate the card with `superseded_by` and write a new one.
- `proved` needs a `proofs` pointer to a file in this repository. `refereed` needs a referee file written by someone other than the prover. A referee that does not confirm leaves the status alone and records the verdict in History.
- An implication between open statements is a reduction card with `assumes` and `concludes`, and only when the implication is proved somewhere with a pointer.
- When you stop work on an open card without settling it, record one line per method you tried in a new file `ledger/attempts/<card id>-<date>-<slug>.md`, never in the card itself (format and outcomes in `ledger/README.md`, section "Attempts"; a new file cannot conflict with another pull request, a line appended to a shared card does). If you cannot edit the ledger, put the lines in your report for the coordinator.
- Only one agent edits `ledger/` at a time. If you are working in parallel with others, write your results and proposed cards to your own directory under `attacks/` and let the coordinator add them.
- Rebuild with `uv run python ledger/build.py` and fix every error. Never edit `INDEX.md`, `FRONTIER.md`, `GRAPH.md`, `graph.dot`, `OBJECTS.md`, or anything in `ledger/objects/` and `ledger/dossiers/` by hand.
- Do not commit those generated files on a branch that becomes a pull request. The `ledger` workflow (`.github/workflows/ledger.yml`) rebuilds and commits them on `main` a few times a day, and nothing checks a pull request, so a pull request that commits them puts the other open pull requests in conflict. Before committing, reset them to `main`'s version; the commands are in `AGENT-BRIEF.md`, section "Generated files". The copies on `main` can be several hours old: run the build locally before you rely on a dossier or on `FRONTIER.md`.

## Computation

Follow `scripts/README-MEMORY.md`: launch through `scripts/run_capped.py`, one background job per agent. On Linux its `--floor` guard is inactive (it reads `vm_stat`), so only the `--gib` cap protects the machine.
