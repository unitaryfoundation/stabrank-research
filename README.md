# Stabilizer-rank lower bounds — the frank₃ program

Research notes on exact stabilizer-rank lower bounds (human-directed, with Claude as
research assistant; machine work is model-attributed via git branches, see *Conventions*).
Continues the line of [arXiv:2107.10551](https://arxiv.org/abs/2107.10551) (*Stabilizer
rank and higher-order Fourier analysis*, Quantum 2022).

## The problem

Let ω₈ = e^{iπ/4} and F_n(z) = ω₈^{|z|} on z ∈ {0,1}ⁿ (the phase function of |T⟩^⊗n up to
local Cliffords). The dictionary D_n consists of the (nonclassical) quadratic phases
g(z) = i^{d·z}(−1)^{q(z)}, d ∈ ℤ₄ⁿ, q an F₂-quadratic polynomial — exactly the full-support
stabilizer-state amplitude functions. Define

  frank₃(f) = min N such that f = Σ_{i=1}^N c_i g_i exactly, c_i ∈ ℂ, g_i ∈ D_n.

**Main problem: prove unconditionally that frank₃(F_n) ≥ n^{ω(1)}** (superpolynomial; the
minimum bar that is new is n^{2+ε}, since Ω̃(n²) is known for exact χ(T^⊗n) by
Mehraban–Tahmasbi 2024; the dream is 2^{Ω(n)}). The general-support version — true exact
stabilizer rank χ(T^⊗n) — also counts. This is the full-support form of the quadratic
uncertainty principle / Hatami's conjecture circle of questions.

*Reconstructed program origin (2026-07-31; original prompt not preserved verbatim):* the
program began from the goal "super-linear exact stabilizer-rank lower bounds", initially via
a degree-3 analogue of Sanyal's theorem (frank₃ vs rank₃), and was re-scoped after
Mehraban–Tahmasbi to structural/Fourier proofs, qudit generalizations, and superpolynomial
targets.

## The campaign prompt (2026-08-02, verbatim)

The multi-agent search for new approaches (whose state is in `campaign-registry.md`) was
launched by this prompt:

> "program attacks the problem through its Fourier-analytic core: lower-bounding frank₃," we
> have been trying this for many sessions now and we got some conditional results. this is
> fine. however, I want you to come up with new approaches to solve this main problem. Assume
> for purposes of this task that a complete affirmative proof exists. Partial progress does
> not count unless it implies exactly the resolution above.
>
> You have up to 10 concurrent agents available. Do not use a fixed assignment such as "N
> agents for strategy X." Instead, manage the search using the following heuristics: - Begin
> with a genuinely diverse portfolio of approaches. Agents should explore substantially
> different formulations, invariants, reductions, algebraic viewpoints, structural inductions,
> decompositions, flow formulations, transition systems, embeddings, extremal arguments, and
> computational sanity checks.
>
> - Do not tell most agents the currently favored approach. Preserve independence during
> early rounds so that agents do not all converge to the same attractive but incomplete
> reduction. - Maintain an explicit registry of approach families. Group agents by the
> mathematical idea they are using, not by superficial wording. If many agents converge to
> one family, redirect some of them toward underexplored formulations. - Do not allow one
> approach to dominate merely because it gives elegant reductions. A route that ends at a
> lemma equivalent in strength to the original conjecture is not close to completion unless
> it supplies a genuinely new proof of that lemma. - When an approach stalls at a
> theorem-strength missing lemma, mark that route as blocked. Only continue assigning agents
> to it if someone proposes a materially new mechanism, invariant, or construction. - Keep
> several incompatible proof routes alive through multiple rounds. Cross-pollinate ideas only
> after independent agents have developed them far enough to expose their real strengths and
> gaps. - Use adversarial agents throughout. - Require agents to return concrete lemmas,
> constructions, equations, or counterexamples to proposed sublemmas. Reject status reports,
> vague optimism, and claims that an unproved global compatibility statement is "routine." -
> The root agent should repeatedly synthesize, challenge, redirect, and launch new rounds. Do
> not stop after the first wave fails. Produce a complete proof if one survives audit;
> otherwise report only the strongest rigorously proved derivation and its exact remaining
> gap. Do not return merely because current approaches fail or agents report theorem-strength
> gaps. Continue launching new rounds, reopening blocked approaches only when there is a
> genuinely new mechanism, and searching for fresh formulations. Return only when a complete
> affirmative proof has been found and survives adversarial audit. Do not return a reduction,
> partial result, isolated missing lemma, "best effort" summary, or explanation of why the
> problem is difficult. Spend at least 8 hours on this before even thinking of returning or
> giving up. Public search may be used only for ordinary mathematical background or standard
> named theorems, not to search for a solution to this exact conjecture or benchmark. Do not
> search the public web merely to determine whether this problem is open, and do not answer
> that it is open.

