# Round 59, wave 3: incomplete terms and uniformity in Psi (2026-11-23)

Read `00-brief.md` (rules), `00-brief-wave2.md`, and `README.md` (the full record with referee verdicts) first. The goal is unchanged: TG$'$ (round 57 `attacks/round57-layer-three/cards-16/S38190-Conj-TG-prime-capped-tower-growth.md`), hence S0023. Witness forms are not progress (S38721).

## Where wave 2 left things (refereed)

Three routes are closed, each by a barrier:
- **Shared moves need coherent Pauli groups of logarithmic width** (S38986, referee 13).
- **Scalar laws are circular.** Fidelity is exactly multiplicative across $W_m$ (S39060), so relative fidelity and extent laws restate TG$'$ (S39063). $W_3^{\otimes b}$ and $T^{\otimes k}$ with $b,k=\Theta(\log m)$ carry $W_m$'s scalars (S39064, referee 15).
- **Weight-$\le3$ data fixes complete terms** (cube lemma S39020). Legal weight-5 maps stay at the $2^{-r}$ kill scale (S39021).

Live targets:
- PBIL$_\eta$ (S38980).
- SML$_{\rm loc}$ (S39100).
- CG$_\theta$ (S39024).
- PG$_\theta$, TG$''$.

Imitation rank: $\iota_5(m)>\frac14\log_2\log_2m-2$ (S38945). Weight 5 must be read.

**Lead (referee 14, `14-referee-11.md` §1.1).** Weight-$\le3$ data fixes a term only if the term misses at most 2 of the units the argument reads (proved there). Terms missing $\ge3$ units carry weight-$\ge5$ data not determined by their low-weight slices:
- a CZ between a present and a missing unit flips signs only at weight 5;
- with 4 missing units, a controlled-X from a missing unit into $R$ changes $r_t$, and also changes whether a legal weight-5 map kills the term.

Near-fullness at a stall (round 58 S38251) still allows every term to miss $\Theta(\eta m)$ units, so such terms are typical. No line has used this yet.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 17 | `17-incomplete-terms.md` | S39220–S39259 | **Incomplete terms.** Classify the terms of a stalling (or partial-block stalling) decomposition by their missing-unit sets $M_t$. Determine how the weight-$\ge5$ vanishing constrains incomplete terms and their interaction with complete ones. Prove a gain law that counts incomplete terms, or show a stall forces a structure (for example, almost all terms complete on a common large unit set, after which the cube lemma and legality barrier apply) that contradicts the stall. Failing that, state the smallest precise open statement. Calibrate: an argument reading weights $\le4$ must also prove $f_4$-growth, which follows from $W_3$-growth; everything must give nothing false for $T\otimes T$. |
| 18 | `18-uniformity-in-Psi.md` | S39260–S39299 | **Does TG$'$ need the tower structure of $\Psi$?** Either construct a $\Psi$ on $R$ with $\chi(\Psi)\in[m^{4/3},m^{2+\epsilon})$ and $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$, or prove capped growth for broad classes of $\Psi$. Test magic-like candidates: $T^{\otimes k}$ and $W_3^{\otimes b}$ with $k,b=\Theta(\log m)$, which carry $W_m$'s scalars (S39064), and generic $\Psi$, where line 04 §1.5(c) and S0335 make $\chi(W_m\otimes\Psi)$ a spanning number. If a counterexample exists, isolate the property of $\Psi=W_m^{\otimes j}$ a proof must use, as a precise open card with a reduction. |

Referees: files 19–20, ids S39300–S39359, 30 each.

## Rules and output

Same as `00-brief.md`:
- No Bash, Glob or Grep. Use Read, Write and Edit only, with exact paths.
- Write a skeleton first; no single write may exceed 80 lines.
- Do not edit the ledger. Cards go in your own `cards-NN/` folder.
- Label results PROVED, SKETCH or OPEN, and NORM-BASED where that applies.
- Restatement-check every open card.

Output: Status line, 0 Inputs read, 1 Claims, 2 Obstruction, and a Hand-back of at most 25 lines with exact card file names.
