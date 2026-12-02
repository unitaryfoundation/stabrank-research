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

1. Independent exact check of the parts that need no reading of the notes:
   the lower bound $\gamma(3,3)\ge3$ by the projection lemma (if
   $\chi(\psi)\le2$ and $|\mathrm{supp}\,\psi|>2$ then some signed Pauli with
   nonzero $X$ part projects $\psi$ to zero or to a multiple of a stabilizer
   state), applied to all 8064 signed six-qubit Paulis with nonzero $X$ part,
   with the stabilizer test of `attacks/auto-S0332-referee-spanning-sets/`
   (affine support and $\mathbb Z_4$ phase of degree at most two); and the two
   decompositions $\psi=\frac12(u\otimes u+v\otimes v)-|111\rangle|111\rangle$
   and $\psi=\frac12(u\otimes v+v\otimes u)+|111\rangle|111\rangle$ verified
   exactly, their six terms shown to be stabilizer states, and the two term
   sets shown distinct.
2. A fresh-context referee receives the card, the `uses` cards, the notes
   (read-only, outside the worktree), the scripts and the list named in the
   card, and the script and log of step 1, and writes `01-referee-S0321.md`.
   The count of three-term decompositions (Note 6e, Theorem 4) is the part
   only the referee checks.

## Log

- 2026-12-02 Claim opened; no open pull request names S0321.
