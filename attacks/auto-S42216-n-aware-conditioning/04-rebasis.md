# 04: family B is cheap, the compressed chain re-bases, block elimination is n-blind (run 12)

## 1. Correction: family B has polynomial cost

Notes 02 and 03 said family B (AND pairs, $\phi_x=\bigotimes_k\phi_{x_k}$, $|x|\le r$) costs about $2^{n/2}$ under
splitting. That was the cost of the particular trees tried, not of the method. Lemma 1 with $G$ the
Lagrangian of $|{+}\rangle^{\otimes n}$ (the X basis) is the support bound. In the X basis $\phi_0=|{+}{+}\rangle$ has
support $1$ and $\phi_1=\mathrm{CZ}|{+}{+}\rangle=\frac12(|{+}{+}\rangle+|{+}{-}\rangle+|{-}{+}\rangle-|{-}{-}\rangle)$ has support $4$, so
$\mathrm{supp}_X\phi_x$ is a product of $|x|$ blocks of size $4$ and
$$\xi(v)\le\Big|\bigcup_{|x|\le r}\mathrm{supp}_X\phi_x\Big|\,\|v\|^2\le\sum_{j\le r}\binom qj3^j\,\|v\|^2\le3^r\,t\,\|v\|^2 .$$
In the EXT_lin regime ($t$ polynomial) $r=O(\log t/\log q)$, so the bound is polynomial in $t$.
Family B is therefore not an obstruction, and the "leaf is the obstruction" remark in 02 is
withdrawn for it. Its Gram conditioning ($\lambda_{\min}\approx3/(q+4)$ in the Möbius basis, note 03)
is still polynomial, which is consistent with this.

## 2. The open case has a carded instance: S40641

S40641 (refereed, archived) is exactly the open case of note 03 at $s=n^{1/\alpha}$, $\alpha<\frac12$, that is at
rank above $n^2$. It is a linearly independent list of $s=L+1$ phase states $(1,B_1,\dots,B_L)$, no Pauli
fixes more than $4n+1$ of them, and $\lambda_{\min}<2^{-(s-1)}$. So no list-level heavy-Pauli or $\lambda_{\min}$ test
handles it. Its span, however, is benign.

Notation as in S40641: $\psi_k=\prod_{j\le k}i^{\ell_j(x)}$. Since $i^{\ell}=[\ell=0]+i[\ell=1]$, the span of
$\{\psi_{k-1},\psi_k\}$ is the two-dimensional space $\{\psi_{k-1}g(\ell_k)\}$, and $B_k=\psi_{k-1}(-i)^{\ell_k}$ lies in it.
By induction $\mathrm{span}\,\Phi=\mathrm{span}\{1,u_1,\dots,u_L\}$ with
$$u_k=\psi_{k-1}\,(-1)^{\ell_k},$$
a unit-norm stabilizer phase state orthogonal to $\psi_{k-1}$ (the orthogonal partner in the step's
one-qubit code). For $j<k$,
$$\langle u_j|u_k\rangle=\mathbb E_x\,i^{\ell_j+\dots+\ell_{k-1}}(-1)^{\ell_j+\ell_k},$$
with the exponent an integer sum. The first factor depends on $x$ only through
$(\ell_j,\dots,\ell_{k-1})(x)$. So **$\langle u_j|u_k\rangle=0$ unless $\ell_k\in\mathrm{span}(\ell_j,\dots,\ell_{k-1})$**, and likewise
$\langle1|u_k\rangle=0$ unless $\ell_k\in\mathrm{span}(\ell_1,\dots,\ell_{k-1})$. When the overlap is nonzero it is a
$\mathbb Z_4$-quadratic Gauss sum of modulus $2^{-\rho/2}$, with $\rho$ set by the bilinear part
$M_{j,k}=\sum_{r=j}^{k-1}\ell_r\ell_r^{T}$ over $\mathbb F_2$ (S3505; the linear twist $(-1)^{\ell_j+\ell_k}$ can only make it $0$).

The two ingredients of S40641's proof bound exactly these quantities: sequential rank growth of
$\sum\ell_r\ell_r^T$ and the plateau bound. Fresh forms give zero overlap at every lag below the
first linear dependence (about $n$), and the overlaps that remain have modulus $2^{-\Omega(n)}$.
So the $u$-basis is Gershgorin with room to spare once $L\,2^{-\Omega(n)}\le\frac12$, and then
$S(\mathrm{span}\,\Phi)\le2(L+1)$. (Claim, not refereed. It needs the $\rho$ bound written out on S40641's
high-probability event, and I have not done that.) In coordinates ($\ell_k=e_k$, $L\le n$) the $u$-basis
is exactly orthonormal: $u_k=|y\rangle^{\otimes(k-1)}|{-}\rangle|{+}\rangle^{\otimes(n-k)}$ with $|y\rangle=(|0\rangle+i|1\rangle)/\sqrt2$, the analogue of family A.

Lesson: the open case of note 03 is a statement about lists, not spans. In both carded instances
of a no-heavy-Pauli, tiny-$\lambda_{\min}$ list, a re-basis inside the span (here via the step codes)
removes it. A re-basis lemma is the missing third case of the induction.

## 3. Block elimination with a qubit count gains nothing

In S2301(1) the residuals $Q_gv$, $g\in H$, lie in the $-1$ eigenspace of $g$, a code on $n-1$ qubits. At the
next level the cluster code's group contains $-g$, so after $j$ levels the residual lives on $n-j$
qubits. The recurrence becomes $B(t,n)\le D+2B(t-r,n-1)$ with $B(t,m)\le2^m$. Unrolling $j$ levels gives
$D(2^j-1)+2^j\min(B(t-jr,\cdot),2^{n-j})$, which is never below $\min(\text{S2301 bound},\,2^n)$: the Jensen factor $2$
per level exactly cancels the halving of the code. So an n-aware gain must come from the
leaves (re-basis or support), not from the elimination step.

## Next

State and test a re-basis lemma. Order the list along a spanning tree of the close graph. Replace
each state by the orthogonal partner $u_k=P_ks_{p(k)}$ in the step code. Then show the new Gram is
block-Gershgorin, unless a heavy Pauli exists (then use the induction of note 03).
