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
