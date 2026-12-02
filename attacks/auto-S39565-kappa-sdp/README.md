# auto-S39565: the span robustness at small n, computed

Agent B, run 32, started 2026-12-02. Reserved ids: S43660 to S43699 (PR 118 holds S43620-S43659).
Branch `auto/S39565-kappa-sdp`, cut from `main`.

## Card

S39565 (EXT$_\gamma$): $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for some $\gamma<\frac12$. It gives the goal S41800 through the refereed S41811.

## Why this card

It is a high-priority live card that no open pull request claims (PRs 102 to 118 checked on 2026-12-02).
- All recorded attempts on it are upper-bound recursions, which stop at $\gamma=\frac12$.
- Pull request 113 (pending, named only, not built on) reduces it to a splitting question, SPLIT (S43460), through the span robustness $\kappa(V)=\tau^{\rm stab}_{\rm sdp}(V)$ of S40642.
- Neither $\kappa$ nor $\mathcal S_{\rm opt}$ has been computed beyond rank 2.

## Method

$\kappa(V)=\min\{\sum_t\lambda_t:\lambda\ge0,\ \sum_t\lambda_t|t\rangle\langle t|\succeq P_V\}$, over all $n$-qubit stabilizer states $t$. This is a small SDP for $n\le4$: 1080 states at $n=3$, 36720 at $n=4$, with a $2^n\times2^n$ PSD constraint. By S40642(2), $\xi_V\le\kappa(V)\le k\,\xi_V$.

1. Compute $\kappa$ for spans of $k\le8$ stabilizer states at $n\le4$, using random, structured (Clifford orbits, near-dependency chains, tensor products) and locally optimised spans.
2. Estimate $\mathcal K(k,n)=\max\kappa$ and its growth in $k$, and compare it with $k^{1.263}$ (S42214) and with $2^{\sqrt k}$.
3. Read the optimal dual $Y$ (a witness with $\langle t|Y|t\rangle\le1$) and the primal support for the maximisers. Check SPLIT on them (pending S43460, named only): is there a balanced split at a non-tiny angle?
4. Card the computed values if they are certified (dual and primal feasible, rational rounding), and any span family whose $\kappa$ grows faster than the known seeds.

Computation through `scripts/run_capped.py`, one background job at a time.

## Log

- 2026-12-02 run 32: claimed.
- 2026-12-02 run 33: `kappa_sdp.py` written; it solves the SDP with Clarabel through a real embedding.
  - Validation: 60 stabilizer states at $n=2$ and 1080 at $n=3$.
  - At $n=3$, $k=2$, local search finds $\kappa=2.4=\frac{12}5$, the S42214 seed span $\{|000\rangle,|{+}{+}{+}\rangle\}$. So $\kappa=\xi_V$ there.
  - Background job: $n=3$, $k=3..6$, 600 proposals each.
