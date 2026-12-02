# 01: the pairing decomposition (notes, run 18)

Notation of [[S42095]]: $F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$, $a\in\mathbb F_2^k$. Write $y=a+Eu$, and let $E_j$ be the $j$-th row of $E$ (a functional on $u$).

## Decomposition

For bits $y_1,y_2$: $\omega^{y_1+y_2}=[y_1=y_2]\,i^{y_1}+\omega\,[y_1\ne y_2]$. Hence
$$F=F^{(0)}+\omega F^{(1)},\qquad F^{(b)}(a,\nu)=\sum_{u:\ (E_1+E_2)u=b+a_1+a_2}\omega^{|y_{3..k}|}\,\phi_b(u)\,i^{l\cdot u}(-1)^{q(u)+\nu\cdot u},$$
with $\phi_0(u)=i^{y_1}$ and $\phi_1=1$. Lifting $y_1=a_1\oplus E_1u$ to the integers turns $i^{y_1}$ into $i^{\text{linear}}(-1)^{\text{quadratic}}$, a stabilizer phase. So each $F^{(b)}$ is again a sum of the form of [[S42095]] Lemma 1 over an affine subspace of $u$, with $k-2$ $T$ coordinates. That is, each $F^{(b)}$ is, as a function of $(a,\nu)$, an image of $|T\rangle^{\otimes(k-2)}$. (This is $|T\rangle^{\otimes2}=s_0+\omega s_1$ with $s_0=|00\rangle+i|11\rangle$, $s_1=|01\rangle+|10\rangle$.)

## Case $E_1=E_2$ (the pair is not separated by $D$)

Then $F^{(b)}$ vanishes unless $a_1+a_2=b$. Off that condition, $G^{(b)}$, the same sum without the constraint on $u$, does not depend on $a_2$. So
$$\mathrm{supp}\,F=\{(a,\nu):\ a_1+a_2=0,\ G^{(0)}\ne0\}\ \cup\ \{(a,\nu):\ a_1+a_2=1,\ G^{(1)}\ne0\},$$
two graphs over the supports $S_0,S_1$ of two images of $T^{\otimes(k-2)}$ (in the variables other than $a_2$). At a point $g$ on the side $b$, an affine subspace of $S_b$ through $g$ of codimension $c_b$ in $\mathrm{hull}(S_b)$ lifts to one of the same codimension inside the hyperplane.

**Subtlety.** The codimension is measured in $\mathrm{hull}(\mathrm{supp}\,F)$, which has dimension at most $\dim\mathrm{hull}(S_0\cup S_1)+1$. So the bound is
$$c_g\le c_b+1+\big(\dim\mathrm{hull}(S_0\cup S_1)-\dim\mathrm{hull}(S_b)\big).$$
It gives $c^*(k)\le c^*(k-2)+1$ only when $\mathrm{hull}(S_b)\supseteq\mathrm{hull}(S_{1-b})$, or when $S_{1-b}$ is empty. A cost defined relative to the hull is not monotone under taking subsets, and this is the obstacle in this case.

## Case $E_1\ne E_2$

$F^{(0)}$ and $F^{(1)}$ live on the same domain, and the support of $F^{(0)}+\omega F^{(1)}$ is not a union of their supports. Cancellation needs $F^{(0)}=-\omega F^{(1)}$. Both sides lie in $\mathbb Z[\omega]$, but by the valuation lemma of run 18 (scratch) they have different structure: $v_\pi(F^{(b)})\ge d-1$. Not pursued further in this run.

## Next

1. Test numerically whether $\mathrm{hull}(\mathrm{supp}\,G)$ is always all of the quotient for images with no zero-free direction, which would remove the subtlety. Check this on the $k\le6$ zero-set lists.
2. For $E_1\ne E_2$: change basis of $D$ so that $E_1+E_2$ is a coordinate $u_1$. Then $F^{(0)},F^{(1)}$ are the $u_1=0,1$ halves, and $F=F_{u_1=0}+F_{u_1=1}$ is a one-step Fourier sum. Look for a hyperplane in $(a,\nu)$ on which one half vanishes identically.
