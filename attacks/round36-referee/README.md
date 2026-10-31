# Round 36: referee of the foundations

Dates 2026-10-30 and 2026-10-31, branch `neon`. Brief, with all steps: `00-brief.md`. Working card copies, per-agent lists and action files were removed at close: the cards are in `ledger/cards/`, and each action is recorded in the card's History.

## What was done

Five referee passes, 706 verdicts in all, each followed by narrow successors for what failed. Referees judged each proof before reading any earlier verdict and attacked their own counterexamples.

- **Pass 1 (`referee-N01.md` to `N18`).** The 105 round-31 refereed cards nobody had rechecked, and the 28 most-used round-35 cards. Repair: `Z1-report.md` to `Z9-report.md`.
- **Pass 2 (`N19` to `N41`).** The next 90 most-used new cards, the 30 most-used old cards of rounds 1-30 without a Lean proof, and a random sample of 24 more. Repair: `Y1-report.md` to `Y3-report.md`.
- **Pass 3 (`N42` to `N47`).** The 41 cards capping the most refereed cards. Repair: `Y4-report.md`.
- **Pass 4 (`N48` to `N111`).** Every flagged card, then every other card with a live dependent: 320 cards. `N111` refereed public proofs for four cards whose only pointer was private. Repair: `Y5-report.md` to `Y13-report.md`, plus 66 `uses` corrections, each named in the card's History.
- **Pass 5 (`N112` to `N123`).** The 54 successors of pass 4, and 14 older cards with dependents that no referee had read. Repair: `Y14-report.md`.

## Verdicts

| group | cards | hold (Correct or Minor) | Overclaimed, Gap or Unverifiable | Wrong |
|---|---|---|---|---|
| Round-31 cards | 105 | 50 | 16 | 39 |
| Most-used new cards (passes 1, 2) | 118 | 117 | 0 | 1 |
| Most-used old cards | 30 | 25 | 0 | 5 |
| Random sample of old cards | 24 | 19 | 2 | 3 |
| Blocking cards (pass 3) | 41 | 38 | 1 | 2 |
| Flagged or depended on (pass 4) | 320 | 274 | 12 | 34 |
| Successors of pass 4 (pass 5) | 54 | 54 | 0 | 0 |
| Older cards with dependents (pass 5) | 14 | 10 | 1 | 3 |

Four more cards fell outside these counts. S2281, S2282 and S2202 were refuted from referee flags on cards outside the batch, and S3732's Correct in pass 4 was overturned because it took refuted cards as given. Example K and Example K3 were rechecked entry by entry in `referee-N120.md`.

**Pass 4 by era.** The Wrong rate is 9.8 percent on rounds 1-30, 39 percent on round 31 and 4.2 percent on rounds 32-36.

| era | cards | Wrong | Overclaimed or Gap |
|---|---|---|---|
| Rounds 1-30 | 112 | 11 | 5 |
| Round 31 | 41 | 16 | 4 |
| Rounds 32-36 | 167 | 7 | 3 |

**Round 31 was the weak round.** One referee file sat behind 104 of its cards, and its Wrong rate is high in both pass 1 and pass 4.

**The random sample's estimate held.** It gave 12.5 percent Wrong on old cards, with a range of 4 to 31 percent. Pass 4 found 9.8 percent on the old cards that have dependents.

**Round-36 successors have held up.** All 99 that reached a referee held: 87 Correct and 12 Minor. Round-35 cards did less well: S3729, S3730, S3731 and S3815 are Wrong.

**Most failures are one clause.** Typical ones: S0342 says "minimal" where "optimal" is true, S2143 fails only at $k=1$, S2323 fails only at $\psi=0$, and S2341(3) needs a hypothesis on $U_{\le T_*}$.

## Ledger after the round

| | before | after |
|---|---|---|
| cards | 1571 | 1692 |
| tainted | 0 | 0 |
| effective refereed | 542 | 892 |
| effective proved | 598 | 245 |
| refuted | 162 | 253 |
| deprecated | 120 | 149 |

| status change on existing cards, all passes | cards |
|---|---|
| proved to refereed | 288 |
| refereed to refuted | 70 |
| refereed to deprecated | 22 |
| proved to refuted | 20 |
| proved to deprecated | 7 |
| proved to stated | 4 |
| refereed to stated | 1 |
| stated to refuted | 1 |

