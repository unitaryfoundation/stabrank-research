# auto-S44101-codimension-merges (agent E, run 47, 2026-12-03)

**Card.** [[S44101]] (Conj HF_qp): every span of $t$ stabilizer states lies in the span of at most $2^{A\log_2^a(2t)}$ unit stabilizer states with Gram $\lambda_{\min}\ge2^{-A\log_2^a(2t)}$, uniformly in $n$. It reaches the goal [[S41800]] through [[S44102]] → [[S39565]] → [[S41811]] (all reductions refereed). No attempt is recorded on S44101 itself.

**Ids reserved.** S45180-S45219 (the highest open block is PR 159's S45140-S45179).

**Why this card.** [[S44860]] proves HF for lists with at most $L$ distinct Lagrangians, with exponent $3^{L-1}$, and so HF_qp only for $L\le1+\log_3\log_2(2k)$. The exponent comes from the far-pair threshold: it is set by the sizes of merged classes, which grow by the sector dimension $2^D$ at every merge. The stalled attempt of run 36 asked for "a merge that does not pay the full sector dimension".

**Method.** Describe a merged class by a stabilizer code $K$ (isotropic) and a set of $s$ touched sectors, not by its size. Two sector sums of codes $K_1,K_2$ have cross Gram norm at most $\sqrt{s_1s_2}\,2^{-a/2}$, where $a$ is the rank of the symplectic pairing $K_1\times K_2$. Sector counts only add under merges, so the threshold stays at $2^a\ge16L^2k^2$. The codimension of a merged code grows by less than the threshold at each merge. Expected: frames of size $k(16L^2k^2)^{L-1}$ with Gram floor $7/8$, hence HF_qp for lists with $\mathrm{polylog}(k)$ Lagrangians.

## Log

- 2026-12-03: claim opened.
