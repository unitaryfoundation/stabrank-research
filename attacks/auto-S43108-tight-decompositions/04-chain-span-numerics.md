# Psi_2 on spans of the compressed chain (run 137; numerics)

Script: `chain_psi2.py` in this directory, run through `scripts/run_capped.py --gib 2`.
- It computes $\Psi_2$ exactly by a Walsh–Hadamard transform over every shift.
- Sanity checks are asserted in the script: a stabilizer state gives $1$, and $T^{\otimes n}$ gives $(3/4)^n$.
- It minimizes over unit vectors of the span of the [[S40641]] list $(1,B_1,\dots,B_L)$, with random linear forms $\ell_j$, by L-BFGS from random starts. That gives an upper bound on the true minimum, not a certified one.

| $n$ | $L$ | $s$ | $\lambda_{\min}(G)$ | min $\Psi_2$ found | $\log_2(1/\Psi_2)/\log_2s$ | $s^{-5}$ |
|---|---|---|---|---|---|---|
| 6 | 3 | 4 | $6.5\cdot10^{-2}$ | $0.2222$ | $1.085$ | $9.8\cdot10^{-4}$ |
| 10 | 7 | 8 | $3.9\cdot10^{-3}$ | $0.03574$ | $1.602$ | $3.1\cdot10^{-5}$ |

The restarts agree to three digits (six restarts at $n=10$, range $0.0357$ to $0.0369$).

**Reading.**
- The list that drives the barrier [[S41402]](2) has exponentially small $\lambda_{\min}$. Its near-null combination is a single phase, $1-\beta\sum_k\alpha^{k-1}B_k=\alpha^L\psi_L$, which has $\Psi_2=1$.
- The worst vectors of its span sit at degree about $1.6$, far below the degree $3.4$ of the rank-two tensor powers ([[S41480]]), let alone $5$.
- So the barrier list is hard for vector-blind *recursions*, not for $\Psi_2$. Any proof must see why ill-conditioning in a decomposition does not lower $\Psi_2$. Here the cause is that the null direction is itself a stabilizer state.

**A vector-aware principle this suggests (not proved).** If a decomposition is ill-conditioned because a short combination of its terms is close to a stabilizer state $\sigma$, rewrite $f$ using $\sigma$. This lowers the rank or improves conditioning.
- This is the exchange step that stalled on [[S43106]]: "stabilizer states inside a span can all be poor witnesses" ([[S46340]]).
- For $\Psi_2$ only the *code* containing the near-null combination matters, not a single witness. The coset splitting of S41400(3) can use that code directly.

Plan for run 138: state this as a lemma.
- Let $\sum_{i\in S}c_is_i=\epsilon\sigma$ with $\|c_S\|=1$ and $\epsilon$ small.
- Then $f$ has a decomposition of length $k-1$ up to an error of norm $\epsilon\|c\|_\infty^{-1}$.
- The Lipschitz bound [[S42222]] for $\Psi_2$ then passes the induction across the error.

Check first whether that loses more than the $k^{-C}$ slack. If it does, close at run 139.
