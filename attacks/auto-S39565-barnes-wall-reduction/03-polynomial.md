# 03 BWX gives polynomial rank-extent (no lattice reduction needed)

**Notation.**
- $\xi$ is the stabilizer extent of S2301, and $\xi^{1/2}$ is a norm on $(\mathbb C^2)^{\otimes n}$ (see `README.md#02-reduction`).
- $L_n$ is the lattice of `README.md#01-lattice`, a $\mathbb Z[i]$-module that contains a unimodular multiple of every unit stabilizer state (Lemma 3 there).
- BWX$(A,C)$ is the statement: $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$. Here $A\ge1$ and $C\ge1$.

**Theorem.** Assume BWX$(A,C)$. Let $s_1,\dots,s_k$ be linearly independent unit stabilizer states on $n$ qubits, with span $W$. Then every $v\in W$ has
$$\xi(v)\le A\,9^C\,(k/2)^{C-1}\,\|v\|^2 .$$
Hence $\mathcal S_{\rm opt}(k)\le A\,9^C(k/2)^{C-1}$ for every $k\ge1$, which is polynomial rank-extent of degree $C-1$.

*Proof.* NORM-BASED.
- **The lattice.** As in `README.md#02-reduction`, pick unimodular $\omega_j$ with $\omega_js_j\in L_n$, and put $g_j=\omega_js_j$ and $g_{k+j}=i\omega_js_j$.
  - With the real inner product $\mathrm{Re}\langle\cdot|\cdot\rangle$, $W$ is a real Euclidean space of dimension $2k$.
  - The $g_1,\dots,g_{2k}$ are $\mathbb R$-linearly independent and span $W$.
  - Their $\mathbb Z$-span $M$ is a lattice of rank $2k$ in $W$, and $M\subseteq L_n$ because $L_n$ is a $\mathbb Z[i]$-module. Every $g_j$ has norm 1.
- **Covering radius (Babai).** Let $g^*_1,\dots,g^*_{2k}$ be the Gram–Schmidt vectors of $(g_j)$, so $\|g^*_j\|\le\|g_j\|=1$.
  - Claim: every $y\in W$ has some $b\in M$ with $\|y-b\|^2\le\frac14\sum_j\|g^*_j\|^2\le k/2$.
  - Proof of the claim, by nearest-plane rounding from $j=2k$ down to $j=1$. Write $y=\sum_jy_jg^*_j$.
    - Choose $m_{2k}\in\mathbb Z$ with $|y_{2k}-m_{2k}|\le\frac12$ and replace $y$ by $y-m_{2k}g_{2k}$.
    - Since $g_{2k}=g^*_{2k}+(\text{span of }g^*_1,\dots,g^*_{2k-1})$, this changes only the coefficients of $g^*_j$ for $j<2k$, and leaves coefficient $y_{2k}-m_{2k}$ on $g^*_{2k}$.
    - Repeat with $j=2k-1,\dots,1$. The final remainder $y-b$ has coefficients of modulus at most $\frac12$ on the orthogonal vectors $g^*_j$, so $\|y-b\|^2\le\frac14\sum_j\|g^*_j\|^2$.
  - Put $\rho=\sqrt{k/2}$ and $R=2\rho$.
- **Iterated rounding.** Let $v\in W$ with $\|v\|=1$, and set $x_0=v$. Given $x_t\in W$ with $\|x_t\|\le1$:
  - choose $b_t\in M$ with $\|Rx_t-b_t\|\le\rho$;
  - set $x_{t+1}=(Rx_t-b_t)/\rho$.
  - Then $x_{t+1}\in W$, $\|x_{t+1}\|\le1$, $\|b_t\|\le R+\rho=3\rho$, and $x_t=b_t/R+\frac12x_{t+1}$.
  - By induction, $v=\sum_{t<T}2^{-t}b_t/R+2^{-T}x_T$ for every $T\ge1$.
- **Extent.** Let $K_W=\max\{\xi^{1/2}(x):x\in W,\|x\|\le1\}$. This is finite, because $\xi^{1/2}$ is a norm on a finite-dimensional space.
  - By the triangle inequality and BWX (for $b_t\ne0$; the bound is trivial for $b_t=0$),
  $$\xi^{1/2}(v)\le\sum_{t<T}2^{-t}\frac{\sqrt A(3\rho)^C}{R}+2^{-T}K_W .$$
  - Let $T\to\infty$: $\xi^{1/2}(v)\le\frac{2}{R}\sqrt A(3\rho)^C=\sqrt A\,3^C\rho^{C-1}$.
  - Squaring gives $\xi(v)\le A\,9^C\rho^{2C-2}=A\,9^C(k/2)^{C-1}$. For general $v\ne0$, apply this to $v/\|v\|$ and use $\xi(cv)=|c|^2\xi(v)$.
- **Rank-extent.** If $\chi(v)\le k$, then $v$ is in the span of a linearly independent list of $k'\le k$ of its terms. The bound with $k'$ is at most the bound with $k$, because $C\ge1$. $\square$

**Corollaries.**
1. BWX$(A,C)$ ⇒ S42120, with degree $C-1$. That gives the goal S41800 through the chains of S42120.
2. BWX$(A,C)$ with $C\le4$ ⇒ S43110 (EXT_3: $\xi\le A'k^3\|v\|^2$), taking $A'=A\,9^C$.
3. **Lower bound on $C$.** S42214 gives a 3-qubit vector of rank 2 with extent $12/5$. Extent is multiplicative on 3-qubit factors, so $\mathcal S_{\rm opt}(2^m)\ge(12/5)^m$. With the Theorem this forces $C-1\ge\log_2(12/5)$, that is $C\ge2.263$.

**Remarks.**
- The proof uses neither the minimum of $L_n$ nor Seysen's theorem. It uses only the facts that the generators lie in $L_n$, have norm 1, and form a basis of $W$ over $\mathbb Z$.
- It needs BWX only for lattice vectors of norm at most $3\sqrt{k/2}$.
- It therefore improves the corollary of `README.md#02-reduction` from quasi-polynomial to polynomial.
