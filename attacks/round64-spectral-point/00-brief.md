# Round 64, wave 2: superquadratic approximate stabilizer rank of $T^{\otimes n}$

2026-11-26. Coordinator: the session that wrote `01`, `02`, `03` in this folder.

## Goal

Prove $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for a constant $\delta>0$ (the approximate form of S0023). Allowed hypotheses: $c_T>0$ (S41570: $\chi(T^{\otimes m})\ge2^{c_Tm}$ exactly), the strict-gap spectral point S41565, or nothing. A rigorous barrier or a counterexample to an intermediate statement is also a result. Slope or constant improvements are not.

## What is established (read `03-error-reduction-and-approximate-goal.md` first, then `02-approximate-rank.md`)

- **Error reduction** (S41580, S41581). $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes15^\ell m})$, $\delta_\ell=O_\ell(\delta n^{-\ell})$, by the 15-qubit distillation code used as an instrument. So one may assume the approximant has error $n^{-C}$, and on $m=O(\log n)$ qubits error $2^{-Bm}$ for any constant $B$.
- **Reduced target TE** (S41583, S41584). It suffices to find constants $B,c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$. For $B>\frac12$ the approximant $g=\sum_{i\le R}c_is_i$ satisfies $g(x)=\zeta^{|x|}(1+\varepsilon_x)$, $|\varepsilon_x|\le2^{-(B-1/2)m}$, at every $x\in\mathbb F_2^m$.
- **Integrality** (S41585). An integer functional $\lambda$ killing all $s_i$ and not $\zeta^{|x|}$ forces sup error at least $\|\lambda\|_1^{-2}$. Cramer gives $\|\lambda\|_1\le(R+1)R^{R/2}$ only. Every integer relation among the point vectors $v_x=(s_i(x))_i$ of norm below $\epsilon^{-1/2}$ must be balanced (weights mod 8).
- **Transfer** (S41577). $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1+\epsilon}(\psi)$ for $m\ge\tau_\epsilon(\psi)$: no loss in $\delta$.
- **Dead ends** (do not repeat): exactification by a single stabilizer map; twirling over the Clifford symmetries $C_j=(X_j+Y_j)/\sqrt2$ (costs $2^q$); marginal-entropy minorants of a spectral point (S41578, at most $n/3$); entrywise powers (error$^K$ at rank$^{O(K)}$); partial symmetrisation (rank $\times2^d$, error $\times2^{-d/2}$); Liouville alone (precision $\approx R\log R$ bits for rank $R$).

## Wave 3 (added after wave 2; read `04-wave2-synthesis-capture-profile.md` first)

Wave 2 proved no bound. State of the problem: with $f_n(R)$ the best capture of $T^{\otimes n}$ by $R$ stabilizer states, a polynomial approximate rank $n^{2+\epsilon}$ forces a halving step $f_n(R)>2^{n/(20\epsilon\log_2n)}f_n(\lceil R/2\rceil)$ (note 04, Theorem 3.2): $T^{\otimes n}$ would be the ill-conditioned direction of a stabilizer family, invisible to every half of it.

| line | file | ids | task |
|---|---|---|---|
| 20 | `20-halving-ratio.md` | S41700–S41719 | prove a halving (thinning) bound for stabilizer spans capturing $T^{\otimes n}$, or build a collective family |
| 21 | `21-bent-families.md` | S41720–S41739 | TE for full-support families with high-rank quadratic phases |
| R1 | `30-referee-error-reduction.md` | none | referee `03` and `04` (S41580, S41581, S41585; P1–P4, Theorem 3.2) |
| R2 | `31-referee-lines-12-13.md` | none | referee line 13 Theorem 6.1 and line 12 Theorem 2.11 with what they use |
| R3 | `32-referee-lines-10-11.md` | none | referee line 10 Theorem 3.1, Propositions 6.1, 6.3, 5.1 and line 11 Theorem 4.4 |

Referees: read the statement and the proof, redo every step, try small cases by hand, look for a counterexample. Verdict per claim: Correct, Minor (correct after a stated fix), or Wrong (with the failing step). A referee does not edit the file it referees.

## Wave 4 (added after wave 3)

Wave 3 outcome. Line 20: a padded model profile satisfies every known profile inequality with polynomial rank and violates the halving bound HR on the whole window, so HR cannot follow from profile inequalities alone and a proof must be structural. (Corrected after referee `34`: the model also has polynomial exact rank, so the barrier does not cover arguments that use $c_T>0$; and HR at the top is implied by, and under the open Question Boost equivalent to, a short doubling length of $R_1$, which is stronger than the goal, not the goal restated.) Line 21: TE proved for one cluster of low-rank twists around an arbitrary full-support centre (any conditioning) and for well-conditioned unions of bent functions mixed with covered families; open: several clusters at several scales, reduced to Question AN ($\|P_{U_1}s^0P_{U_2}\|\le2^{-cm}$ for covered spans $U_1,U_2$ and a bent-separated centre $s^0$). Referees R1 to R3 confirmed notes 03, 04 and lines 10 to 13.

| line | file | ids | task |
|---|---|---|---|
| 40 | `40-two-clusters.md` | S41740–S41759 | Question AN and the multi-scale hull for full-support families |
| 41 | `41-general-supports.md` | S41760–S41779 | TE for families with arbitrary affine supports: reduce to full support, or treat mixtures |
| R4 | `33-referee-line-21.md` | none | referee line 21 |
| R5 | `34-referee-line-20.md` | none | referee line 20 |

## Rules

- Skeleton file first, then fill it in small pieces: **every Write or Edit at most 80 lines**. An agent that reads a lot and then writes one long answer dies at the output cap.
- Read, Write, Edit only. **No Bash, no shell, no code execution.** No web.
- Write only your own file `attacks/round64-spectral-point/NN-<slug>.md`. Do not touch `ledger/` or other agents' files.
- All mathematics in `$...$` LaTeX, no Unicode math symbols.
- Label every claim PROVED, HEURISTIC or OPEN. A PROVED claim has a complete proof in the file. Do not write "it follows easily".
- 2-adic depth arguments are out of scope. Coefficient, norm, extent and fidelity arguments are allowed.
- Do not report a result as new without saying what you checked it against.
- End with a section `## Hand-back`: what is PROVED, what is OPEN, proposed cards (ids from your block, one claim per card, with `uses`), and one attempt line per method tried, in the ledger format `- 2026-11-26 \`file\` **stalled|reduced|barrier|partial**: text`.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 10 | `10-short-relations.md` | S41600–S41619 | TE through short integer relations among stabilizer point vectors |
| 11 | `11-rank-reducing-instruments.md` | S41620–S41639 | distillation instruments that kill terms, a recursion with gain above $225$ per level of 15 |
| 12 | `12-tiny-radius-spectral.md` | S41640–S41659 | robust spectral gap at radius $2^{-BN}$, or an axiomatic countermodel |
| 13 | `13-adversary.md` | S41660–S41679 | adversary: approximations of $T^{\otimes m}$ with few terms and tiny error, or structural necessary conditions |
