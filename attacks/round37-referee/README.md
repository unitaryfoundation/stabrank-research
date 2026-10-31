# Round 37: referee the remaining proved cards

Date 2026-10-31, branch `helium`, from `main` at d9bcd58. Brief: `00-brief.md`. Method and report format: `attacks/round36-referee/00-brief.md`. Lists and action files were removed at close, and each action is recorded in the card's History.

## Result

Every `proved` theorem, proposition and lemma in the ledger has now had a referee. The only one still `proved` is S2385, which keeps a Gap verdict from round 36. The other 44 `proved` cards are computations.

| | before | after |
|---|---|---|
| cards | 1692 | 1701 |
| tainted | 0 | 0 |
| effective refereed | 892 | 1044 |
| effective proved | 245 | 93 |
| refuted | 253 | 257 |
| deprecated | 149 | 154 |

## Verdicts

| group | cards | Correct | Minor | Overclaimed | Wrong |
|---|---|---|---|---|---|
| Unrefereed proved cards, `R01` to `R35` | 160 | 118 | 35 | 4 | 3 |
| New successors, `R36` and `R37` | 9 | 5 | 4 | 0 | 0 |

- **Private proofs.** S0365 and S0366 had only private pointers. `referee-R25.md` wrote public proofs, and `referee-R35.md` confirmed them independently.
- **Wrong.** S0387, S0158 and S2482. Each is one clause, and none had a live user.
- **Overclaimed.** S0480, S3612, S0340 and S0050.
- **Repaired beyond the verdicts.** S0059's decimal $0.2285$ fails for large $m$, so S4318 carries the exact exponent $\log_2(4-2\sqrt2)$. S2220 was flagged outside its batch and is refuted: its identity is too large by $2^{k-c}$.

**The failure rate was lower here.** These cards had no live dependents. Three of 160 were Wrong, or four counting S2220. In this pass, rounds 32-36 gave no Wrong in 114 cards. Rounds 1-30 gave 2 Wrong in 42 cards.

## Repairs

`Y15-report.md` and `Y15-note.md` hold the repairs. Status changes: proved to refereed 152, proved to refuted 3, refereed to refuted 1, proved to deprecated 5.

| root | successor | what changed |
|---|---|---|
| S0387 | S4310 | The target resolves to $\pm\frac12(u_L+u_L')$, not to a stabilizer state; $e^{\min}\le2$ stands |
| S0158 | S4311 | The inequality stands, and "the deep web meets $C_y$" holds only in its clause 3 |
| S2220 | S4312 | Identity corrected, and the end bound needs distinct linear parts |
| S2482 | S4313 | Orthogonality restored, and the end bound is in the $C_\psi$ form |
| S0480 | S4314 | Clause (i) carries $0\le\epsilon<3$, $\epsilon'>\epsilon/5$ and $n$ large |
| S3612 | S4315 | The tensor-power recursion is for word rank; its first clause stands at $r=2$ |
| S0340 | S4316 | "Certifies $\Omega(n)$" at $\delta_{n,k}$ is gone |
| S0050 | S4317 | Ranges and definitions written out, and the last clause is gone |
| S0059 | S4318 | The exact exponent replaces the decimal |

**The repair agent reports that nothing live was lost.** S2481 is the only live user touched, and it is re-pointed to S4312.

## Flags recorded, not chased

- **S2481(3).** S4312's end bound needs pairwise separating $U$, and route 10's proof builds only one-against-rest separation. This is the first flag to check.
- **Settings.** S3870 has no $k\ge2$, though S3000, S4060 and S4170 need it, and closure fails at $k=1$. S2240 and S2400 state neither Clifford phases nor $c_l\in\mathbb Q(i)$, though S3822 and S4262 need them.
- **S3000.** Route 36's step (3) uses S0420 on rank-deficient atoms, and the direct solve is in `referee-R20.md`.
- **S0339 and S0350.** S0366 gives $\gamma(3,7)\ge6$, $\gamma(3,8)\ge6$ and $\gamma(3,9)\ge7$ given S0323, so their "smallest open cells" text is stale.
- **Route 06.** `referee-R14.md` shows depth at least 2 at $(7,2)$, $(8,2)$, $(8,3)$ for at most 6 terms, which narrows the open range. S0371's uniqueness at $D^7_3$ also has a hand proof there.
- **`writeup/series/08_obstructions.tex`.** Corollary 4 should read $O(n)$, and its threshold $n/3$ is not from Peleg, Shpilka and Volk.
- **`writeup/series/08f_filtration.tex`.** Theorem 6 cites a witness that is not of the first kind.
- **Missing definition cards:** $\mathrm{Ov}_r$, $C_T^{\mathrm{deep}}$ for general $T$, $\Gamma_2^{\mathrm{deep}}$, $\Lambda_S$, $h_E(k)$, $\delta_{n,k}$, and the bit degrees of a $\mathbb Z_4$-quadratic form. No card states monotonicity of $\chi(T^{\otimes m})$ or $\rho_2(\delta_{n,1})=\lceil n/2\rceil$.
- **Stale citations.** Many notes and Descriptions still name S0052, S2401, S2420 and S0183. `uses` is correct, and the sealed text cannot change.
- **Stale route files.** `attacks/round30-structure/17-exact-2-covers.md` still reads "in progress", and several other routes keep false text. Cards outrank them.

## Limits

- **Computation cards.** 44 are `proved` with no referee. S0328 and S0371 cap 39 and 38 refereed cards, and rest on private runs.
- **Stated cards.** 48 theorems, 5 propositions and 4 lemmas are `stated`, so they have no proof to judge. They were not reviewed here.
- **Open verdicts.** S2569, S2901, S2902, S2183 and S2203 stay `refereed` with an open verdict or gap.
