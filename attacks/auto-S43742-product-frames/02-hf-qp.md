# 02 HF_qp: quasi-polynomial frames, and the reduction to EXT_gamma (S44101, S44102)

## Conjecture HF_qp (S44101)

There are constants $A\ge1$ and $a\ge1$ with the following property. For every $n\ge1$ and every list
of $t\ge1$ stabilizer states $s_1,\dots,s_t$ on $n$ qubits, there is a list $U$ of unit stabilizer states on
$n$ qubits such that
- $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$,
- $|U|\le2^{A\log_2^a(2t)}$, and
- $\lambda_{\min}(G(U))\ge2^{-A\log_2^a(2t)}$.

HF ([[S43742]]) implies HF_qp with $a=1$: $At^C\le2^{(\log_2A+C)\log_2(2t)}$, and the same holds for $1/\lambda_{\min}$.
[[S44100]] proves HF_qp with $a=2$ for lists of block-product stabilizer states with blocks of
bounded size, uniformly in $n$.

## Reduction (S44102): HF_qp implies EXT_gamma ([[S39565]])

**Claim.** If HF_qp holds with constants $A$ and $a$, then
$\log_2\mathcal S_{\rm opt}(k)\le2A\log_2^a(2k)$ for every $k\ge1$. Hence, for every
$\gamma\in(0,\frac12)$, there is $C_\gamma$ with $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$, and S39565 holds.

**Proof.** Let $v\neq0$ with $\chi(v)\le k$. Then $v=\sum_{i\le t}c_is_i$ with $t\le k$ stabilizer states $s_i$.
HF_qp applied to $s_1,\dots,s_t$ gives $U$ with $v\in\mathrm{span}\,U$. Write $v=\sum_{u\in U}b_uu$.
- Since $\lambda_{\min}(G(U))>0$, $U$ is linearly independent, and $\|v\|^2=b^*G(U)b\ge\lambda_{\min}\|b\|_2^2$.
- Every $u$ is a unit stabilizer state, so by the definition of extent in [[S2301]], $\xi(v)\le\|b\|_1^2$.
- By Cauchy-Schwarz, $\|b\|_1^2\le|U|\,\|b\|_2^2$.

Therefore $\xi(v)\le|U|\lambda_{\min}^{-1}\|v\|^2\le2^{2A\log_2^a(2t)}\|v\|^2\le2^{2A\log_2^a(2k)}\|v\|^2$, because $t\le k$.
Taking the supremum over $v$ gives the first claim. For fixed $\gamma>0$, the function
$k\mapsto2A\log_2^a(2k)/k^\gamma$ is bounded on $k\ge1$, because a power of $\log k$ grows slower than
$k^\gamma$. Taking $C_\gamma$ to be its supremum and $\gamma=\frac14$ gives S39565. $\square$ NORM-BASED.

Through [[S41811]] (refereed), S39565 gives the goal [[S41800]]. So HF_qp is a goal-reaching
weakening of HF. It asks only for quasi-polynomial frames, which is the shape that [[S44100]]
achieves for block-product lists.

## Why state it

- The splitting method of [[S44100]] (and of [[S43860]], [[S43900]]) loses one $\log k$ factor in the
  exponent from the depth of the recursion. A polynomial frame (HF) would need a recursion of
  constant depth. HF_qp is the form this method can plausibly reach for general lists.
- The obstacle for general lists is the one S43900 names: lists without a heavy Pauli contain terms
  with large block entanglement for every partition into small blocks.
