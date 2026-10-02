# Round 25: exchange / optimality lemma for rank-attaining exact decompositions (ledger S0057)

Started 2026-10-02. First round run through the ledger (`ledger/`): deliverables are cards, the coordinator rebuilds with `uv run python ledger/build.py` and reads `ledger/FRONTIER.md`.

- Brief: `00-brief.md`.
- Coordinator verdicts: `REPORT.md`.
- Pure reasoning, no Bash anywhere (coordinator included).

## Agents (wave 1, launched 2026-10-02)
| # | file | route | ids | status |
|---|---|---|---|---|
| 01 | `01-basis-exchange.md` | minimal depth over stabilizer bases of a fixed span / over all rank-attaining decompositions | S0100–S0119 | done: S0100–S0112; S0105, S0111 Verified |
| 08 | `08-referee-01.md` | referee of route 01 (Nakayama S0101, duality S0102, Smith S0103, tower S0105, adversaries S0108, sieve S0109, rank 2 S0110) | S0240–S0259 | done: core Correct; S0102/S0107/S0109 deprecated -> S0240/S0241/S0242 |
| 02 | `02-rigid-spans.md` | rigid spans: rigid implies shallow? rigid deep spans? | S0120–S0139 | done (relaunch): S0120–S0137; rigid deep spans = towers only ($a_{\max}\le2\log_2M$ conjectured, S0131); separation lemma S0126; S0133 closes S0209 for rigid spans |
| 03 | `03-compression.md` | the exchange lemma proper; hereditary rigidity vs depth | S0140–S0159 | done (relaunch): S0140–S0159; exchange-stable decompositions, reduction S0152, $E^*$ hypothesis S0155, universal exchange law S0156; (E-loc) rejected |
| 04 | `04-F2-dependence.md` | F2-dependences beyond Q(i) ones (Cor 10.6(1)) as replaceability certificates | S0160–S0179 | done (relaunch): S0160–S0176; carries rank-attaining (S0165), S0168 refuted replaceability-by-dependence, log tower law S0171, tall towers S0172 |
| 05 | `05-small-rank-ground-truth.md` | $e^{\min}$ at ranks 2, 3; $D^6_3$, $D^7_3$, $W_n$ | S0180–S0199 | done (relaunch): S0180–S0187; $a_{\max}\le2$ for $\dim\le3$; mod-4 target $e^{\min}=2$ iff $n\ge7$; $W_n$ $e^{\min}=0$ |
| 06 | `06-projections.md` | termwise Pauli projections + pointwise closure | S0200–S0219 | done: S0200–S0211; S0203, S0208, S0210 Verified; referee deferred |
| 07 | `07-referee-S0043.md` | referee of the exact transfer Prop 07.1 (S0043) | S0220–S0239 | done: Correct; S0043 refereed; S0220 (all k, m >= 28n), S0221 (converse) |

**Round complete 2026-10-02.** Verdicts and the net result are in `REPORT.md` (Status block). Referees for routes 02–06 are the first item if resumed.

## On resume
Read this table, then `REPORT.md`, then each route file's Status line, then rebuild the ledger and read `ledger/FRONTIER.md`. Cards written by agents are in `ledger/cards/S01xx`–`S02xx`.
