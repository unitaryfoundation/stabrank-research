# auto-S43742-few-lagrangians (agent E, run 36, 2026-12-03)

**Card.** [[S43742]] (Conj HF): every span of $t$ stabilizer states lies in the span of at most $At^C$ unit stabilizer states with Gram $\lambda_{\min}\ge1/(At^C)$.

**Ids reserved.** S44860-S44899.

**Why this card.** HF reaches the goal through S43743 → S42120 → [[S41800]]; its quasi-polynomial form [[S44101]] reaches it through [[S44102]] → [[S39565]]. Known cases are all block-product: product lists ([[S44100]], quasi-polynomial), bounded block entanglement ([[S44180]]), and independent letters ([[S44460]], S44820 in PR 151). This round treats a class that is not block-product: lists whose states have at most $L$ distinct stabilizer groups modulo phases.

**Method.** Each class of states sharing a Lagrangian is part of an orthonormal stabilizer basis. Two classes at Lagrangian distance $D$ ([[S44620]]) have cross Gram entries $0$ or $2^{-D/2}$, so they are nearly orthogonal once $2^D\gg k^2$, which is an uncertainty principle. When two classes are close, merge them: replace both by the full basis of the first class on every sector of their common stabilizer group that they touch. This costs a factor $2^D<4L^2K^2$. At most $L-1$ merges are needed, and at the end block Gershgorin gives $\lambda_{\min}>3/4$.

**Expected result.** Polynomial HF for $L$-Lagrangian lists: frame size at most $(2L)^{3^{L-1}-1}k^{3^{L-1}}$ and Gram floor $3/4$, uniformly in $n$.

## Log

- 2026-12-03 claim opened.
