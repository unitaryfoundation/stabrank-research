# 02 What BWX says about phase states of low degree

$\xi$ is the stabilizer extent (S2301), and BWX$(A,C)$ is S45100: $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$.

**Theorem.** Assume BWX$(A,C)$. Then for every $n$, every $r\ge1$ and every $p:\mathbb F_2^n\to\mathbb F_2$ of degree at most $r$,
$$\xi(u_p)\le A\,2^{(C-1)j_r(n)},$$
with $j_r(n)$ as in `01-depth.md`. For cubic $p$ this reads $\xi(u_p)\le A\,2^{(C-1)\lfloor n/3\rfloor}$.
*Proof.*
- By the depth theorem, $b=\varphi^{j}u_p\in L_n$ with $j=j_r(n)$, and $b\ne0$.
- $\xi$ is homogeneous of degree 2, so $\xi(b)=|\varphi|^{2j}\xi(u_p)=2^j\xi(u_p)$.
- BWX gives $2^j\xi(u_p)\le A\|b\|^{2C}=A\,2^{jC}$. Divide by $2^j$. $\square$

**Corollary 1 (lower bounds on $C$).** Suppose BWX$(A,C)$ holds, and there are cubic $p_n$ on $n$ qubits, for infinitely many $n$, with $\log_2\xi(u_{p_n})\ge\alpha n-o(n)$. Then $C\ge1+3\alpha$.
*Proof.* $\alpha n-o(n)\le\log_2A+(C-1)\lfloor n/3\rfloor$; divide by $n$ and let $n\to\infty$. $\square$

**Corollary 2 (the question CUBX).** If BWX holds with some $C<4$, then every cubic phase state has $\xi(u_p)\le A\,2^{\beta n}$ with $\beta=(C-1)/3<1$. That is a positive answer to Q CUBX (card S45341).
- Contrapositive: if some cubic family has $\xi\ge2^{n-o(n)}$, then BWX can hold only with $C\ge4$.
- Then S45103's EXT_3 corollary (which needs $C\le4$) survives only at $C=4$ exactly.
- The goal S43105 needs rank-extent degree at most $3.2635$, which is $C\le4.2635$ in S45103. So the BWX route to S43105 would need $C\in[4,4.2635]$.

**Known values of $\alpha$.**
- $|{\rm CCZ}\rangle^{\otimes m}$, with $n=3m$: $\xi=(16/9)^m$ by multiplicativity on 3-qubit factors, so $\alpha=\frac13\log_2\frac{16}9\approx0.277$ and $C\ge1.83$. This is the bound in S45100's Description; the depth there was found by hand.
- Generic cubics: the trivial bounds are $\xi\le2^n$ ($\ell^1$ of the computational basis expansion) and $\xi\ge1/F$.
  - Every cubic has a full-support quadratic phase $q$ with correlation $|E_x(-1)^{p+q}|^2\ge2^{-n}$, since the average over $q$ of this square is $2^{-n}$.
  - The derivative bound $|\sum_x(-1)^{p+q}|^2\le\sum_h2^{\,n-{\rm rk}(D_hp)/2}$ only gives $F\lesssim2^{-n/2}$ for generic $p$.
  - So the fidelity method alone gives at most $\alpha=\frac12$, that is $C\ge2.5$, and even that needs a proof covering every stabilizer state (all affine supports). That proof is not done here.
- Liu–Winter (arXiv:2010.13817, Section IV) relate the magic of phase states to the second-order nonlinearity. They prove only upper bounds on $D_{\min}=-\log_2F$, so no cubic family with a proven $F\le2^{-\alpha n}$, $\alpha>0.277$, is known to us.

**Remark.** Corollary 1 is a test of BWX that needs no lattice computation: it needs only extent lower bounds for explicit cubic phase states. For Clifford+CCZ lattice states, Liu–Winter show $\xi=1/F$ (their "collapse"), so a fidelity bound would suffice there.
