# 02 Reduction: an extent bound for Barnes–Wall vectors gives quasi-polynomial rank-extent

$\xi$ is the stabilizer extent of S2301: $\xi(v)=\min\{(\sum_s|c_s|)^2:v=\sum_sc_ss\}$, over unit stabilizer states $s$. $\xi^{1/2}$ is a norm (an atomic norm), so $\xi(\sum_ix_iv_i)^{1/2}\le\sum_i|x_i|\,\xi(v_i)^{1/2}$ for real or complex $x_i$. $L_n$ is the lattice of `01-lattice.md`.

**Conjecture BWX$(A,C)$.** For every $n$ and every nonzero $b\in L_n$, $\xi(b)\le A\|b\|^{2C}$.

**Seysen's constant.** For $d\ge1$, let $\sigma(d)$ be the least number such that every lattice $M$ of rank $d$ in a Euclidean space has a basis $b_1,\dots,b_d$ whose dual basis $\hat b_1,\dots,\hat b_d$ (in $\mathrm{span}\,M$, with $\langle b_i,\hat b_j\rangle=\delta_{ij}$) satisfies $\|b_i\|\,\|\hat b_i\|\le\sigma(d)$ for all $i$. Seysen (1993) proved $\sigma(d)\le\exp(c\log^2d)$ for an absolute $c$ (M. Seysen, *Simultaneous reduction of a lattice basis and its reciprocal basis*, Combinatorica 13 (1993) 363–376).

**Theorem.** Assume BWX$(A,C)$. Let $W$ be the span of linearly independent unit stabilizer states $s_1,\dots,s_k$ on $n$ qubits. Then every $v\in W$ has
$$\xi(v)\le4k^2A\,\sigma(2k)^{2C+2}\,\|v\|^2 .$$
Hence $\mathcal S_{\rm opt}(k)\le4k^2A\,\bar\sigma(2k)^{2C+2}=2^{O(\log^2k)}$, where $\bar\sigma(d)=\max_{d'\le d}\sigma(d')$.

*Proof.*
- **The lattice.** View $W$ as a real Euclidean space of dimension $2k$ with $\langle x,y\rangle_{\mathbb R}=\mathrm{Re}\langle x|y\rangle$. By Lemma 3 of `01-lattice.md`, pick unimodular $\omega_j$ with $\omega_js_j\in L_n$.
  - The $2k$ vectors $g_j=\omega_js_j$ and $g_{k+j}=i\omega_js_j$ are $\mathbb R$-linearly independent, because the $s_j$ are $\mathbb C$-independent.
  - Their $\mathbb Z$-span $M$ is therefore a lattice of rank $2k$ spanning $W$, and $M\subseteq L_n$ because $L_n$ is a $\mathbb Z[i]$-module.
- **Minima.** By Lemma 1, every nonzero $x\in M$ has $\|x\|\ge1$. Let $M^*=\{y\in W:\langle x,y\rangle_{\mathbb R}\in\mathbb Z\ \forall x\in M\}$. For $y\in M^*\setminus0$, some generator has $\langle g_j,y\rangle_{\mathbb R}\ne0$, since the $g_j$ span $W$. That number is a nonzero integer, so $1\le|\langle g_j,y\rangle_{\mathbb R}|\le\|g_j\|\|y\|=\|y\|$. So every nonzero vector of $M^*$ has norm at least 1.
- **Basis.** Take a basis $b_i$ of $M$ as in the definition of $\sigma=\sigma(2k)$. The dual basis vectors $\hat b_i$ lie in $M^*$ and are nonzero, so $\|\hat b_i\|\ge1$ and $\|b_i\|\le\sigma$. Symmetrically $\|b_i\|\ge1$, so $\|\hat b_i\|\le\sigma$.
- **Expansion.** For $v\in W$, $v=\sum_i\langle\hat b_i,v\rangle_{\mathbb R}\,b_i$ with $|\langle\hat b_i,v\rangle_{\mathbb R}|\le\|\hat b_i\|\|v\|\le\sigma\|v\|$. By BWX, $\xi(b_i)^{1/2}\le\sqrt A\,\|b_i\|^C\le\sqrt A\,\sigma^C$. So
$$\xi(v)^{1/2}\le\sum_{i=1}^{2k}\sigma\|v\|\sqrt A\sigma^C=2k\sqrt A\,\sigma^{C+1}\|v\|.$$
- **Rank-extent.** If $\chi(v)\le k$, then $v$ lies in the span of its at most $k$ terms. A linearly independent sublist of $k'\le k$ of them spans the same space, so $\xi(v)\le4k'^2A\sigma(2k')^{2C+2}\|v\|^2\le4k^2A\,\bar\sigma(2k)^{2C+2}\|v\|^2$, where $\bar\sigma(d)=\max_{d'\le d}\sigma(d')\le\exp(c\log^2d)$. So $\mathcal S_{\rm opt}(k)\le4k^2A\,\bar\sigma(2k)^{2C+2}$. $\square$

**Corollary.** BWX$(A,C)$ for some constants implies $\log_2\mathcal S_{\rm opt}(k)=O(\log^2k)$. Hence it implies S39565 (EXT_gamma) for every $\gamma\in(0,\frac12)$, and so the goal S41800 through S41811.

**Remarks.**
- Only vectors $b\in L_n$ with $\|b\|\le\sigma(2k)$ are used. A quasi-polynomial bound $\xi(b)\le\exp(A\log^a(2\|b\|^2))$ would still give quasi-polynomial rank-extent.
- NORM-BASED, apart from the lattice steps.
- What BWX asks: a Barnes–Wall vector of squared norm $N$ is a $\mathbb Z[i]$-combination of stabilizer states. BWX says it has an ($\ell^1$, complex) stabilizer decomposition of cost polynomial in $N$, uniformly in $n$.
  - By the first two cases of Lemma 3, $e^{in\pi/4}|x\rangle\in L_n$ for every $x$, so $e^{in\pi/4}\mathbb Z[i]^{2^n}\subseteq L_n$. These vectors satisfy $\xi(b)\le\|b\|_1^2\le\|b\|^4$, since every nonzero entry has modulus at least 1.
