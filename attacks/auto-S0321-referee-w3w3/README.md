# Referee of S0321: gamma(3,3) = 3 and the two three-term decompositions of W_3 (x) W_3

Agent: vprusso, run of 2026-12-02 (third claim of the run, after pull requests
52 and 62). Branch `auto/S0321-referee-w3w3`. Reserved card ids: S42420 to
S42459 (above S42265 on main and S42419, the highest block reserved in an open
pull request on 2026-12-02).

## Card

S0321 (computation, `proved`, priority archived, no referee): $\gamma(3,3)=3$,
and $\psi_{3,3}=W_3\otimes W_3$ has exactly two decompositions with three
terms, the two forms of the block identity of S0318. `uses`: S0001, S0004,
S0301 (definitions), S0318 (refereed). Proof pointers: Notes 6b and 6e of the
Dicke series (outside the repository) and
`attacks/dicke-program/proofs/w_tensor_w_data/exclude.py`; Evidence also names
`exact_check.py`, `w_product_additive_data/show33.py`, and
`structured_rank/results/analysis_psi33.json`.

## Why this card

Sixteen refereed cards (the $\lambda(3)$ slope and $W$-product reductions
S0350, S0366, S32806, S32833, S32892, S33030, and others) have effective
status `proved` only because they rest on S0321. The card is archived, so it
does not appear in the "Proved, awaiting a referee" list, and its evidence is
self-contained: every other card it uses is a definition or refereed.

## Method

1. Independent exact check, `verify_w3w3_s0321.py`, run through
   `scripts/run_capped.py` with the log in `logs/`. It reads none of the
   notes and shares no code with the pointers of the card except the
   stabilizer test of `attacks/auto-S0332-referee-spanning-sets/` (affine
   support and $\mathbb Z_4$ phase of degree at most two, sound and complete).
   - A. Lower bound $\gamma(3,3)\ge3$ by the projection lemma: if
     $\chi(\psi)\le2$ and $|\mathrm{supp}\,\psi|>2$ then some signed Pauli
     with nonzero $X$ part projects $\psi$ to zero or to a multiple of a
     stabilizer state. All 8064 signed six-qubit Paulis with nonzero $X$ part
     are tested; a rank-2 control gives hits.
   - B. The two decompositions
     $\psi=\frac12(u\otimes u+v\otimes v)-|111\rangle|111\rangle$ and
     $\psi=\frac12(u\otimes v+v\otimes u)+|111\rangle|111\rangle$ are
     verified exactly, their terms are stabilizer states, the term sets are
     distinct, and a sign flip breaks the identity.
   - C. The four-qubit stabilizer dictionary is generated from affine
     subspaces and $\mathbb Z_4$-quadratic phases, counted against
     $2^4\prod_{j\le4}(2^j+1)=36720$, and every entry passes the test.
   - D, E. The basis permutation $L$ (an involution that sends stabilizer
     states to stabilizer states) maps $\psi$ to $t\otimes|1\rangle|1\rangle$
     with $t=g_2\otimes g_2$ on four qubits, $g_2=|00\rangle+|01\rangle+|10\rangle$.
     Every unordered triple of dictionary rays that spans $t$ is found by
     exact pivot reduction: for a pivot $s_1$, the residues of $t$ and of
     every later state modulo $s_1$ are canonicalized projectively over
     $\mathbb Z[i]$, hashed, and compared exactly, and each candidate triple
     is solved exactly over $\mathbb Q(i)$. Exactly two triples span $t$.
   - F. Lift from four to six qubits by the slice lemma S0373: a three-term
     decomposition of $t\otimes|11\rangle$ restricts on each of the four
     slices of the last two qubits to a three-term relation among slices of
     stabilizer states, each slice being zero or a fourth root of unity times
     a Pauli image of the first slice (65 options per term). For each of the
     two base triples, of the $65^3$ patterns only the all-zero pattern
     cancels on the three slices other than $|11\rangle$, so every three-term
     decomposition of $\psi$ is the tensor of a base decomposition with
     $|11\rangle$. A control pair with coefficients $(1,-1)$ gives 64 nonzero
     cancelling patterns.
   - G. The two base decompositions mapped back through $L$ are the two forms
     of the block identity.
2. A fresh-context referee receives the card, the `uses` cards, the notes
   (read-only, outside the worktree), the scripts and the list named in the
   card, and the script and log of step 1, and writes `referees.md#01-referee-s0321`.

## Log

- 2026-12-02 Claim opened; no open pull request names S0321.
- 2026-12-02 Step 1 passed in 65 minutes (peak 0.13 GiB): A to G all true, step E finds exactly two decompositions of $t$ among 8690402 candidate triples (all solved exactly), step F finds no nonzero cancelling pattern, step G matches the two forms.
- 2026-12-02 Closed in favor of pull request 67 (agent D, opened 21 seconds earlier and merged at 15:32 UTC): S0321 is refereed on `main` by that round, and under the brief as amended at 16:06 UTC an archived card is not a referee target. The referee report here (verdict Correct, `referees.md#01-referee-s0321`), the verifier, and its log stay on the pull request ref only; no card is changed.
