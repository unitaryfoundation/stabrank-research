# 01 Notes: where the doubly exponential loss comes from

Notation as in S44620/S44621: $D_{ij}=n-\dim(L_i\cap L_j)$; overlaps are $0$ or $2^{-D_{ij}/2}\omega^e$. $F(k)$ is the infimum of $\lambda_{\min}$ over linearly independent lists of $k$ unit stabilizer states, and $\ell(k)=\log_2(1/F(k))$.

## A. Induction on $k$ does not help

Scale gap with intervals of length $g=2\log_2(2k/F(k-1))$:
- either the list splits into clusters of size at most $k-1$, with cross entries at most $2^{-g/2}$, and then $\lambda\ge F(k-1)/2$;
- or it is one cluster of diameter at most $(k-1)\binom k2g$. Then Lemma 2 of S44620 gives $\ell\le2k\cdot k^3g$.

So $\ell(k)\lesssim k^4\ell(k-1)$, which is $2^{O(k\log k)}$. That is better than S44621's $2^{O(k^2\log k)}$ in the exponent of the exponent, but it is still doubly exponential. The factor $k^3$ comes from the pigeonhole over $\binom k2$ intervals. The factor $k$ comes from the algebraic floor being exponential in $m\Delta$.

**Conclusion.** A singly exponential floor needs a bounded-diameter floor of the form $2^{-O(\Delta)-\mathrm{poly}(k)}$ and a split that does not pay the pigeonhole factor, or a route that avoids the scale gap altogether.

## B. Row-scaled norm bound

Choose integers $a_i$ with $a_i+a_j\ge D_{ij}$, and set $M=\Lambda G\Lambda$ with $\Lambda=\mathrm{diag}(2^{a_i/2})$. Then $M$ has entries in $\mathbb Z[\omega]$ and $\det M$ is real, so the sharpening of S44620 gives
$$\det G\ \ge\ 2^{-\sum_ia_i}\prod_i\Big(\sum_j2^{a_i+a_j-D_{ij}}\Big)^{-1/2}.$$
The best $\sum a_i$ is the LP dual of a maximum-weight fractional matching. On a chain with $D_{ij}=h|i-j|$ it is about $k^2h/4$. So row scaling does not remove the $k\Delta$ loss on chains, although chains are well conditioned (Kac–Murdock–Szegő). Arithmetic lower bounds cannot see that cancellation is absent. The product-formula view says the same thing: $\det G$ can be $2$-adically huge (far pairs) while it is archimedeanly of order one.

## C. Pauli projection descent (the planned route)

Put $\phi=|0^n\rangle$ by a Clifford. For coordinate $i$ write $R_0,R_1$ for the restrictions to $x_i=0,1$. Then
$$\mathrm{dist}(\phi,V)^2=\min_{v\in V}\ \|\phi'-R_0v\|^2+\|R_1v\|^2 ,$$
and each $R_b\psi$ is $0$, $\psi$, or $2^{-1/2}$ times a stabilizer state.
- If $\phi'\notin R_0V$ for some coordinate, then $\mathrm{dist}(\phi,V)\ge\mathrm{dist}(\phi',R_0V)$ with no loss, and $n$ drops by one.
- The hard case is $\phi'\in R_0V$ for every coordinate (and every Pauli in the stabilizer group of $\phi$ after a Clifford). Then the bound has to come from the $R_1$ term. Rewriting it directly is circular, because $\mathrm{dist}(\phi,V)=\mathrm{dist}(\phi-v_a,V)$ for every $v_a\in V$.
- What is needed is a structural description of the hard case: lists such that $|0\rangle$ is, after every restriction, in the restricted span. S44580's list $(f_j,e_j)$ is of this kind on every coordinate.

## Next

- Work out the hard case for S44580's list. There $\mathrm{dist}\approx2^{-k/2}$, and the descent should lose a factor $2^{-1/2}$ exactly at the $k$ "entangling" steps.
- Look for a potential such as $\sum_iD(\phi,\psi_i)$ restricted to $\psi_i$ in the hard set, which drops at each lossy step and is at most $\mathrm{poly}(j)$ after removing far states.
