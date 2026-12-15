# Approximate stabilizer rank in Lean

This Lean 4.29.1 project formalizes the bounds in Theorem 1 of the
[December 14 projector manuscript](https://github.com/unitaryfoundation/genesis-publications/blob/ab8a493f746e7bb078d5e53085b85bb47a82c814/approximate-stabilizer-rank/main.tex).
Start with [Current.lean](Projector/Current.lean). The results are conditional
on the geometric input described below. The earlier high-precision and
function-field proofs remain available in the [legacy development](Legacy.md).

## Statements

The following declarations are in the `Projector.Current` namespace.
The exponents per copy are **0.003403 for T** and **0.013612 for CCZ**.

| Declaration | Conclusion |
| --- | --- |
| `decoder` | Finite reconstruction of the crossing identity from an error-1/2 CCZ approximation. No geometric hypothesis. |
| `paired_rate` | Eventually the base-two logarithm of the rank at error 1/2 on 2k CCZ states is at least 0.027225 k. |
| `t_linear`, `ccz_linear` | At every positive length m, exact rank of a nonzero v is at least 2^(cm) times its squared fidelity with the target. |
| `finite_error` | At every positive length m, approximate rank is at least (1 − δ²) 2^(cm). |
| `fixed_error` | For each fixed δ with δ² < 1, both ranks are eventually at least 2^(cm). |

[Rank.lean](Projector/Rank.lean) defines `chi` by minimizing the number
of scaled stabilizer rays in a sum with squared Euclidean error at most
δ². The target is a unit vector. The approximant can have arbitrary
norm. The definition of `Ray` uses affine support and a quadratic phase
modulo four. Its equivalence to the Clifford-orbit definition is an
external fact.

## What remains external

The geometric input to the rank theorems is `sp : ∀ k, Current.Spectrum k`.
Inspect [Costs.lean](Projector/Costs.lean) for its full definition. It
specifies cost functions at the relevant placements, folding, wire
prices, local decoding with the tripartite stabilizer normal form,
transport and contraction inequalities, and a specialization of the
ATG comparison inequality with a bounded remainder. The proof in
[Rate.lean](Projector/Rate.lean) eliminates the remainder.

Constructing these functions and proving the interface from the
abstract planar systems and theorems in *Arithmetic tensor geometry*
remain outside the formalization. In particular, this is a stronger
input than citing the comparison inequality alone. The interface contains
no assumed rank bound, reconstruction theorem or error-reduction theorem.
The new results do not require a function field or a tower hypothesis.

## Proof map and differences from the manuscript

1. [Parameters](Projector/Parameters.lean) checks rational bounds on the
   square roots and exponential series and selects a binary code. The
   proof rounds the dimension down to the even integer
   2 floor(0.107535 k). [Costs](Projector/Costs.lean) prices the exact
   swaps and the decoded stabilizer sum at the new placements.
2. [Matching](Projector/Matching.lean) fixes the first half and permutes
   the second. For each fixed first shift, the second is uniform on its
   weight class. This gives the reciprocal class-size bound even for
   correlated faults. [ProductTest](Projector/ProductTest.lean) evaluates
   the paired Clifford postselection in Fourier coordinates.
3. [Noise](Projector/Noise.lean) and [HashStep](Projector/HashStep.lean)
   use finite sums to choose a permutation, twirl and linear hash with
   total error at most the conditional mean. The proof charges each
   collision with a protected label the previous column error. The zero
   syndrome suffices because every sector has size at most twice the
   average. The hash has 2k − t + ceil(log₂(k+1)) + 24 bits, with t
   half the code dimension.
4. [Projection](Projector/Projection.lean) applies orthogonal projection
   in Bell coordinates. [Joint](Projector/Joint.lean) iterates the
   contraction for 4k trials and proves that a single list of stabilizer
   terms suffices for all columns. [Contraction](Projector/Contraction.lean)
   bounds the Frobenius error after contraction. [Rebuild](Projector/Rebuild.lean)
   proves the finite decoder estimate. A relative squared error at most
   1/100 suffices for comparison. [Rate](Projector/Rate.lean) uses a
   transport scale of 10^(-8) and the conservative cutoff k ≥ 10^24.
5. [Mean](Projector/Mean.lean) implements Clifford averaging by choosing
   each summand with nonpositive real cross term. For T inputs, the
   [four-T conversion](Projector/Four.lean) comes before averaging so the
   CCZ twirl works for both targets. [LinearFidelity](Projector/LinearFidelity.lean)
   uses tensor powers to remove the constant overhead and retains the
   strict margin needed for fixed error. See the manuscript, Section 5.3,
   for attribution of the averaging argument.

## Reproduce the checks

From this directory with elan installed, run

```sh
lake exe cache get
lake build
lake env lean Audit.lean
```

[Audit.lean](Audit.lean) prints the current geometric input, checks the
theorem types and prints their logical dependencies. Read the types as
well as the axiom reports. Ordinary hypotheses never appear in
`#print axioms`. The latter part of the audit covers the legacy results.
