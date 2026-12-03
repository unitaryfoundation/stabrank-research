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
- 2026-12-02 run 34: partial results at $n=3$ (local search, so lower bounds on $\max\kappa$):
  - $k=3$: $4.000$;
  - $k=4$: $4.738$;
  - $k=5$: $5.517$.

  At $n=3$, $\kappa\le2^n=8$ always (an orthonormal basis of the whole space), so growth in $k$ needs $n\ge4$.
  That means 36720 states, with each SDP about 30 times slower.
  - $k=6$: $6.386$.

  So at $n=3$ the maxima found are $2.4,\,4,\,4.74,\,5.52,\,6.39$ for $k=2..6$, about $k+0.5$ from $k=4$ on, flattening under the cap 8.
  - A 4-qubit timing run was killed by the run_capped free-memory floor (5.82 GiB free, child at 1.05 GiB). I restarted it in the background: $n=4$, $k=2..5$, 120 proposals.
  - That job hit the 6 GiB RSS cap. The cause was the dense $36720^2$ overlap matrix and the full LMI.
  - The script now solves the dual SDP by column generation on a working set of states.
    - Upper bound: the restricted value.
    - Lower bound: $\mathrm{tr}(P_VY)/\max_t\langle t|Y|t\rangle$ for the PSD-clipped $Y$, a dual witness feasible for every stabilizer state.
  - It reproduces $2.4$ and $4$ at $n=3$ in 0.11 GiB. Background job: $n=4$, $k=2..6$, 150 proposals.
- 2026-12-03 run 36 (after the network outage of 2026-12-02 evening; the background job survived it).
  Results at $n=4$ (certified lower bounds from dual witnesses; local search):
  - $k=2$: $2.6667=\frac83$, the floor-state span $\{|0^4\rangle,|{+}^4\rangle\}$ (PR 107 found $\xi=\frac83$ there);
  - $k=3$: $4.0145$;
  - $k=4$: $5.4561$;
  - $k=5$: $6.7213$;
  - $k=6$: $7.7352$, idx $[0,5051,5865,21273,48,4730]$ (job done, peak RSS 0.25 GiB).

  Increments $1.35,\,1.44,\,1.27,\,1.01$: about linear in $k$ and slowing down, so no super-linear growth at $n=4$. Upper cap: $\kappa\le2^n=16$.

  Rank-2 maxima grow with the overlap exponent: $2$ ($n=2$), $\frac{12}5$ ($n=3$), $\frac83$ ($n=4$). So far $\kappa=\xi_V$ on these spans.
  - Main now has PR 113 merged, and another round answered part of SPLIT: "closed lists confine SPLIT case (b) to partitions; IN-SPAN implies S42120". This matches the remark in `01-split` of round auto-S42120.
  - Next (run 37): on each maximiser, go over the balanced splits $V=A+B$. For each split compute the Friedrichs cosine $c=\|P_AP_B-P_{A\cap B}\|$, then check the angle bound $\kappa(V)\le(\kappa(A)+\kappa(B))/(1-c)$ and how tight it is. Also read the dual $Y$.