Of 121 new cards, 98 are refereed, 22 are proved and 1 is stated.

## What was lost

The successor agents reported that no exponent of $n$ in a live proved bound changed. That is their report, not a separate audit.

**Passes 1 to 3.**

- **S2624(2) at $\mu_0\ge3$.** The family on $H_{\ge e_{\mathrm{sh}}+3}$ is unproved: the web lives on $H_{\mathrm{deep}}$ (S4115), or at $e_{\mathrm{sh}}+2$ with $T_*$ larger by $k$. S2625(3) at $k=3,4,5$ now counts triples of all depth-at-least-1 pieces (S4116). The third display of S3021 is gone.
- **S2543.** Its hull-clipped closure sum is false, so eliminating the S1142 phantom pieces is unproved, and S2544 stays stated with a second missing step.
- **S2580.** The Smith ceilings are $s_{\mu_4}=5$ at $\mu_0=4$ and $9$ at $\mu_0=5$, which raises $T_*$ by $O_k(1)$ (S4104). Its "S2149 implies S0622" sentence is removed.
- **S2545.** $\xi=O_k(n)$ for the normalized layer is false.
- **S2668, S2685, S2800.** One rate is false and others have unknown truth. $\rho_T\le2$ at $\delta=1$ is unproved.
- **S2861(3), S2863(2), S2865.** Isotropy now needs the cell off $U_{\le T_*}$. The 4-overlap mass bound and the trichotomy with Regime III are gone.
- **S2843.** The exact density survives only when $q_{12}$ is constant on radical cosets.

**Passes 4 and 5.**

