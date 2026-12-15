# Earlier high-precision and tower proofs

This Lean 4.29.1 project follows the independent projector manuscript in
[PR 15, revision a0ec625](https://github.com/unitaryfoundation/genesis-publications/pull/15).
It proves the rank bounds **conditional on the mathematical inputs below**.
It also includes two extensions suggested by the review. The TeX draft
is unchanged.

## Reproduce the checks

Run these commands from this directory, with elan installed.

```sh
lake exe cache get
lake build
lake env lean Audit.lean
```

[Audit.lean](Audit.lean) prints the result types and their logical axioms.
Check both. Ordinary hypothesis parameters and structure fields never
appear as axioms in Lean's `#print axioms` report. The finite computations
use the kernel. The project requires no local copy of the paper or ATG.

## Entry points

All names are in the `Projector` namespace. [Consequences](Projector/Consequences.lean) also covers length zero for T
in `fidelity_all` and `fixed_all`. The asymptotic statements use `Filter.atTop`.

| Declaration | Result |
| --- | --- |
| [paper_precision](Projector/Paper.lean) | Theorem 1 with the two little-o error sequences from the draft. The CCZ and T lower rates are 0.0582 and 0.01455. |
| [precision_bounds](Projector/Comparison.lean) | The same rates for errors O(2^(-0.10175 k)) and O(2^(-0.0254375 m)). The code dimension uses 0.2034. |
| [squared_exponent](Projector/Consequences.lean) | The T rate 0.01455 for error 2^(-m²). |
| [error_reduction](Projector/Tower.lean) | Both inequalities through 27P CCZ and 108P T resources. Independent of tensor comparison. |
| [paper_fidelity and paper_fixed](Projector/Paper.lean) | Theorem 2 with exponent 1/3000 and the stated fidelity threshold. |
| [ccz_fidelity and ccz_fixed](Projector/Paper.lean) | Corresponding CCZ bounds with exponent 1/750. |
| [fixed_asymptotic](Projector/Consequences.lean) | Both lower bounds eventually for any fixed error with squared error below 1. |

## Assumptions to review

1. [Rank.lean](Projector/Rank.lean) defines `Ray` by affine support with
   a quadratic phase in Z/4, allowing zero and arbitrary scaling. The
   identification with the Clifford-orbit definition is standard
   stabilizer theory and lies outside this development. `Budget` bounds
   squared Euclidean error by the square of the supplied tolerance.
   `chi` minimizes the number of rays. All uses as an error tolerance
   in the paper have nonnegative input.
2. [Spectrum.lean](Projector/Spectrum.lean) gives the precise assumed
   costs. `Spectrum k` packages specialized compatible-system laws for
   this format, including folded sums, permutation wire prices, the BFG
   normal form with local decoding, and wire transport for a rectangle
   and for two contracted triangles. Its `comparison` field uses the
   specialized ATG Theorem 8.1 inequality with a bounded remainder.
   [Comparison.lean](Projector/Comparison.lean) proves that the remainder
   vanishes and derives the bounds for the actual source and correction.
   It uses a fixed transport scale of 1/100000. The construction of
   these cost envelopes from abstract compatible systems, the flat
   and their identification with ATG's definitions are **not verified**.
   In particular the theorem parameter is stronger than just the
   displayed stability inequality in the paper.
3. [Tower.lean](Projector/Tower.lean) specifies the extra inputs for
   fixed error. `FieldData` gives the two standard presentations of
   the same 256-element field. `FunctionFieldInput` supplies the usual
   Riemann–Roch evaluation consequences under degree and point-count
   conditions, including evaluation of triple products in the larger
   space. `TowerInput` supplies levels with the Garcia–Stichtenoth
   bounds and those evaluation facts. The field and tower existence
   theorems are external. Neither hypothesis specifies a fault bound,
   a phase circuit or a rank inequality.

## Proof map

* [Reconstruction](Projector/Reconstruction.lean) combines the Bell
  sector, random hashes, conditional bucket estimates, covariance and
  independent sampling. [Preparation](Projector/Preparation.lean)
  supplies the input to reconstruction from a stabilizer expansion.
* [Four](Projector/Four.lean) proves conversion of four T resources
  per CCZ, including postselection and normalization.
  [Power](Projector/Power.lean) proves the tensor-power and projection
  statements used for fixed error.
* [Moments](Projector/Moments.lean) verifies all 64 entries for the four
  packed elements in the polynomial basis. [Karatsuba](Projector/Karatsuba.lean)
  constructs 27 products by iterating the quadratic extension formula.
  [Lift](Projector/Lift.lean) builds the linear encoders from the
  evaluation spaces. [Registers](Projector/Registers.lean) and
  [Circuit](Projector/Circuit.lean) handle character cancellation and
  the dependent multiplier draws. [Amplification](Projector/Amplification.lean)
  selects and rescales a pure branch without assuming independent errors.
* [Geometry](Projector/Geometry.lean), [Bounds](Projector/Bounds.lean),
  [Refinement](Projector/Refinement.lean) and [Fixed](Projector/Fixed.lean)
  contain the numerical estimates and limiting arguments. The proof
  specializes the transport calculation to the parameters in use.
