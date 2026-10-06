# What the paper's Figure 2 (row n = 9) and Table 1 should now say

Not applied to the paper. Source: the verified witnesses in this directory
(SEARCH_LOG_d9.md has the search record).

Figure 2 (`figures/pascal.pdf`, caption at `fig:pascal`), row n = 9: the
cells currently drawn as "lower bound only" (>= 5) become ranges, read
left to right with the reflection chi(D(9,k)) = chi(D(9,9-k)):

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| chi(D(9,k)) | 1 | 5 | 5..8 | 5..8 | 5..6 | 5..6 | 5..8 | 5..8 | 5 | 1 |

The caption sentence "and the row n = 9 shows the lower bounds that
Corollary (pascal) propagates from Theorem (d72), where no upper bound is
recorded" becomes: the row n = 9 shows the ranges [5, 8], [5, 8], [5, 6]
at k = 2, 3, 4 (reflected at k = 7, 6, 5), the lower bounds propagated
from Theorem (d72) and the upper bounds explicit witnesses (Appendix,
exact-values section). The heavy outline (strictness of the Pascal
inequality) cannot be decided in this row: at (9,2) the cells above are
(8,1) = 4 and (8,2) in {5, 6}, so chi(D(9,2)) in [5, 8] is not known to
exceed both; the same at (9,3) and (9,4). Leave the row without outlines
or mark it "undecided" in the legend.

If a row n = 10 is added: 1, 5, [5, 9], [5, 8], [5, 11], [5, 6], [5, 11],
[5, 8], [5, 9], 5, 1.

Table 1 (`tab:values`), presently n <= 8. If the table is extended, add
the rows (columns: n, k, chi, lower bound, upper bound (witness), witness
checked, status):

| 9 | 2 | 5 to 8 | Corollary (propagate) (exclusion) | search witness, eight terms | machine | open |
| 9 | 3 | 5 to 8 | Corollary (propagate) (exclusion) | search witness, eight terms | machine | open |
| 9 | 4 | 5 or 6 | Corollary (propagate) (exclusion) | parity identity (eq. d94): (u_{9,0} + v_{9,0})/2 minus a four-term decomposition of |0^9> + delta_{9,8} | machine | open |

and, if n = 10 is included,

| 10 | 2 | 5 to 9 | slice of D(9,2) | search witness, nine terms | machine | open |
| 10 | 3 | 5 to 8 | slice of D(9,3) | search witness, eight terms | machine | open |
| 10 | 4 | 5 to 11 | slice of D(9,4) | parity identity plus the X-images of the nine D(10,2) terms | machine | open |
| 10 | 5 | 5 or 6 | slice of D(9,4) | parity identity (u_{10,1} - i v_{10,1})/2 minus a four-term decomposition of delta_{10,1} + delta_{10,9} | machine | open |

Theorem (table) and Corollary (propagate) currently state only
chi(D(9,4)) >= 5 for n = 9; the statement would become "5 <= chi(D(9,4))
<= 6" with the (9,4) identity in the appendix, and the (9,2), (9,3) ranges
if the search witnesses are to appear in the paper (they are
machine-checked decompositions without a closed form; "witness checked:
machine" covers them, as for the annealing witness of D(8,2)). Two facts
worth a sentence where the W theorem is discussed: delta_{9,1} + |1^9>
has rank 4 while chi(W_9) = 5, and delta_{10,1} + delta_{10,9} has rank 4
while chi(W_10) = 5 (adding points to a W state lowers its rank).

Open after this campaign: whether chi(D(9,4)) = 5 (which would force
chi(D(7,2)) = chi(D(8,3)) = 5 by slicing); the searches at rank 5 found a
discrete residual floor, as at (8,2) rank 5.

The "witness checked" column: the records are checked by the exact
verifier (canonical form, exact sum), not by Lean; if a Lean line is
wanted the terms are in the records in the board's parametrization.