- **Lifted support is the largest loss.** S2281(2) and S2282(2) are false at $L=3$, because $\Delta_1=\Delta_3$ in the binary level encoding. There is no unconditional support preservation, and root level shifts are not excluded. Every surviving lift result needs hypothesis (S): $\mathrm{supp}(s'_l(\cdot,z))=A_l$ for all $l,z$. S2283 and S3733 are now stated, and the method of S3536 has no support.
- **S2510** (S0925 on loopy cluster hypergraphs) is stated. It needed constancy on $N_p$ for $r_p\ge3$, and that is false. S2509 and S2202 keep only the cell-by-cell and level-cut forms (S4273, S4272).
- **S3525.** Holonomy through 3-cell pairs of step 1 or 2 is gone, and users must take the larger graph in S4275.
- **S2488(3)** is stated at $\mu_4$ phases, $|T|=5$, $\mu\in\{6,7,8\}$. The route read S2161 for punctured cells, and S2161 covers only flats.
- **S2108** is false at $\mu=8$, so the forward direction of S2109 is vacuous.
- **S0174** is stated, since it needs $\epsilon<5\epsilon'$ and $n$ large. S4214 carries that range for S0162, and S0480 keeps the same fault in its clause (i).
- **S0210.** Depth equality survives for $Z$-type $P$ only (S4225).
- **S0111.** The depth forms give the goal for $\theta<3/10$, and they give (W) itself only for $\theta<3/25$ (S4235).
- **S2440, S2441, S3124.** Each lost a range: see S4300, S4301, S4302. No live user needed the false part.

## Gains

- **S4170** replaces S0052 and states the closure theorem at the exact threshold with an exceptional set, which four referees had asked for. Many cards that rested on a proof now rest on a sealed card.
- **S4171, S4180, S4181** replace S0065, S0103, S0110 at the right ranges.
- **S4190, S4192** give the true normal forms behind S2122 and S2165.
- **S4234** replaces S0054 and carries general $k\ge2$, real $T$ and separate $\epsilon,\epsilon'$, which its users needed.
- **S4240 to S4243** seal the corrected exponents: 5 at $\mu=4$, bound 8 at $\mu=8$, and the $L_{\rm char}$ form S3882 reads.
- **S4290 to S4295** give the conditional lift theory under (S), and all six were refereed Correct.
- **Four private-only cards** (S0337, S0363, S0364, S0367) now have public proofs, in `referee-N57.md` and `referee-N106.md`, and are refereed.
- **Three pruned routes** (`attacks/round23-capture/37-l1peel.md`, `41-shattered.md`, `47-hyperplanes.md`) were restored from git and named on S0108 and S0049, because live proofs cite them.

## Limits

- **161 `proved` theorems, propositions and lemmas remain unrefereed.** Only S2385 has a live dependent, so none of the others caps another card.
- **Computation cards cap the rest.** S0328 and S0371 cap 34 refereed cards each, and S0370 and S0726 cap 7 each. S0328, S0371 and S0370 rest on private runs that referees could not open.
- **Live cards with an open verdict:** S2569 (Overclaimed), S2901 (Unverifiable), S2902 (Gap), S2183 (Gap), and S2203 stay `refereed`, because the protocol leaves the status alone when no successor exists. S2385 stays `proved` with a Gap and N79's repair.
- **Independence.** Most referees saw a card's History when reading it, before their verdict. Each re-derived its steps, and later referees read with a line limit. Treat independence as good, not perfect.
- **`uses` corrections from passes 2 and 3** that are not repairs remain listed in the referee files and are not applied.
- **Sealed texts still name rejected cards** in places. `uses` is correct; the prose cannot change. Examples are S4123, S4202, S3538 and S3321.

## Flags recorded, not chased

- **`writeup/mod3_dicke_extent_rank.tex`** repeats every false clause of S2440 and S2441, and it is the pointer of S3423, S3424 and S3425. S3424 and S3425 carry wrong constants, and S3425 may share an unsigned squaring.
- **S2203.** Its proof never checks $t$ constant on $N_p$ at terminal blocks. `Y11-note.md` N3 has a candidate with $M=4$ whose exact rank is undecided.
- **S0480(i)** needs $\epsilon<5\epsilon'$ and $n$ large.
- **S3519.** N45's example attacks a different depth, so the flag was not confirmed. No proof exists, and the card stays stated.
- **S2360** cites S0303 for a step that is really the stabilizer basis of the code.
- **S2240's** sealed setup does not say $c_l\in\mathbb Q(i)$, though $v_\varpi(c_l)$ needs it.
- **S3400.** "Exactly 21" has no runnable evidence, and its $\mathbb F_2^4$ step is not in the script. Class II has 9 profiles in the card and 15 in the route.
- **S2902 Case C at $M=8$:** one power of $\varpi$ short.
- **S1640(b):** the term $\frac{k-1}2$ appears removable.
- **Possible gain.** S3621 and S3624 already use $a=\min(k,\lceil\log_2|P|\rceil)$, while S4170 keeps $a_N$. Whether the conditional bounds lose their $\log$ this way was checked for the proof only, not for its users.
- **Missing definition cards:** $\mathrm{Ov}_m$ on the full web, the $\mathbb F_2$ convention for $\lambda$, $\rho_k=O_k(1)$, $\Lambda_S$, $h_E(k)$, $s(\rho)$ of S2100, $D_{\mathrm{fs}}$, $\mathcal N_{\mu_4}$ and $\mathcal N_{\varpi^{-1}}$. A short card should state that a Pauli projector or coordinate restriction sends a stabilizer state to $0$ or a multiple of one.
- **S0349's** `lean: partial` remains on a refuted card, so its formalized part now belongs to S4201.
- **Files cited but absent:** several logs under `attacks/round28-amax/logs/`, `n7/verify_exact.py` for S0013, and the route files named in S0016's Evidence.
- **Route files** still print many of the false forms. Cards outrank them, and the Evidence of each new card says so.

## Scripts rerun

The coordinator reran these, which referees had only read.

- `scripts/round32_agent09_checks.py` confirms $n=9283$ for S3422.
- `scripts/r30_25_mu4_M5.py`, `scripts/r30_25_univ_M5.py` and `scripts/r30_25_inspect_e5_and_M7.py` give 30 survivors at $e=5$ and no size-12 subset with a uniform shift, as S4241 reports.
- `scripts/r30_28_real_M8.py` gives 294 sets at $k=5$ and 454 at $k=4$, all with $\epsilon_{\mathrm{char}}=4$, as S4243 reports.
- `scripts/r30_28_check_M5_30.py` gives 966 rank-5 subsets with maximum universal exponent 2 across the 30 survivors, and 150 realisable ones with maximum 0, so the branch of S4241 that it carries stands.

## Drafts

`writeup/flat_web_slicing_and_log_law.tex` cites 47 rejected cards and `writeup/dicke_hull_codes_and_sunflowers.tex` cites 10. `writeup/mod3_dicke_extent_rank.tex` cites 6 and `writeup/diagonal_clifford_intrinsic_qup.tex` cites 1. Each now carries a dated warning on its first line.
