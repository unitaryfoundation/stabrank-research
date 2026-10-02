# Round 4-D (8 Sept 2026): $\chi(D^n_2)=\Theta(n^2)$?

Status: **closed 8 Sept** (D1 stopped by the coordinator on the user's instruction to start round 5, `../round5-Dtop/`; its rank-4 run at $n=7$ was at orbit 110/117 with none found). Outcome: not settled; see `REPORT.md` (tiling theorem $c^\ast\le1/10$, fidelity–rank $F\ge1/(15\chi^2)$ on the radius-2 ball, generic-weight theorem, reduction to $W\otimes W$, linear cap).

- `00-brief.md` — target, facts F1–F6 (why $D^n_2$ is the decisive test of Conjecture H: $F(D^n_2)=225/(32\binom n2)$; mod-4 sieve constructions $\chi(D^6_2)\le3$, $\chi(D^7_2)\le6$, $\chi(D^8_2)\le7$; slicing costs a vertex per killed term; $\operatorname{sfc}(D^n_2)=O(\log n)$ via 2-cover-free families; the degree-2 Pauli-sum class), routes D1–D3, rules.
- `01-computation-constructions.md` — D1 (numerical; scripts `../../scripts/dicke_*.py`).
- `02-lower-bound.md` — D2.
- `03-fidelity-rank.md` — D3.
- `REPORT.md` — coordinator's verified verdicts (to be written).
- `logs/` — transcripts mirrored every 60 s by `logs/sync_logs.sh`; readable versions in `logs/readable/`.

**Recovery if the session dies:** whatever is in the three report files is what survives; relaunch any missing route with the brief and the same report filename, telling the agent to keep every message under 120 lines and to write incrementally.
