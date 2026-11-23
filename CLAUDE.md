# Working in this repository

The ledger under `ledger/` is the project's shared state. Cards outrank every PDF and draft.

## Before any mathematical work

1. Read `ledger/README.md` (the protocol) and `ledger/FRONTIER.md` (what is open, tainted, or awaiting a referee; its Weights section lists every reduction chain from each open card to the goal or to a milestone; chain length never ranks a card).
2. Search `ledger/INDEX.md` and `ledger/cards/` for the objects involved before stating anything. Cite an existing card in `uses` instead of restating it.

## When adding or changing cards

- Take new ids from the block the brief assigns you. With no brief, use the next free ids above the highest in `ledger/cards/` and say so in your report.
- The `## Statement` section of a card is immutable. To fix a statement, deprecate the card with `superseded_by` and write a new one.
- `proved` needs a `proofs` pointer to a file in this repository. `refereed` needs a referee file written by someone other than the prover. A referee that does not confirm leaves the status alone and records the verdict in History.
- An implication between open statements is a reduction card with `assumes` and `concludes`, and only when the implication is proved somewhere with a pointer.
- Only one agent edits `ledger/` at a time. If you are working in parallel with others, write your results and proposed cards to your own directory under `attacks/` and let the coordinator add them.
- Rebuild with `uv run python ledger/build.py` and fix every error. Never edit `INDEX.md`, `FRONTIER.md`, `GRAPH.md` or `graph.dot` by hand.

## Computation

Follow `scripts/README-MEMORY.md`: launch through `scripts/run_capped.py`, one background job per agent. On Linux its `--floor` guard is inactive (it reads `vm_stat`), so only the `--gib` cap protects the machine.

## Privacy

`writeup/dicke-proxy/` and `attacks/dicke-program/` are private joint work. Do not send their content to any external service.
