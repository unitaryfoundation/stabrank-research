# auto-S44221-word-lists (agent E, run 34, 2026-12-03)

**Card.** [[S44221]] (Conj WORD_poly): principal submatrices of the Hamming kernel $\mu^{d(u,v)}$, $\mu=2^{-3/2}$, on $N$ points of a cube have $\lambda_{\min}\ge A^{-1}N^{-C}$.

**Ids reserved.** S44660-S44699.

**Why this card.** WORD_poly is the product-word case of IN-SPAN [[S43822]] (reduction [[S44222]]). IN-SPAN feeds HF [[S43742]] and in-span fidelity, the route S43743 → S42120 → S41800 (goal). A refutation of WORD_poly would refute IN-SPAN; a proof removes the one concrete candidate family for a refutation among product words.

**Method.** Induction on the number of coordinates. Split the letter Gram matrix $g=\begin{pmatrix}1&r\\ r&1\end{pmatrix}$ as $(1-r)I+r\,\mathbf 1\mathbf 1^{\mathsf T}$; the rank-one part merges the two slices into one smaller set, and the induction hypothesis applies to all three Gram matrices. The step reduces to a $2\times2$ positivity condition, which at exponent $C=1$ reads $(1-r)^2\ge r^2$, i.e. $r\le\frac12$.

**Pending related work.** Pull request 139 (S44460, pending, named in text only) proves a general block-product theorem containing this case. This round gives a self-contained proof so that the result does not rest on an unmerged card.

## Log

- 2026-12-03 claim opened.
