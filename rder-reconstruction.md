# r_der reconstruction brief

2026-08-06. Why this is now the critical staircase object: r(n) is
linear (proved through n = 6, consistent at 7), so the conditional
2^{Omega(sqrt n)} route and the unconditional N >= min{r_der(n),
Omega(n/log n)} both live or die with r_der. The registry frontier
(F1) already called r_der superpolynomiality central; our refutation
of r(n)'s growth makes it the only staircase quantity left standing.

## What the registry preserves (R3/CASCADE, audited)

- Linearity collapse: the ledger is one O-linear membership
  tau in Span_O{h_i}; carries canonical; injections = O-coefficients.
- Depth cap m* <= 2N log2(N); blocks-ledger equality m* - n = log2(N).
- Subleading closed forms h2, h3 (derivative-of-det);
  mu_4-minors divisible by (1+i)^{k-1}.
- Shallow-cascade theorems: m* <= n+3 ==> N >= r_der(n);
  m* <= n+7 ==> N >~ sqrt(r_pair).
- (F1)+(F2)+(F3) ==> 2^{Omega(sqrt n)}.

## What must be re-derived (dead transcripts)

1. The pi-adic ledger formalism itself (O = Z[i]? carries, h_i).
2. The DEFINITION of r_der (a derived-system analogue of r(n) with
   depth/cascade structure) and of r_pair.
3. The proof of the shallow-cascade theorem, which is the projection
   lemma that actually connects decompositions to a finite system;
   note it must be consistent with frank3(F_2) = 3 being odd, which
   raw r(n) is not (see lift-experiment.md correction). Whatever
   r_der's constraint system is, it cannot force even N.
4. r_der's relation to r(n): if r_der <= r pointwise, linearity of r
   would cap r_der too and close the staircase entirely; if r_der can
   exceed r, compute r_der at small n with the existing tooling
   pattern (constraint extraction by interpolation, exhaustion with
   validation controls) and test (F1) the way we tested r's growth.

## Order of work

(a) Re-derive the ledger from the F_n structure directly (the
mu_8-vs-mu_4 squaring identities are the entry point); (b) state and
prove the shallow-cascade projection; (c) compute r_der(1..4);
(d) decide whether (F1) survives contact with data, exactly as
r(n) = 2^{ceil(n/2)} did not.

## Derivation log

### Entry 1 (2026-08-07): the squaring identity and the level structure

Let F(z) = omega_8^{|z|} = sum_i c_i t_i(z), with t_i(z) =
i^{d_i.z} (-1)^{q_i(z)} and c_i in C nonzero. Two exact facts:

(1) F^2(z) = i^{|z|} = i^{1.z} (all-ones d, q = 0): the SQUARE of the
target is itself a dictionary element. Squaring the decomposition:

    sum_i c_i^2 (-1)^{d_i.z}
      + 2 sum_{i<j} c_i c_j t_i t_j  =  i^{1.z},

using t_i^2 = (-1)^{d_i.z} (squares of dictionary terms drop to level
mu_2: pure sign phases, quadratic part killed).

(2) Products stay in the dictionary with an F2-shadow correction:

    t_i t_j = i^{(d_i XOR d_j).z} (-1)^{q_i + q_j + (d_i AND d_j).z}.

Interpretation: over O = Z[i] with pi = 1+i (pi^2 = 2i), the squared
equation separates by pi-valuation: the diagonal terms c_i^2 carry the
level-mu_2 part, the cross terms carry an explicit factor 2 = -i pi^2,
and the right side is level mu_4. This is the seed of the "ledger":
matching pi-valuations term by term forces membership relations among
the phase data, and iterating (squaring again, or applying difference
operators Delta_a f(z) = f(z + e_a) conj(f(z)), which reduce quadratic
phases to linear ones and linear to constants) produces the cascade.
The registry's "derivative-of-det" subleading forms h_2, h_3 should
arise from evaluating the iterated differences against Gauss sums,
which is where determinant-like quantities (and hence an r(n)-shaped
shadow WITH coefficient data attached) enter. Crucially, the
coefficients c_i survive in the shadow here (unlike raw r(n)), which
is how an odd N like frank_3(F_2) = 3 can be consistent: the derived
system constrains (c, q, d) jointly, not the (q, d) parity alone.

Next entry: work out the n = 1 and n = 2 cases of the squared system
explicitly and identify the first ledger membership tau in
Span_O{h_i} that the registry's linearity collapse refers to.

### Entry 2 (2026-08-07): the n = 1 ledger, explicitly

n = 1, N = 2, terms 1 and i^z (the unique minimal dictionary shape).
Original equation at z = 0 gives c1 + c2 = 1. The squared system at
z = 1 gives c1^2 - c2^2 + 2 c1 c2 i = i. Writing s = c1 - c2 and
eliminating via c1 + c2 = 1:

    s^2 + 2 i s + 1 = 0,      s = i(+-sqrt2 - 1).

