# Dicke-state stabilizer rank (private working folder)

Everything in this folder is private: joint work in progress with Farrokh
Labib, plus the magic-state note under embargo. Nothing here goes to the
public stabrank repository, the public site, or any external service.

## Layout

- `references/`: Labib's W-state paper and Dicke draft, the magic-state
  note (embargoed), and the LaTeX source of arXiv:2605.28586 used as the
  style template.
- `drafts/`: dated PDFs. `2026-09-30_results_first.pdf` is the current
  paper, built from `paper/main.tex` (results in the main text, proofs in
  appendices, red TODOs at open points). Earlier PDFs are superseded.
- `notes/`: the merge plan and the merge notes written for Farrokh (what
  in his draft was found incorrect and what the merge did). The
  literature check of 2026-09-25 is folded into the paper's prior-work
  paragraph and its bibliography.
- `proofs/`: source proof notes and attempts. Every result that survived
  review lives in vetted form under `notes/series/` (20 notes, see its
  README); the paper is built from the series, not from `proofs/`.

## Where the rest lives

- Paper source (LaTeX, compiled PDF, CHANGES.md): `../stabrank-research/dicke/`
  on that repository's `main` branch (private repository, not pushed).
- Computations, certificates, Lean modules, and the research notes
  (NOTES.md, sections 1 to 8.12): branch `private-dicke` of the stabrank
  checkout, worktree `../stabrank/.claude/worktrees/agent-a24cea6592be30d0a/`,
  under `research/private_dicke/`. Local branch only, never pushed.
- Pod artifacts of the D(7,2) rank-4 exclusion: committed on that branch
  under `research/private_dicke/results/D72/`.

## Status (2026-10-02)

- Certified: chi(D(7,2)) >= 5 (rank-4 exclusion, 655,139 items, 0 hits;
  the cancelling-hidden-pair case re-decided separately on 2026-10-02,
  Note 5b and private-dicke H2_SOUNDNESS.md). Open cells at n <= 8:
  (7,2), (8,2), (8,3), each in {5, 6} (chi(D(8,2)) <= 6 since 2026-10-01).
  A rank-5 exclusion at (7,2) would settle all three at 6 by slicing.
- Rank-5 exclusion at (7,2) (private-dicke RANK5_DESIGN.md, measured on the
  compiled census kernel): census 1,200 to 1,800 pod CPU-hours plus matching
  1,500 to 2,800; about sixteen working days of kernels. Not started.
- Transfer (Notes 1, 1b, 1c, 1d): for every non-stabilizer state psi on d
  qubits, c_T/3 <= c_psi <= 4(2^d - 1) c_T; for generic states (transcendental
  amplitude ratio) c_T <= c_sym <= c_psi; any postselected preparation of a
  layer uses at least n - 2 magic states; universal extraction protocols need
  six copies. The exact transfer chi(D(n,k)) <= chi(T^(4(n - h(n)))) is
  machine-checked in Lean for every n (private-dicke lean/Dicke).
- Spanning sets (Note 2d, verified 2026-10-02): S(7) <= 12, S(8) <= 15,
  S(9) <= 18, S(10) <= 24, S(11) <= 36, S(12) <= 45, S(13) <= 54,
  S(14) <= 81; c_sym <= log2(54)/13 = 0.4427.
- Layer constants (Notes 6d, 6g): c*_k exists at every k, is a k-uniform
  hypergraph infimum; c*_1 = 1/2, c*_2 <= 3/16, c*_3 <= 1/12, decay rate
  1.4774; if c*_k = 0 then c*_k' = 0 for all k' >= k, so positivity is one
  threshold in the weight; finiteness of the decay exponent rho is open.
- W (x) W (Notes 6e, 6g): ceil(a/2) + ceil(b/2) - 1 <= gamma(a,b) <=
  ceil(a/2) ceil(b/2); gamma(3,3) = 3, gamma(3,4) = gamma(4,4) = 4; slopes
  lambda(a) = lim gamma(a,b)/b exist and c** = inf lambda(a)/a; gamma(3,6) = 4
  would give c** <= 2/9 and refute c** = 1/4. Pod chain for gamma(3,5),
  gamma(3,6) ready (proofs/gamma_3b_data/pod_chain.sh, 20 to 80 CPU-hours).
- Paper: paper/main.tex, 39 pages after the cut of 2026-10-04 to six core
  statements (paper/CHANGES_core_cut_2026-10-04.md); 47 after the cut of
  2026-10-03, 65 before (the cut of 2026-10-03 was to the
  statements the abstract depends on), 7 TODOs (literature check, Labib's
  W-proof merge, rank-5 decision, Labib's input on two copies of W, the
  rank-5 cost estimates, the supplement). Moved to the supplement, which is
  the series Notes 1d, 6b, 6c, 6g, 6h, 6i, and 7, and named in one sentence
  each in Section 2.7: the transfer constants (generic states, nullity,
  six-copy minimum), the decay exponent rho and the best bound b(k),
  weighted layers, Clifford symmetries of optimal decompositions, where the
  linear bound is attained, fidelity and block projection, the block
  recursion with gamma(5,5) <= 7 and the slopes lambda(a), the proof of
  c**/4 <= c* <= c**/2, layer restrictions and blind bidegrees, the
  separability data of the complete decomposition lists, and the open
  problems that concerned only these.
- Open target (Farrokh): a superquadratic lower bound at a fixed layer
  k >= 3; parked, see `proofs/` and the series Notes 8 to 8f for the closed
  routes.
