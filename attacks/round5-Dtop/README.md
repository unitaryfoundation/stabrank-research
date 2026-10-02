# Round 5 (8 Sept 2026): the top Dicke layer $D^n_{n/2}$

Status: **in progress** (three agents launched 8 Sept after round 4-D was closed).

- `00-brief.md` — target (polynomial upper bound vs super-polynomial lower bound vs best explicit $2^{cn}$), facts F1–F6: restriction chain $\chi(D^n_{n/2})\ge\chi(D^{n/2+k}_k)$; polynomial rank for $D_{n/2}$ refutes Conjecture H and Conjecture H on fixed layers implies super-polynomial; $F(D^n_{n/2})=\Theta(n^{-1/2})$ so fidelity bounds are useless; symmetric stabilizer states see only $\lvert x\rvert\bmod4$; the block-symmetric bound $\chi(D^n_k)\le S(m)^{n/m}$ with $S(m)$ the stabilizer spanning number of $\operatorname{Sym}_m$, rate $c_{\rm sym}\le0.549$ from $S(8)\le21$ (Sketch), and $\chi(D^n_{n/2})$ exponential iff $S(m)$ exponential.
- `01-computation.md` — E1 (exact/upper bounds on $S(m)$, exact $\chi(D^m_{m/2})$ small $m$; scripts `../../scripts/dtop_*.py`).
- `02-upper-bounds.md` — E2 (structured spanning sets, explicit rate, subexponential plausibility).
- `03-lower-bounds.md` — E3 (rigorous F1–F2, symmetry-based potentials, $\operatorname{sfc}$, obstruction).
- `REPORT.md` — coordinator's verified verdicts (to be written).
- `logs/` — transcripts mirrored every 60 s by `logs/sync_logs.sh`; readable in `logs/readable/`.

**Recovery if the session dies:** the report files are what survives; relaunch a missing route from the brief with the same report filename and the 120-line-per-message rule.
