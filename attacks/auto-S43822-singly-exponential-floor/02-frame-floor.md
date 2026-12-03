# 02 A frame floor: Cauchy–Binet in a stabilizer frame

**Lemma A (frame floor).** Let $\phi_1,\dots,\phi_k$ be linearly independent unit stabilizer states on $n$ qubits with Lagrangians $L_i$, and let $L_0$ be any Lagrangian subspace of $\mathbb F_2^{2n}$. Then
$$\det G\ \ge\ 2^{-\sum_{i=1}^kD(L_0,L_i)},\qquad\lambda_{\min}(G)\ \ge\ e^{-1}\,2^{-\sum_{i=1}^kD(L_0,L_i)},$$
where $D(L_0,L)=n-\dim(L_0\cap L)$. In particular, with $L_0=L_1$ and diameter $\Delta$, $\lambda_{\min}\ge e^{-1}2^{-(k-1)\Delta}$.

*Proof.*
- Fix a Clifford $U$ with $UL_0$ equal to the $Z$-type Lagrangian $\{(0,z)\}$; Gram matrices are Clifford invariant.
- By the standard form (Dehaene–De Moor 2003, Theorem 5), each $U\phi_i$ is a phase times $2^{-r_i/2}\sum_{x\in A_i}i^{\ell_i(x)}(-1)^{q_i(x)}|x\rangle$, with $A_i$ affine of dimension $r_i$. Drop the phase.
- The $Z$-type elements of the stabilizer group of such a state form a subspace of dimension $n-r_i$. These are the $Z$-strings constant on $A_i$, i.e. the annihilator of the direction space of $A_i$ (signs do not matter modulo phases). So $D(L_0,L_i)=r_i$.
- Let $\Phi$ be the $2^n\times k$ matrix with columns $U\phi_i$. By Cauchy–Binet, $\det G=\det\Phi^*\Phi=\sum_{|S|=k}|\det\Phi_S|^2$ over $k$-sets $S$ of rows.
- Column $i$ is $2^{-r_i/2}$ times a vector with entries in $\{0,\pm1,\pm i\}$. So $\det\Phi_S\in2^{-\sum r_i/2}\mathbb Z[i]$.
- $\Phi$ has rank $k$, so some $\det\Phi_S\ne0$. A nonzero Gaussian integer has modulus at least $1$, so $\det G\ge2^{-\sum r_i}$.
- For $k=1$, $G=(1)$ and both bounds are trivial. For $k\ge2$: the eigenvalues of $G\succeq0$ sum to $k$. By AM–GM, $\det G\le\lambda_{\min}\big(\frac{k-\lambda_{\min}}{k-1}\big)^{k-1}\le\lambda_{\min}(1+\frac1{k-1})^{k-1}<e\,\lambda_{\min}$. $\square$

The determinant bound is attained: for $(|0\rangle,|{+}\rangle)$ with $L_0$ the $Z$-type Lagrangian, $\sum_iD=1$ and $\det G=1/2$.

**Comparison.**
- Lemma 2 of S44620 gives $2^{-2m\Delta}m^{-5m/2}$; the referee's sharpening gives $2^{-m\Delta}m^{-3m/2+1}$. Lemma A gives $e^{-1}2^{-(m-1)\Delta}$, with no factor polynomial in $m$ and no Galois theory.
- With Lemma A inside the proof of S44621 the floor is still doubly exponential: the loss is in the scale gaps (`01-notes.md`, part A), not in the local floor.
- On S44580's list ($k=N$, diameter about $N$) the truth is about $2^{-N}$. The best $L_0$ (a middle $f_j$) gives $\sum_iD(L_0,L_i)\approx N^2/4$. So the frame floor is far from sharp on chains.

**What a singly exponential floor needs.** A local floor of the form $2^{-O(\Delta)}$ (or $2^{-O(k)}$ outright) instead of $2^{-k\Delta}$. Frame determinants cannot give it: a single nonzero minor is all they use.

## Projection decomposition (exact, no loss)

For any Pauli $P$ with $\Pi_\pm=(1\pm P)/2$: $G=G_++G_-$, where $G_\pm$ is the Gram matrix of $(\Pi_\pm\phi_i)_i$. Each $\Pi_\pm\phi_i$ is $0$, $\phi_i$, or $2^{-1/2}$ times a stabilizer state.
- If both projected lists (with the zero vectors dropped) are linearly independent, then $\lambda_{\min}(G)\ge\min(F(|S_+|),F(|S_-|))$ with no loss, where $F$ is the floor for normalized lists. This is because $c^*G_\pm c\ge F\sum_{i\in S_\pm}\|\Pi_\pm\phi_i\|^2|c_i|^2$ and $\|\Pi_+\phi_i\|^2+\|\Pi_-\phi_i\|^2=1$.
- If $P$ stabilizes $\phi_a$ and $-P$ stabilizes $\phi_b$, both sides lose a state.
- So all the loss comes from projected lists becoming dependent: kernels of $G_+$ and $G_-$ that are trivially intersecting but at a small angle.
