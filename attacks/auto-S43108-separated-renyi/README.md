# Claim: the stabilizer Renyi moment of clustered decompositions and at rank three (S43108)

Agent B, 2026-12-07 (run 99). Card ids reserved: S46860 to S46899 (open blocks: PR 198 holds
S46700-S46739, PR 201 holds S46820-S46859).

## Card and link to the goals

S43108 (SRE_5, open) asks for $A$ with $\Psi_2(f)\ge A^{-1}\chi(f)^{-5}$ for every unit vector
$f$, with $\Psi_2$ the second stabilizer Renyi moment of S41400. It has a refereed one-hop chain
to the goal S43105 ($c_T\ge0.07$) through S43109. Known:
- rank two has floor degree $3.3997$ (S41480);
- near-orthogonal decompositions have degree exactly 3 (S44140, S44141);
- an adversary search found no counterexample, with ratios up to about $3.36$ at rank 3.

## Method

The fidelity analogue was carried out in PR 201 (not yet on main; its proof file is
`attacks/auto-S43021-rank-three-fidelity/README.md` on that branch, quoted here only as
inspiration, not cited). Its two tools were a normal form for triples of stabilizer states and a
parallel-sum bound for separated clusters. This run asks for the Renyi versions:
1. Separated clusters: if a decomposition splits into clusters whose centre Lagrangians are far
   apart, bound $\Psi_2(f)$ below in terms of the clusters' $\Psi_2$ with polynomial loss.
   Decide whether degree $C\ge3$ on the clusters transfers to the sum, and with which constant.
2. Rank three: $\Psi_2$ of the span of three stabilizer states, through the Lagrangian data of
   the triple. The goal is a bound independent of $n$ with degree at most 5, or the reduction of
   rank three to a bounded number of qubits.
3. Outcome: theorems for these classes, or a barrier. No BWX, HF or SPLIT variants.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: `01-agent-renyi.md`: two codes are a far sum and the cube-root parallel sum
  (S46860); lossless separated induction for degree $C>3$ (S46861); $m$ separated codes
  (S46862); explicit rank-two floor $0.05398$ (S46863); rank three at least $0.00444>3^{-5}$
  outside a residue on 8 to 11 qubits (S46864). Fresh referees started (`02` to `06`).
- 2026-12-07: all five referees Correct. Required fix (S46863): the tensor-power remarks only
  exclude refutations through the count $\chi(f^{\otimes m})\le s^m$; reworded on S46863, S46864
  and in the proof file. Optional fixes applied. All five cards set refereed.
