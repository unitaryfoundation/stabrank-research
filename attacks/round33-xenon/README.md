# Round 33 (xenon): word dictionaries for the pi/8 state, and the face-centre state

Coordinator-only round, 2026-10-27, branch `xenon` from `main` (09d11b7). No agents; no new mathematics beyond short proofs of statements that were used informally in the sibling repository `../stabrank` during its campaign of 2026-10-15/16 on Bevins's word-dictionary method (arXiv 2610.17500).

- Route file: `01-hword-dictionaries.md` (proofs, computational record, provenance).
- Cards: S3600–S3615 (ids chosen above the uncommitted krypton round, which reaches S3567). Referee report: `02-referee-01.md` (seven proof cards, all Correct, two Description wording fixes applied).
- Re-run here: the two-qubit plane census and the verification of every copied word witness (`scripts/`, `logs/`).
- Not re-run here: the exhaustive lower bound $W_6\ge10$, the order-5 substitution exclusion, the cross-parity census; their code and results are copied under `data/` with their READMEs. The copies are verbatim except that `__pycache__` directories were dropped and `data/crossletters/box/unpack_results.py` gained `filter="data"` on its tar extraction (review fix, 2026-10-27); none of the copied scripts is run from this repository.

Naming: the sibling repository calls the face-centre state $|T\rangle$ and the pi/8 state $|H\rangle$; this ledger's $T$ is the pi/8 state and $F$ (S3611) the face-centre state.
