# 05: the Hadamard frame, and why zeros are not formal identities (notes, run 22)

## The frame

$H$ is Clifford, so the images of $\bigotimes_j\Psi_{n_j}$ are those of $\bigotimes_jH\Psi_{n_j}$, with $H\Psi_n\propto|0\rangle+r^n|1\rangle$ and
$$r=\frac{1-\omega}{1+\omega}=-i\tan(\pi/8)=-it,\qquad t=\sqrt2-1,\quad t^2+2t-1=0 .$$
(Check: $(1-\omega)(1+\bar\omega)=\bar\omega-\omega=-i\sqrt2$, $|1+\omega|^2=2+\sqrt2$.) Writing $(-i)^{N}$ as a stabilizer phase gives every image, up to a unit, as $P_{a,\nu}(t)$ with
$$P_{a,\nu}(x)=\sum_{u\in\mathbb F_2^d}\sigma_a(u)(-1)^{\nu\cdot u}x^{N_a(u)},\qquad N_a(u)=\sum_jn_j(a+Eu)_j ,$$
where $\sigma_a(u)=(-i)^{N_a(u)}i^{l\cdot u}(-1)^{q(u)}\in\{\pm1,\pm i\}$. For $T^{\otimes k}$, $N_a(u)=|a+Eu|$, so $P_{a,\nu}$ is a twisted weight enumerator of the coset $a+D$ with coefficients in $\mathbb Z[i]$.

Since $\sqrt2\notin\mathbb Q(i)$, $t$ has minimal polynomial $\mu(x)=x^2+2x-1$ over $\mathbb Q(i)$. So
$$F(a,\nu)=0\iff\mu\mid P_{a,\nu}\ \text{in}\ \mathbb Z[i][x]\iff P_{a,\nu}(-1-\sqrt2)=0 \text{ as well.}$$

## Test IDENT (`ident.py`): does $F=0$ force $P\equiv0$?

If every zero were a formal identity in $x$, the zero set would be the same for every transcendental $t$, and HALF would become a statement about the weight enumerators of cosets. The test counts the pairs (function, point) with $P(t)=0$ and $P\ne0$.

| $\mathbf n$ | pairs | $P\equiv0$ | accidental ($P(t)=0$, $P\ne0$) |
|---|---|---|---|
| $(1,1)$ | 60 | 1 | 1 |
| $(1,2,3)$ | 1080 | 1 | 1 |
| $(1,2,4)$ | 1080 | 0 | 0 |
| $(1,1,1,1)$ | 36720 | 456 | 620 |

IDENT is false from $k=2$ on. The first accidental zero is $d=2$, $E=I$, $q=u_1u_2$: $P(x)=1-i(\alpha+\beta)x+\alpha\beta x^2$, which for $\alpha=\beta=-i$ is $1-2x-x^2=-\mu(x)$. Its support has 3 points, like that of the $\tau=\pm i$ pair $(I+iXX)|T\rangle^{\otimes2}$, which plausibly is the same zero seen in the other frame (not checked). If so, the case-3c branch is the arithmetic one. The $\tau=\pm1$ fusions give monomials $r^{n}$ against $r^{n}$, which are formal identities.

Consequences.
- A proof of HALF (or ZSP) must use the value $t=\tan(\pi/8)$, through the divisibility $\mu\mid P$. A purely combinatorial argument on weight enumerators cannot work. Stalled method.
- The conjugate evaluation $P(-1/t)=0$ (from $\sqrt2\mapsto-\sqrt2$, which fixes $i$) gives two vanishing sums, dominated at opposite ends of the weight range. This is a possible route to a magnitude argument, not tried.
- For $\mathbf n$ with $\pi(\mathbf n)=0$ (e.g. $(1,2,4)$) there are no zeros at all, of either kind, consistent with ZSP.