The campaign was closed by stop order on 2026-08-03 without a complete proof; its full
outcome (one new theorem-grade upper bound, new exact values, two reduction programs with
finite isolated gaps, and a dozen barrier theorems) is in `campaign-registry.md`.

## Current headline results

- **Conditional exponential lower bound** (Theorems X/X1/X2, `certificate-attack.md` §10,
  paper draft `note2/structural-magic.tex`): N·‖c‖₂² ≥ ε^{−2}; under class-independence (H1)
  or syndrome surjectivity, N ≥ (4/3)^{n/2}, all prime dimensions.
- **Theorem SS / DT** (§7.19, §8.1): syndrome-surjective decompositions of delta-type targets
  satisfy the sharp 2^{n/2} bound; unconditional deficiency–thickness dichotomy.
- **NEW upper bound (campaign, 2026-08-03): frank₃(F₄) ≤ 6**, hence
  **frank₃(F_n) ≤ 6^{n/4}·O(1) = 2^{0.6462n}**, beating the previous 4^{n/3} = 2^{0.6667n}
  record. Witness and verification in `campaign-registry.md`.
- **Exact values: frank₃(F₁, F₂, F₃) = 2, 3, 4** (each multiply and independently proved);
  frank₃(F₄) ∈ [4,6], with two of the five impossibility cases for "≥ 5" fully closed.
- **Barrier theorems**: Gram/second-order methods cap at O(n) (Part IV); commutant moments,
  slice-rank/spectral invariants, single-layer symmetrization, chain restrictions,
  ℓ¹-functional families, naive carry accounting, and linear-code obstructions are all
  provably insufficient (campaign registry).

## Where a successor should start

Two live reduction programs, each ending in finite hand computations (details and exact
statements in `campaign-registry.md`, "Final state" section):

1. **STAIRCASE (π-adic)**: the coefficient-free F₂ system Σ det(M_i + diag x) = 1 with rank
   r(n); r(3) = r(4) = 4; pivot: decide r(5) via the case-(iii) elimination (~a dozen
   S₅-orbits). r(5) ≥ 6 gives the first strict growth; conjecture (adversarially supported):
   r(n) = 2^{⌈n/2⌉}.
2. **RELFAC (ℚ(i)-rigidity)**: finish frank₃(F₄) ≥ 5 — cases (i-b), (iii), (iv), with the
   Pair Lemma as the designated tool; then the no-stall dichotomy G2 converts strict growth
   into an engine.

Bankable write-up: the 6^{n/4} upper bound (self-contained, verified).

## Repository guide (reading order for a newcomer)

1. `README.md` — this file.
2. `session-log.md` — condensed session-by-session history of the whole program.
3. `certificate-attack.md` — the main research log (Parts I–IV, §1–§12): all proofs,
   dead ends, and status labels. The single source of truth for the pre-campaign program.
4. `campaign-registry.md` — the 2026-08-02/03 multi-agent campaign: approach families,
   audited results, barrier theorems, final state of both live programs.
5. `note/quadratic-calibration-note.tex` (+pdf) — polished write-up #1 (calibration theorem,
   regularity toolkit; only proven statements).
6. `note2/structural-magic.tex` (+pdf) — polished write-up #2 (Theorems X/X1/X2, NT, T).
7. `notes-frank3-program.md` — early program notes (partly superseded; kept for context).
8. `calibration/` — exploratory notes, literature sweeps, and the (historical) numerics
   scripts from before the no-scripts directive.
9. Background paper: [arXiv:2107.10551](https://arxiv.org/abs/2107.10551) (not committed;
   fetch from arXiv).

## Conventions

- **Branches are model-attributed**: `main` (formerly `fable`) = work by Claude Fable 5,
  `opus5` = work by Claude Opus 5. New work goes on the branch of the model that produced it; merges are
  reviewed (see §8, §12 of `certificate-attack.md` for review protocols and verdicts).
- **Status labels** in working files: [PROVED-HERE] = complete argument written, pending one
  independent pass; [SKETCH] = outlined, not complete; [OPEN] = target. Nothing unlabeled
  should be trusted.
- **No scripts / reasoning only** (standing directive since 2026-08-02): proofs by hand;
  numerics only as explicitly sanctioned sanity checks. The `calibration/*.py` files predate
  this rule.
- Claims imported from the literature are cited at point of use; everything else is
  self-contained in the working files.
