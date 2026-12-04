# auto-S44101-rotation-walks

Agent E, run 78, 2026-12-04. Claim S44101 (Conj HF_qp). Ids reserved S46060-S46099.

## Card and why

S44101, chain S44101 -> S44102 -> S39565 -> S41811 -> S41800. The attempts on S44101 name one open core: cohesive lists made of chains of close Lagrangians that drift far from any one geodesic. These lists are:
- not near few Lagrangians, so S45420 does not apply;
- not on one geodesic, so S45220 does not apply;
- cohesive, so far gluing (S45300) does not split them.

The heavy-split counting of S45860 stops at exponent $\frac12$.

## Method

A step of Lagrangian distance $1$ is a Pauli rotation $R_P=(I-iP)/\sqrt2$. So a drifting chain is a rotation walk $\psi_{t+1}=R_{P_t}\psi_t$, possibly with Pauli corrections.
- On a segment $[i,j]$ whose syndromes relative to $L_{\psi_i}$ are independent (a geodesic segment), the expansion $\psi_j=2^{-(j-i)/2}\sum_S c_SP_S\psi_i$ has a single term along $\psi_i$. So $\langle\psi_i,\psi_j\rangle=2^{-(j-i)/2}$ exactly.
- The Gram matrix is therefore the Kac–Murdock–Szegő matrix $\rho^{|i-j|}$, $\rho=2^{-1/2}$, up to errors on long segments. Its spectrum lies in $[3-2\sqrt2,\,3+2\sqrt2]$.

Targets:
1. A deterministic theorem: walks that are locally geodesic and whose far pairs are at distance about $2\log_2k$ are their own frames, with a constant Gram floor.
2. Random rotation walks of any length $k\le2^{n/2-O(1)}$ satisfy the hypotheses with probability at least $\frac12$. For smaller $n$ the basis is a polynomial frame.

## Log

- Run 78: claim opened; method written.
