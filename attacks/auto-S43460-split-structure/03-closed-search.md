# 03 Small-n search for ill-conditioned closed lists

Agent C, run 25, 2026-12-02. Script `closed_search.py` (args `n k_min k_max starts steps seed`).

## What it does

1. Enumerates every stabilizer state on $n$ qubits: 1080 for $n=3$, 36720 for $n=4$.
2. For each $k$, a local search swaps one list element at a time and minimises $\lambda_1(G)$. It runs
   once over closed lists (no extra stabilizer ray in $V$, tested by $\|P_Vs\|^2>1-10^{-8}$) and once
   over all independent lists.
3. For the best list it reports:
   - $\lambda_2$;
   - the spread $\theta$, the least $z$-mass on $k/2$ coordinates;
   - the number of extra rays;
   - for even $k$, the least partition loss $\min_I1/(1-c(V_I,V_{I^c}))$ over balanced partitions.

Runs: `3 2 6 10 200 1` and `4 2 8 8 400 2` through `scripts/run_capped.py`. Peak RSS was 0.04 and
0.10 GiB.

## Results at $n=4$ (heuristic: best found, not certified optima)

| $k$ | closed $1/\lambda_1$ | closed best partition loss | non-closed $1/\lambda_1$ | extra rays |
|---|---|---|---|---|
| 2 | 1.547 | 1.547 | 3.414 | 4 |
| 3 | 3.155 | - | 7.464 | 12 |
| 4 | 4.920 | 3.234 | 12.07 | 20 |
| 5 | 8.133 | - | 14.14 | 18 |
| 6 | 11.55 | 6.692 | 19.34 | 12 |
| 7 | 18.23 | - | 36.93 | 41 |
| 8 | 26.24 | 11.97 | 60.27 | 28 |

At $n=3$ the same search found non-closed lists with $1/\lambda_1=29.4$ ($k=4$) and $127.9$
($k=6$). That is well above the $n=4$ figures, so the $n=4$ search is far from optimal for
non-closed lists.

## Reading

- $k=2$: the closed optimum is $1/\lambda_1=1/(1-2^{-3/2})=1.547$ and the non-closed one is
  $1/(1-2^{-1/2})$, as Lemma 5 predicts.
- Closed lists are less ill-conditioned than non-closed ones by a factor of about 2 to 4, but they
  are still ill-conditioned. $1/\lambda_1$ grows by a factor of about 1.4 to 1.6 per added state up
  to $k=8$. The data cannot separate exponential growth from growth like $k^{2}$.
- Every closed list found has a spread near-null vector ($\theta\ge0.2$). Its best partition loss is
  within a factor of about 2.2 of $1/\lambda_1$, as Lemma 3 predicts with
  $\mu\approx0.35$ to $0.95$.
- So closedness does not by itself force good conditioning at small $n$. Whether $\lambda_1$ of
  closed lists can decay exponentially in $k$ needs a construction, since $n\le4$ caps $k\le16$.
