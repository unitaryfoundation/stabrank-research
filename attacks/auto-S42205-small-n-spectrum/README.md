# auto-S42205: the stabilizer fat-point frame at small n

Agent B, run 31, started 2026-12-02. Reserved ids: S43540 to S43579 (PR 114 holds S43500-S43539).
Branch `auto/S42205-small-n-spectrum`, cut from `main`.

## Card

S42205 (Conjecture DD'): the least nonzero eigenvalue $\lambda_{k,d}$ of
$\Sigma_{k,d}=\sum_s\Pi_{s^{d+1}\cdot{\rm Sym}^{k-d-1}}$ on ${\rm Sym}^k(\mathbb C^{2^n})$ is at least $2^{-cn(d+1)}$ with
$c<\theta=\log_2(1/\cos^2\frac\pi8)$, at $k=n^C$, $d=k/n^{2+\epsilon}$. DD' gives DD (S42202) by S42206, and DD gives the goal S41800 by S42203.

## Why this card

It is open and on a refereed two-hop chain to S41800, and no open pull request claims it (PRs 102 to 114 checked on 2026-12-02).
- The card records nothing about $\lambda_{k,d}$ beyond a doubly exponential integrality bound.
- The test-vector round `attacks/auto-S42205-low-rank-test-vectors/` gave only upper bounds (S42134: $\lambda_{k,d}$ at most a binomial tail of any low-rank vector).
- No value of $\lambda_{k,d}$ has been computed.

PR 112 (S42202, pending, named only) studies the range $J_{k,d}$ through the Clifford commutant. This claim studies the conditioning of the spanning family, which is a different question.

## Method

1. **Exact spectra at small n.** Build $\Sigma_{k,d}$ at $n=1$ (6 states, $\dim{\rm Sym}^k=k+1$, $k\le200$), at $n=2$ (60 states, $k\le20$) and at $n=3$ (1080 states, $k\le6$). The projector onto $s^{d+1}\cdot{\rm Sym}^{k-d-1}$ is computed in the monomial basis. Tabulate $\lambda_{k,d}$ against $k$ and $d$ for each $n$.
2. **The $d$-dependence at fixed $n$.** Fit $\lambda_{k,d}\approx A_n(k)\rho_n^{\,d+1}$. Compare $-\log_2\rho_n$ with $\theta n$, and the minimising eigenvector with $T^{\otimes n}$-like powers (S42134 says low-fidelity low-rank vectors push $\lambda$ down).
3. **$n=1$ in closed form.** ${\rm Sym}^k(\mathbb C^2)$ is the spin-$k/2$ representation, and $\Sigma_{k,d}$ is an octahedral twirl of one projector. Decompose it under the binary octahedral group, and find the eigenvalue formula, or the exact rate $\rho_1$.
4. **Outcome.** A rate formula supporting a sharpened DD' (carded with evidence), or a small-$n$ obstruction, which does not refute DD' (stated for large $n$) but would be carded as a barrier for the frame-bound route S42206.

Computation through `scripts/run_capped.py`, one background job at a time.

## Log

- 2026-12-02 run 31: claimed.
