# 02: full hull, and the cases of the pairing step (notes, run 19)

Notation of [[S42095]] and `01-pairing.md`. Write $g_a(u)=\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)}$, so $F(a,\cdot)$ is the Walsh transform of $g_a$, and $|g_a(u)|=1$.

## Lemma 8 (full hull)

$\mathrm{supp}\,F_{E,l,q}$ is contained in no affine hyperplane of $\mathbb F_2^{k+d}$.

Proof. Suppose $F$ vanishes wherever $h(a,\nu)=\alpha\cdot a+\beta\cdot\nu+c=1$.
- If $\beta=0$: for $a$ with $\alpha\cdot a=1+c$ (such $a$ exist, since $h$ is not constant), $F(a,\cdot)\equiv0$. Then $g_a\equiv0$, since the Walsh transform is invertible. Contradiction.
- If $\beta\ne0$: for each $a$, $F(a,\nu)=0$ on the coset $\beta\cdot\nu=1+c+\alpha\cdot a$. Restricting the transform to a coset of $\beta^\perp$ and inverting gives $g_a(u+\beta)=\varepsilon(a)\,g_a(u)$ for all $u$, with $\varepsilon(a)=\pm1$. Using $|y\oplus z|=|y|+|z|-2|y\wedge z|$,
$$\frac{g_a(u+\beta)}{g_a(u)}=\omega^{|E\beta|}\,i^{-|(a+Eu)\wedge E\beta|}\cdot(\text{a power of }i\text{ independent of }a).$$
$E\beta\ne0$ since $E$ is injective. Take $u=0$ and compare $a=0$ with $a=e_j$, $j\in\mathrm{supp}\,E\beta$: the ratio changes by a factor $i^{\pm1}$, so it cannot be real for both. Contradiction. $\square$

Consequences.
- For $F$ itself the cost relative to the hull equals the ambient codimension, in $\mathbb F_2^{k+d}$ or in the quotient $R$. This matches the data: every support has full hull in $R$ for $k\le5$ (scratch `hull_test.py`, distribution of (hull codimension, cost)).
- Since cost never rises under pull-back ([[S42095]]), HALF is equivalent to: through each $g\in\mathrm{supp}\,F$ there is an affine subspace inside $\mathrm{supp}\,F$ of ambient codimension at most $\lfloor k/2\rfloor$.
- A pull-back of $F$ along a surjective affine map also has full hull, with the same codimensions.

## The pairing step, by cases on the rows $E_1,\dots,E_k\in\mathbb F_2^d$ of $E$

1. **A zero row** $E_j=0$: $F=\omega^{a_j}F'$ with $F'$ of the same form for $k-1$ $T$ states, so the cost is at most $c^*(k-1)\le\lfloor k/2\rfloor$. Done.
2. **Two equal rows** $E_i=E_j$, $i\ne j$, with $e_i+e_j\notin D$. By `01-pairing.md`, $F=[p=0]\,G_0+\omega[p=1]\,G_1$, $p=a_i+a_j$. Here $E'$ (the rows other than $i,j$) is injective: a $\beta$ with $E'\beta=0$ would give $E\beta\in\{0,e_i+e_j\}$. Lifting $i^{a_i\oplus E_iu}$ gives
$$G_0(a,\nu)=i^{a_i}\,F_{E',l',q'}(a',\nu+a_iE_i+\lambda),$$
a pull-back of a $(k-2)$-function along a surjective affine map. $G_1$ is likewise. By Lemma 8 both have full hull. So at $g$ with $p(g)=0$, a subspace of $\mathrm{supp}\,G_0$ of codimension $\le c^*(k-2)$, intersected with $\{p=0\}$, lies in $\mathrm{supp}\,F$ with codimension $\le c^*(k-2)+1$. The same holds for $p=1$. Done.
3. **A check pair**: $e_i+e_j\in D$ for some $i\ne j$. Open. This is the two-way check of [[S42261]], cost 1 for 2 $T$ states. Plan: choose the basis of $D$ with $E\beta=e_i+e_j$, sum over $u_\beta$ first, and show that $F$ vanishes exactly where an affine condition fails, times an image of the other $k-2$ coordinates.
4. **All rows nonzero and distinct, and no check pair.** Open. For $d=k$, $E=I$: $F(a,\nu)$ depends only on $w=\nu+Ma$ for a linear $M$, i.e. $F$ is a pull-back of the full Walsh–Gauss transform $H(w)=\sum_v\omega^{|v|}i^{l\cdot v}(-1)^{q(v)+w\cdot v}$. In the data, $d=k$ adds no new zero set for $k\le7$; a structural reason for this would reduce case 4 to smaller $d$.

Status: Lemma 8 is proved here, unrefereed. HALF follows once cases 3 and 4 are done.
