# 02 Corollaries: BWX_poly gives S42120, BWX_qp gives EXT_gamma

All three conditions are on every $n\ge1$ and every nonzero $b\in L_n$. Recall $\|b\|\ge1$ (S45101(1)).
- **BWX$(A,C)$** (S45100), with $A,C\ge1$: $\xi(b)\le A\|b\|^{2C}$.
- **BWX_poly$(A,C_1,C_2)$**, with $A\ge1$ and $C_1,C_2\ge0$: $\xi(b)\le A\,(n+1)^{C_1}\|b\|^{2C_2}$.
- **BWX_qp$(A,a)$**, with $A,a\ge1$: $\log_2\xi(b)\le A\log_2^a\!\big(2(n+1)\|b\|^2\big)$.

**Proposition 1 (the hypotheses weaken).**
- (a) BWX$(A,C)$ implies BWX_poly$(A,0,C)$. This is immediate.
- (b) BWX_poly$(A,C_1,C_2)$ implies BWX_qp$(A',1)$ with $A'=\log_2A+C_1+C_2+1$.
  - Put $\Lambda=\log_2(2(n+1)\|b\|^2)$. Then $\Lambda\ge1$, $\log_2(n+1)\le\Lambda$ and $\log_2\|b\|^2\le\Lambda$.
  - So $\log_2\xi(b)\le\log_2A+C_1\Lambda+C_2\Lambda\le A'\Lambda$.

**Proposition 2 (BWX_poly $\Rightarrow$ S42120).** Assume BWX_poly$(A,C_1,C_2)$. Then for all $k\ge1$,
$$\mathcal S_{\rm opt}(k)\le A\,4^{1+C_1}(9/2)^{C_2}\,k^{1+2C_1+C_2}.$$
- *Proof.* For $k=1$, $\mathcal S_{\rm opt}(1)=1$. For $k\ge2$, apply the transfer lemma with $\Phi(n,N)=A(n+1)^{C_1}N^{C_2}$, which is nondecreasing in $N$ and at least $1$ for $N\ge1$:
  - $\mathcal S_{\rm opt}(k)\le4k\,A\,(m(k)+1)^{C_1}(9k/2)^{C_2}\le4k\,A\,(4k^2)^{C_1}(9k/2)^{C_2}$. $\square$
- So S42120 holds with degree $1+2C_1+C_2$.

**Proposition 3 (BWX_qp $\Rightarrow$ EXT_gamma for every $\gamma>0$).** Assume BWX_qp$(A,a)$. Then for all $k\ge1$,
$$\log_2\mathcal S_{\rm opt}(k)\le\log_2(4k)+A\log_2^a(36k^3).$$
Hence, for every $\gamma>0$ there is $C_\gamma$ with $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$ for all $k\ge1$. In particular S39565 holds (any $\gamma<\frac12$).
- *Proof.* For $k=1$ the left side is $0$. For $k\ge2$, use the transfer lemma with $\Phi(n,N)=2^{A\log_2^a(2(n+1)N)}$. It is nondecreasing in $N$, and $\Phi\ge1$.
  - At $n=m(k)$ and $N=9k/2$: $2(m(k)+1)\cdot9k/2\le2\cdot4k^2\cdot9k/2=36k^3$.
  - So $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)\le4k\cdot2^{A\log_2^a(36k^3)}$, using that $\log_2^a$ is nondecreasing on $[1,\infty)$.
  - The right side of the displayed bound is $O(\log^ak)$, which is at most $C_\gamma k^\gamma$ for a suitable $C_\gamma$. $\square$

**Remarks.**
- With S39565's refereed chains (S42218 → S42216 → S42217, or S42902 → S42900 → S42901), Proposition 3 puts BWX_qp below the goal S41800. With S42120's chains (S42121), Proposition 2 puts BWX_poly below it.
- Compared with S45102 and S45103, which assume BWX, the bound may now grow with $n$, polynomially or quasi-polynomially. The extent may also grow quasi-polynomially in $\|b\|^2$. So the Barnes–Wall route needs uniformity in $n$ only up to a quasi-polynomial loss.
- **Where BWX_qp has content.** $\xi(b)\le2^n\|b\|^2$ always holds (Cauchy–Schwarz over the computational basis states: $\xi(b)\le\|b\|_1^2\le2^n\|b\|^2$). So BWX_qp$(A,a)$ holds automatically for vectors with $n\le A\log_2^a(2(n+1)\|b\|^2)-\log_2\|b\|^2$. The open part is vectors of norm$^2$ $2^{O(n^{1/a})}$, which lie far below the covering radius of $L_n$: since $\mathrm{covol}(L_n)^{1/2^{n+1}}=2^{-n/4}$, the covering radius is at least of order $2^{n/4}$.
- **Consistency.** Cubic phase vectors $\varphi^{\lfloor n/3\rfloor}u_p\in L_n$ (agent B, PR 164, not yet on `main`) have $\|b\|^2\approx2^{n/3}$ and $\xi(b)\le2^{4n/3}$. So they satisfy BWX_qp with $a=1$ and $A=4$.