Checked against the known exact decomposition
c2 = (omega_8 - 1)/(i - 1): numerically s = i(sqrt2 - 1). Both roots
lie in Q(omega_8) but NOT in Q(i); pi-adically (pi = 1 + i,
2i = i pi^2 up to units) the equation reads s^2 + 1 = 0 mod pi^2,
forcing s = +-i mod pi with unit pi-valuation content.

Reading: the derived system at n = 1 is a monic quadratic over Z[i]
in the coefficient data, and its mod-pi^k reductions are the finite
"ledger" constraints. This is the same mu_4-Diophantine species as
the RELFAC endgame facts in the registry (gamma^2 = i barred over
Q(i); factors (t_j +- i) never vanish): the two programs share their
arithmetic engine, as expected if RELFAC is the successor formalism.

Shape of the conjectured general picture: r_der(n) = least N such
that the coefficient variety (the joint (c, q, d) system generated by
squaring and difference operators, filtered by pi-valuation) is
nonempty. Level-0 of the filtration recovers combinatorial parity
data (this is where an r(n)-like shadow lives, but coefficient-aware,
hence no even-N obstruction); higher levels are Diophantine over
Z[i]. Next: n = 2, N = 3, where an odd family exists, to see the
first genuinely multi-term ledger and compute r_der(2).

### Entry 3 (2026-08-07): n = 2 in full; the symmetric-subspace mechanism

Exhaustive enumeration (machine/n2dec.py): F_2 admits EXACTLY four
3-term decompositions, namely the four 3-subsets of the sub-dictionary

    D_sym = { 1, (-1)^{z1 z2}, i^{z1+z2}, i^{z1+z2}(-1)^{z1 z2} }

(d in {00, 11}, q in {0, 1}: the terms invariant under z1 <-> z2).
Explanation: F_2 is swap-symmetric; the symmetric function space on
F_2^2 is 3-dimensional; the four symmetric dictionary terms span it
and any three form a basis. So frank_3(F_2) = 3 is a DIMENSION count:
the odd value is the dimension of a symmetry-reduced function space,
which no parity-constrained (q, d)-only shadow could see. Confirmed:
the (q, d) shadows of these decompositions are not r-families (their
det-sums equal x1 + x2 + x1 x2, not 1), consistent with the
correction in lift-experiment.md.

Consequences for the reconstruction: (i) the derived system must
incorporate the symmetry type of F_n (S_n-isotypic decomposition of
the function space), and dimension counts of isotypic components are
lower-bound mechanisms in their own right; (ii) the genuinely
Diophantine content at n = 2 is the TWO-term exclusion
(frank_3(F_2) >= 3, proved twice per the registry): F_2 lies in no
2-term span. Deriving that exclusion pi-adically is the next entry,
since it is the smallest instance of the ledger actually forbidding
something, which is what a lower-bound engine must do at scale.

### Entry 4 (2026-08-07): the two-term exclusion and its lambda-adic frame

Machine fact (machine/n2pairs.py): none of the 28 dictionary pairs
admits an exact 2-term decomposition of F_2, re-verifying
frank_3(F_2) >= 3 independently of both registry proofs.

The lambda-adic skeleton of the analytic proof (lambda = 1 - omega_8,
the prime above 2 in Z[omega_8]; v(2) = 4): dividing a putative
F_2 = c_1 t_1 + c_2 t_2 by t_1 gives c_1 + c_2 u(z) with u mu_4-valued
and u(0) = 1, against target values in omega_8-cosets. The key
valuations: v(omega_8 alpha - 1) = 1 for any alpha in mu_4 (elements
of mu_8 outside mu_4 sit at distance lambda from 1), while
v(mu - 1) in {2, 4} for mu in mu_4, mu != 1. Eliminating c_1 via the
z = 0 equation forces v(c_2) in {-1, -3}: the coefficient is not
lambda-integral, and propagating this through the remaining equations
mismatches valuations branch by branch. One degenerate branch (where
the z = (1,1) equation collapses onto the z = 0 equation) needs the
support constraint on t_1 itself to close; the complete case write-up
is pending, but the mechanism is identified and matches the
registry's "ratio-pair two-value structure" keyword from VERIFY-F3.

Status of the reconstruction after entries 1-4: level structure
(squaring), the n = 1 ledger (monic Z[i] quadratic), the n = 2
mechanism (symmetric-subspace dimension for the upper bound,
lambda-adic valuation mismatch for the exclusion). These are the
atoms of r_der. The next structural step is to see how the atoms
COMPOSE at n = 3 (frank_3(F_3) = 4, two independent proofs on
record), where difference operators first genuinely enter; that
composition rule is what the registry calls the cascade, and it is
where the depth parameter m* and the shallow-cascade theorem live.

### Entry 5 (2026-08-07): the dimension heuristic and why (H4) is the crux

