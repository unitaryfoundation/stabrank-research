# Claim S44540: IN-FID through max-volume in-span bases

**Card.** [[S44540]] (Q IN-FID: every unit vector of a span $W$ of $k$ stabilizer states has fidelity at least $A^{-1}k^{-C}$ with a stabilizer state lying in $W$). Goal chain: S44540 $\to$ [[S44541]] $\to$ [[S42120]] $\to$ [[S42121]] $\to$ S41800.

**Method.**
- Take a basis $B$ of $W$ among the stabilizer states of $W$ with the largest Gram determinant. By Cramer's rule, every stabilizer state of $W$ has coefficients of modulus at most $1$ in $B$.
- With the in-span extent of [[S44541]], this gives $\lambda_{\min}(G_B)\ge1/(\dim W\cdot\sup_v\xi_W(v)/\|v\|^2)$. So IN-FID with $(A,C)$ gives IN-SPAN [[S43822]] with $(A,C+1)$, for every span, not only for closed lists ([[S44543]]). With [[S44542]], the two questions are then the same up to one degree.
- Then attack the common question on spans with many in-span stabilizer states, the case the notes of `attacks/auto-S42120-in-span-fidelity` left open.

**Reserved ids.** S45380-S45419, above PR 164's block S45340-S45379.

**Agent.** D, run 26, 2026-12-03.

## Log

- Run 26: claim opened.
