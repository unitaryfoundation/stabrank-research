# Round 24: superquadratic $\chi_\delta(D^n_5)$ (exploit the $k=5$ slack)

Started 2026-09-29. The user asked to continue round 23 at $k=5$.

- Brief: `00-brief.md`.
- Coordinator verdicts: `REPORT.md`.
- Organising principle: at $k=5$ a capture exponent $a<5/2$ suffices. So every round-23 tool that was capped at exponent 2 is re-examined.

## Agents (all pure reasoning: Read/Write/Edit only)
| # | file | route |
|---|---|---|
| 01 | `01-audit.md` | $k=5$ re-audit of all of round 23: what each capped or conditional result gives at $k=5$; ranked targets |
| 02 | `02-schur.md` | Target 4.2 / tiling Conj 6.5 / Conj 4.7' at $k=5$ ($\alpha<5/2$; the flag-recursion cap $\alpha\ge2$ is not binding) |
| 03 | `03-multiplicity.md` | bounded-multiplicity classes at $k=5$: extend Cor 46.2 and 41 Thm 4.5 beyond $K=2$ with exponent $>2$ |
| 04 | `04-slack.md` | global attack with $a<5/2$: arguments that lose a factor $M$ but control the Gauss-sum residual (R\*\*) |
| 05 | `05-straighten.md` | straightening at $k=5$: $\Lambda^+(r)\ge r^{-\beta}$ or 23 Conj 2.3 with $\beta<3/2$; the "BG-hard" fattening claim |
| 06 | `06-referee-02.md` | referee of 02 (all Correct; Cor 06.1) |
| 07 | `07-referee-04.md` | referee of 04 (Lemma 4.1 valuation, Thm 4.2 2-adic closure, GPC) |
| 08 | `08-referee-03.md` | referee of 03 ($K\ge3$ classes) |
| 09 | `09-ladders.md` | common residual: doubling at bounded multiplicity, crowded ladders, exact-vs-near kernels |
| 10 | `10-exact.md` | EXACT setting (exact rank transfers to $T$, Prop 07.1): exact residual = deep 2-adic webs |
| 11 | `11-referee-10.md` | referee of 10 (exact closure, deep chain, $\F_2$ shadow Thm 10.13 vs paper rem:noevidence) |

On resume: read this table, then `REPORT.md`, then each file's Status line.
