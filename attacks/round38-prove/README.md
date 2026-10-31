# Round 38: prove the stated cards

Date 2026-10-31, branch `helium`. Brief: `00-brief.md`. Plans, new-card drafts and lists were removed at close: the cards are in `ledger/cards/`, and each action is recorded in the card's History. Proofs are in `P01-note.md` to `P12-note.md`, reasons in `P01-report.md` to `P12-report.md`, and referee verdicts in `referee-Q01.md` to `referee-Q21.md`.

## Result

The 57 `stated` theorems, propositions and lemmas each got one outcome. Every proof claim and every rejection went to an independent referee before it reached the ledger. All 72 proof claims passed, 62 Correct and 10 Minor, and all 43 rejections were confirmed, some with a caveat recorded in the referee file.

| outcome | cards |
|---|---|
| Proved as sealed | 6 |
| Replaced by a true core | 40 |
| Refuted | 3 |
| Still open | 8 |

- **Proved as sealed:** S3366, S3404, S3405, S3444, S0361, S1342.
- **Refuted:** S3265, S3527, S3536. S3536 is refuted on the readings in `referee-Q17.md`; with route 14's unsealed hypothesis $\chi(\tilde t)=M$ it stays open.
- **Still open:** S2150, S2283, S2465, S2488, S2890, S3225, S3538, S3733.

| | before | after |
|---|---|---|
| cards | 1701 | 1769 |
| tainted | 0 | 0 |
| effective refereed | 1044 | 1117 |
| effective stated | 67 | 14 |
| refuted | 257 | 260 |
| deprecated | 154 | 194 |

Round 38 added 66 refereed cards and 2 question cards. Seven live cards were re-pointed so nothing tainted.

## Why most went to a true core

Most of these cards came from round 31 and had no well-defined statement. They used undefined symbols, withdrawn webs or refuted sources. Several sealed the false inequality $D_k(d)\le\binom dk$. Where a statement could be checked, it was often false in one clause, so the true part became a new card or already sat on a live one.

Deprecation here means the sealed text is at fault. In several cases the card is ill-posed, not refuted: S3388, S3275, S3276, S3066 and S2510 are examples. S3066 and S2510 keep their open content in the question cards S4440 and S4441.

## Still open

Each card names its exact missing lemma in `P06-report.md`, `P09-report.md`, `P10-report.md` or `P11-report.md`.

- **S2150.** The overlap bound $h_{Y^+}(k)\le(\delta-\delta')N$ after the modification of S2149. The rest follows from S4104(3), and the Hilbert form is S4093.
- **S2465.** Case 3 with $\rho_{\max}\le4$, trivial radical and no fibre of the S4376 type.
- **S2488.** Integral $r$ in the column span of $N_T$ for non-real non-flat $|T|=5$ at $\mu\in\{6,7,8\}$, plus cells complete only on a subflat.
- **S2890 and S3225.** The node bound on flats with $a_{\mathrm{full}}>\frac2ka_N$. Route B of S3225 is S4065, and Route A holds in ambient form.
- **S2283 and S3733.** That a lift in $V$ of a deep $c$ with $\chi(c)=M$ satisfies support preservation (S). S3733(ii) may be false.
- **S3538.** Every rank-attaining phantom-collapsible decomposition of a $0/1$ vector has depth at most $2\log_2M+2$.

## New results worth a look

- **S4322.** A new slicing regime at every rank, with no ray cost, when $2(d-a_N)>(k+A)(e_{\mathrm{sh}}+2)$.
- **S4341 to S4343.** Leader ratios are constant on Type $(2+1+1)$ and $(2+2)$ atoms, and Hadamard atoms occur only in Type $(4)$ among cells meeting $H_{\mathrm{top}}$. This gives a shifted telescoped web.
- **S4351.** If shells stop at $k-1$ as sealed, then $e_{\mathrm{sh}}=k-3$ gives an unconditional bound, and the hypergraph machinery is not needed.
- **S4391.** Choosing $r$ afresh at each step gains a factor $\sqrt2$ in the exponent of the Dicke extent programs.
- **S4380, S4381, S4383.** Exactly 21 absolute profiles at $M=7$ corank 1, exactly nine realisable, and Class II closed by hand. Route 08's table is wrong on six rows.
- **S4370, S4371.** The Smith form at $M=8$ corank 1, and the true real ceilings and real law through $M=8$.
- **S4403, S4412.** Under (S), $\chi(c)<4L+2$ for every $\gamma$. Log depth on loopy cluster hypergraphs under (NM).
- **S4422.** The full sector paid at dimension $k$, so S2107 implies the rates of S2890 and of Routes C, D of S3225.
- **S4431 with S0361.** WHC gives the goal up to a log, and WHC itself fails for $\epsilon\ge3/2$.

## Corrected numbers

S4390 replaces $\beta_{\mathrm{oct}}(c_M^*)\approx0.3016$ by $0.298809$. S4392 corrects three rates of S3425. S4371 corrects $s_{\mathbb R}(3)=2$ and $s_{\mathbb R}(5)=4$.

## Limits

- **Referees were not blind.** Many saw the prover's report and the card's History before ruling. All 72 claims passing should be read with that in mind. No computation ran this round.
- **Note files carry small errors that the cards do not.** `P05-note.md` wrongly calls $d_0^*$ undefined, `P04-note.md` needs two corrections listed in `referee-Q07.md`, and `P08-note.md` has wrong fifth digits in intermediates listed in `referee-Q16.md`. Cards outrank notes.
- **S4320.** Clause 2 was repaired before sealing, by intersecting with $F$.
- **S3369, S3354, S3323 and others** have explicit counterexamples but are `deprecated`, because the rule allows that when the statement is at fault and a successor exists.

## Flags recorded, not chased

- **S2481(3).** Round 37's first flag. It is also a branch of S2488's missing lemma.
- **S3025.** The threshold reading stays open: slicing with no ray cost for $\rho\le8$, and the $k=2$ branches. S4322 and S4325 cover part of it.
- **S0361 and S0066** stay `parked`, since unparking is your call. S0066's sealed text fixes neither $n_0$ nor weights.
- **S3268's** $c_{\min}$ now has its source in S4323(2), read for active atoms outside $\mathcal H_4$.
- **S2201(3).** "Terminal depth at most 2" looks false at a degenerate leaf beside a deep sibling.
- **Unused sharpening.** S4322 and S4325 could enter S3883, S3887 and S3891 to S3894, and S4391 could improve S3422, S3426 and S4283.
- **Missing definition cards** remain as in the round 37 README, plus $\chi_{\mathrm{odd}}$ and "subcomplete", which recur on dead cards.
- **S4362's** $\mathcal N_{\mathrm{vis}}$ differs from that of S3982.

## Drafts

`writeup/flat_web_slicing_and_log_law.tex` cites 49 rejected cards, `writeup/dicke_hull_codes_and_sunflowers.tex` 10, `writeup/mod3_dicke_extent_rank.tex` 8 and `writeup/diagonal_clifford_intrinsic_qup.tex` 3. Each carries a dated warning.
