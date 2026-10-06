# Round 26: towers, invariant sub-webs, and the size of exchange depth (round-25 follow-up)

Started 2026-10-05 on branch `round26-towers`. Executes round 25's resume list (`attacks/round25-exchange/REPORT.md`, "Next if resumed") on the high-priority exchange cluster of the frontier: S0172/S0147 (tall towers, quadric chains), S0209 (invariant sub-webs), S0106/S0131/S0187 (growth of exchange depth), plus referees of round 25.

- Brief: `00-brief.md`.
- Coordinator verdicts: `REPORT.md` (written 2026-10-06 at review; round closed and merged to main).
- At most 5 agents at a time. Agents may run sandboxed `python3` for exact finite computations (scripts in `scripts/r26_NN_*.py`); no git, no ledger rebuilds by agents.

## Agents (wave 1, launched 2026-10-05)
| # | file | route | ids | status |
|---|---|---|---|---|
| 01 | `01-tower-rank.md` | are the known log towers rank-attaining? (S0134, S0154, S0170) | S0360 to S0379 (cards renumbered to S0374 to S0378 at merge, see REPORT) | done for S0154 (refuted, S0375); S0134, S0170 open; box logs lost |
| 02 | `02-tall-towers.md` | single-class log tower law; quadric chain; K <= 3 (S0171, S0172, S0147) | S0380 to S0399 | done (S0380 to S0390; S0390 downgraded to conjecture at review) |
| 03 | `03-invariant-subwebs.md` | Pauli-invariant sub-webs (S0209, S0149, S0211) | S0400 to S0419 | done (S0400 to S0408; S0209 refuted, S0149 answered no) |
| 04 | `04-exchange-depth-growth.md` | growth of a_max (S0187, S0131, S0106) | S0420 to S0439 | done (S0420 to S0426; S0187 answered, S0135 deprecated) |
| 05 | `05-referee-r25-03.md` | referee of round 25 route 03 (S0151 to S0155, S0143 to S0148, S0158) | S0440 to S0459 | done (S0440 to S0443; four round-25 cards deprecated) |

## Wave 2 (queued; launched as slots free)
| # | file | route | ids | status |
|---|---|---|---|---|
| 06 | `06-referee-r25-06.md` | referee of round 25 route 06 (S0201 to S0208, S0210) | S0460 to S0479 | done (no new cards; used sub-agents, see coordinator note in the file) |
| 07 | `07-referee-r25-04.md` | referee of round 25 route 04 (S0161 to S0176) | S0480 to S0499 | stub only, not done; deferred |
| 08 | `08-referee-r25-02.md` | referee of round 25 route 02 (S0122 to S0136) | S0500 to S0519 | not started |
| 09 | `09-referee-r25-05.md` | referee of round 25 route 05 (S0180 to S0185) | S0520 to S0539 | not started |

## On resume
Read this table, then `REPORT.md` if present, then each route file's Status line, then rebuild the ledger (`python3 ledger/build.py`) and read `ledger/FRONTIER.md`. Cards written by agents are in `ledger/cards/S036x` to `S053x`.