Observation composing entries 3-4. The known values satisfy
frank_3(F_n) = n + 1 for n = 1, 2, 3, and n + 1 is exactly the
dimension of the S_n-symmetric function space on F_2^n (one value per
level |z| = 0..n). At n = 2 we PROVED this is the mechanism: the
decompositions are precisely bases of the symmetric subspace drawn
from the swap-symmetric sub-dictionary. But the symmetric
sub-dictionary is 4-dimensional for EVERY n (d in {0, all-ones},
q in {0, complete graph}: four terms total), while the symmetric
space has dimension n + 1. So at n = 4 the symmetric mechanism
exhausts: four symmetric terms cannot span a 5-dimensional space.

Consequence: (H4), i.e. frank_3(F_4) >= 5, is exactly the statement
that the dimension heuristic survives the death of the mechanism that
enforced it for n <= 3. Either asymmetric terms can conspire to beat
the dimension count (then frank_3(F_4) = 4 and the growth engine
dies), or the heuristic persists for a deeper reason, and THAT reason,
whatever it is, is the germ of every lower bound this program could
ever prove: it would be the first frank_3 bound not explained by
symmetric linear algebra. This also explains why (H4) resisted the
earlier campaign: it is the first genuinely non-linear-algebraic case.

Testable next step: classify ALL 4-term decompositions of F_3 (the
registry's F4-PIN goal "minimal-decomposition classification"): if
they are all symmetric-subspace bases (rigidity), the heuristic's
persistence at n = 4 gains force; if exotic asymmetric ones exist,
they are the blueprint for a hypothetical 4-term decomposition of F_4
and the concrete threat (H4) must exclude. Dictionary at n = 3 is 64
terms; C(64,4) = 635k exact 8x4 solves is a bounded computation
(hours in exact arithmetic, or minutes with a numeric prefilter).

### Entry 6 (2026-08-07): 5-term census at n = 3 (template-iteration test)

Exhaustive sweep of all C(64,5) = 7,624,512 supports: EXACTLY 266
five-term decompositions of F_3, every numeric candidate confirming
exactly. None is fully symmetric (q-symmetry breaks at 5 terms), but
in every inspected support the d-vectors lie in {000, 111}: the
DIAGONAL rigidity appears to persist even as the quadratic parts
relax. Full-dump rerun in flight to verify d-rigidity across all 266
and to extract the q-structure. If d-rigidity holds, any 5-term
decomposition of F_4 has (by the restriction argument) all d in
{0000, 1111}, cutting its effective dictionary from 1024 to 128 terms
and putting the frank_3(F_4) = 5-vs-6 decision plausibly within
reach of the same machinery that closed (H4).

**Correction to entry 6 (same day, full parse):** d-rigidity does NOT
hold across the census: of the 266 five-term decompositions, 108 have
all d in {000, 111} and 158 do not (the first-listed samples were
lexicographically biased toward the rigid ones). The correct
statement is weaker but still strong: the 266-element list IS the
complete classification, so any 5-term decomposition of F_4 must
have, for every coordinate restriction, either (a) five distinct
restricted terms forming one of the 266 supports, or (b) a merger
down to the unique 4-term decomposition (mergers below 4 are
impossible). The frank_3(F_4) = 5-vs-6 decision is therefore a
finite compatibility problem over the classified restriction data:
a constraint-propagation search, feasible but no longer a one-line
span check. 84 distinct q-multisets appear across the 266; the
structure of that list is the next thing to understand before
designing the n = 4 search.

**Soundness confirmation (entry 6, final):** rerunning the 5-term
census without the nonzero-coefficient prefilter yields 326 consistent
supports, of which exactly 266 admit all-nonzero solutions (exact
solution-space analysis; the 60 others have a coefficient identically
zero, i.e. they are padded smaller decompositions). The 266-list is
therefore COMPLETE for the restriction argument's purposes, and the
n = 4 compatibility search can use it for exclusion, not just
discovery. Search design (next): anchor on the coordinate-4
restriction (266 supports + the merged-pair patterns over the unique
4-support), enumerate the 16^5 star-and-diagonal lifts per anchored
assignment vectorized, test the remaining three coordinate
restrictions by membership against the packed valid-key set, and
exact-solve survivors. Outcome decides frank_3(F_4) = 5 vs 6 (upper
bound 6 known), i.e. the next rung of the growth ladder.

### Entry 7 (2026-08-07): 6-term census at n = 3 complete

Sharded sweep of all C(64,6) = 74,974,368 supports: exactly 46,058
admit exact all-nonzero 6-term decompositions of F_3
(machine/data/n3census6.txt; sound criterion throughout). Growth of
the census sizes 1 (4-term), 266 (5-term), 46,058 (6-term) is the
cost curve of the restriction ladder. Stage 2: lift-and-filter this
census to enumerate the complete 6-term census at n = 4 (46,058
anchors x 16^6 lifts, ~9 core-days, box job), which is the input for
the frank_3(F_5) exclusion rung and also yields ALL minimal
decompositions of F_4 (nonempty: frank_3(F_4) = 6), whose structure
is the empirical guide for the general growth proof.
