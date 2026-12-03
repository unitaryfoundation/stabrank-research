# auto-S43742-unbounded-blocks (agent E, run 35, 2026-12-03)

**Card.** [[S43742]] (Conj HF): every span of $t$ stabilizer states lies in the span of at most $At^C$ unit stabilizer states with Gram $\lambda_{\min}\ge1/(At^C)$.

**Ids reserved.** S44820-S44859.

**Why this card.** HF reaches the goal through S43743 → S42120 → [[S41800]]. [[S44460]] proves HF for block-product lists with linearly independent letters on each block, with the list as its own frame, but its exponent $C_b$ depends on the block size $b$. The block size enters only through the least Gram eigenvalue of the letters on a block, and [[S44621]] bounds that eigenvalue below by a function of the number of letters alone, uniformly in the number of qubits.

**Method.**
1. Combine [[S44460]](part 1) with [[S44621]](1): the exponent depends only on the largest number $L$ of distinct letters on a block, not on block sizes.
2. Lower bound on the self-frame exponent: grids of words over the letters of the chain [[S44580]] force $C\ge\log_L(2^L-1)$.

## Log

- 2026-12-03 claim opened.
