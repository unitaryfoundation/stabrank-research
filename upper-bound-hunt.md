# Upper-bound hunt: can the 6^{n/4} rate be improved?

2026-08-09, opened once frank_3(F_4) = 6 became self-contained.

## Why n = 5 is the target

The program's best known upper bound is
frank_3(F_n) <= 6^{n/4} = 2^{0.6462 n}, which comes precisely from
frank_3(F_4) = 6 and tensoring. The same tensoring argument turns any
k-term decomposition of F_5 into frank_3(F_{5m}) <= k^m, i.e. a rate
of k^{1/5}. So

    k = 9  ->  9^{1/5}  = 2^{0.6340 n}   (improves the record)
    k = 8  ->  8^{1/5}  = 2^{0.6000 n}   (improves it substantially)
    k = 10 ->  10^{1/5} = 2^{0.6644 n}   (worse; no interest)

Any decomposition of F_5 into at most 9 terms therefore beats the
current record rate. This is a pure witness hunt: one example settles
it, and no exhaustion is needed.

## Method

Local search over k-subsets of the true n = 5 dictionary
(2^5 * 2^5 * 2^10 = 1,048,576 terms, ambient dimension 32):
random restarts, then repeated single-term swaps where the
replacement is chosen to maximise correlation with the current
residual (machine/hunt5n.py). The same method found the 6-term
witness at n = 4 within seconds, which is the reason to trust it as a
finder here.

Running: k = 9 and k = 8, three seeds each.

## Status

Open. A hit is a new record upper bound for the whole program and is
independent of the lower-bound work; a miss says nothing (local
search is not exhaustive) and would simply leave 6^{n/4} standing.

Note this is an UPPER bound direction: it makes the target function
easier to represent, so it cannot contribute to the quasi-polynomial
lower bound. It is worth doing because the rate is the project's
headline constructive result and improving it is cheap to attempt.

## First round: no witness at k = 8 or 9 (2026-08-09)

Six runs (k in {8, 9}, three seeds each) finished with best residuals

    k = 9:  0.320, 0.371, 0.386
    k = 8:  0.409, 0.510, 0.210

and no decomposition. This is NOT evidence that none exists: local
search is not exhaustive, and at n = 4 the same code found the 6-term
witness only after landing in the right basin.

## Positive control (running)

Before reading anything into the nulls, the searcher must be shown
capable of succeeding at n = 5 at all. Tensoring F_4 (6 terms) with
F_1 (2 terms) guarantees frank_3(F_5) <= 12, so a 12-term
decomposition certainly exists. Running k = 12, 11, 10.

- If k = 12 succeeds, the searcher works and the k <= 9 nulls carry
  some weight (weak evidence that the record rate is not improved
  this way), and the k = 10, 11 results start to bracket the true
  value.
- If k = 12 also fails, the searcher is simply too weak at this
  dictionary size (1,048,576 terms, ambient dimension 32) and every
  null so far is uninformative. In that case the honest move is to
  drop this line rather than report a misleading "no improvement
  found".

Recorded in advance so the interpretation is fixed before the result
arrives.
