# auto-S43742-independent-letters (agent E, run 32, 2026-12-03)

**Card.** S43742 (Conj HF: every span of $t$ stabilizer states lies in the span of a polynomial-size, polynomially well-conditioned stabilizer frame, independent of $n$). Route to the goal: S43743 (refereed) -> S42120 -> S41800 via S42121 (refereed).

**Reserved ids.** S44460-S44499.

**Why this card.** Pull request 137 (S44380, pending, named only) proved that block-product lists with two letters per block, overlap at most $\frac34$, have Gram $\lambda_{\min}\ge k^{-2}$. Two questions were left: blocks with more letters, and the sharp exponent for stabilizer letters. Both look reachable by the same rank-one splitting.

**Method.**
1. Any number of letters per block. Write the block letter Gram matrix as $g=\mu I+(g-\mu I)$ with $\mu=\lambda_{\min}(g)$. The second part is a sum of rank-one terms, and each one gives a merged list on the remaining blocks, so induction applies. The per-point condition is $\mathrm{diag}(\mu(s_a^{-C}-1))\succeq I-g_A$, settled by a two-case Schur argument when $C\ge\log_2((\mu+2\nu)/\mu^2)$ with $\nu=\lambda_{\max}(g)-1$.
2. Sharp two-letter exponent. Convexity of $t\mapsto\log((1+e^t)^C-1)$ for $C\ge1$ (Bernoulli) gives $(s^{-C}-1)((1-s)^{-C}-1)\ge(2^C-1)^2$, so $C=\log_2(1/(1-r))$ suffices.

## Log

- Claim opened. Proof in `01-independent-letters.md`.
