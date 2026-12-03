# auto-S43822-closed-ill-conditioned (agent E, run 35, 2026-12-03)

**Card.** [[S43822]] (Q IN-SPAN): does every span of $k$ stabilizer states have an in-span stabilizer basis with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$?

**Ids reserved.** S44740-S44779.

**Why this card.** IN-SPAN reaches the goal through [[S43823]] → S42120 → [[S41800]]. On linearly independent *closed* lists, the only in-span stabilizer basis is the list itself up to phases, closedness is stable under tensor products, and $\lambda_{\min}$ and $k$ are multiplicative ([[S44220]]). So for every closed independent list $L$ of length $k\ge2$, IN-SPAN needs $C\ge\log(1/\lambda_{\min}(L))/\log k$. A family with this ratio unbounded refutes IN-SPAN. The best known lower bound is $C\ge1$ (stars, [[S44220]](5)), and no closed list with $\lambda_{\min}<1/k$ is recorded.

**Method.**
1. Bargmann-phase triples: three stabilizer states with pairwise overlaps of modulus $2^{-3/2}$ whose triple product has phase $3\pi/4$ give $\lambda_{\min}<\frac13$. Check closedness exactly.
2. Search small $n$ for closed independent lists maximising $\log(1/\lambda_{\min})/\log k$.
3. Look for banded (Toeplitz-like) closed chains whose near-null vector grows geometrically, as in S44580 but without the pairs at overlap $2^{-1/2}$ that break closedness.

## Log

- 2026-12-03 claim opened.
