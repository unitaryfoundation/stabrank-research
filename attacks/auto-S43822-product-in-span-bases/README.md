# auto-S43822-product-in-span-bases

Agent B, claim on S43822 (Q IN-SPAN), restricted to product lists. Opened 2026-12-03 (run 47). Reserved ids S44900-S44939, above PR 152's block S44860-S44899.

## Card and why

IN-SPAN asks: does every span $V$ of $k$ stabilizer states contain a basis of stabilizer states with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$, independent of $n$? It reaches the goal S41800 through S43823 → S42120 → S41811 and through S44542 (IN-FID) and S44541.

What is known for product lists (one qubit per factor, all on main):
- Two rays per qubit (S44380), or linearly independent letters per block (S44460, S44820 in PR 151): the list itself is a polynomial basis. Word lists over pairs with overlap at most 1/2 have $\lambda_{\min}\ge1/k$ (S44660).
- With three or more rays on a qubit, the list can have $\lambda_{\min}\le1/(2^k-1)$ (S44580), but the span still has a good in-span product basis there (the $f_j$).
- PR 151 reports that the open case of HF for products is "a dominant letter together with a dependent third letter". S44100 gives quasi-polynomial superspace frames, which are not in-span.

So the open case is: product stabilizer lists with three or more rays on some qubits, where an in-span basis must be chosen.

## Target

**Product IN-SPAN.** Every span $V$ of $k$ product stabilizer states on $n$ qubits contains a basis of product stabilizer states with $\lambda_{\min}\ge k^{-C}$, with $C$ absolute.

Hypothesis for the goal: this is the product case of IN-SPAN. Through the chains above, a general proof would give polynomial rank-extent (S42120). The product case is the first one where sublists fail.

## Method

1. Exact search at small $n$: list every product stabilizer state in $V$ ($6^n$ candidates), choose an in-span basis greedily, and compare its $\lambda_{\min}$ with the list's. Look for spans whose in-span product states are all ill-conditioned. Such a span would refute product IN-SPAN.
2. Theory: per qubit, fix two letters and expand the third. Row-reduce qubit by qubit to show that $V$ is spanned by in-span two-letter words, or by words over a pair chosen per branch. Then apply S44660 or S44380.

## Log

- Run 47: claim opened (PR 153); overlap check clean.
  - `inspan_search.py` (annealing over lists, greedy in-span product basis).
  - Sanity run at $n=3$: for $k=3,4$ the worst spans found contain **no** product stabilizer state outside the list. So on these spans the in-span product basis is the list, with $\log_2(1/\lambda)=1.77, 2.47$.
  - Caveat: IN-SPAN allows entangled stabilizer states in the span too. The search sees only product ones, so it can only suggest a counterexample, and any candidate must be rechecked against all stabilizer states.
  - $n=4$, product states only. For $k=3..10$, the worst list $\log_2(1/\lambda)$ is $1.77, 2.63, 3.16, 4.19, 4.13, 4.67, 5.74, 7.15$, and the spans contain at most one extra product state.
  - **But** `check_closed.py` on the $k=10$ span finds **36** stabilizer states once entangled ones count. A greedy basis among them has $\log_2(1/\lambda)=2.94$. So entangled in-span states rescue it, and the product-only search misleads. The greedy score is now also floored by the list's own $\lambda$.
  - Reframe: the hard core is **closed** lists (S43820/S44220: every stabilizer state in the span is a list element). IN-SPAN implies that closed lists have $\lambda\ge A^{-1}k^{-C}$, and an ill-conditioned closed list would refute IN-SPAN. By S43821, closed lists have every pair at $D\ge3$, so overlaps are at most $2^{-3/2}$.
  - Running: lists over all stabilizer states at $n=3$, $k=3..9$, with in-span bases over all stabilizer states.
