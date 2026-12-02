# 01: lifting full-support phases, and the Gram change under restriction to a code (run 17)

## Lift

For a linear form $\ell$ on $\mathbb F_2^n$ read $\ell(x)\in\{0,1\}\subset\mathbb Z$. If $\ell=\sum_{i\in A}x_i$ then
$\ell(x)\equiv\sum_{i\in A}x_i-2\sum_{i<i',\,i,i'\in A}x_ix_{i'}\pmod4$, so $\omega^{\ell(x)}$ ($\omega\in\mu_4$) is a $\mathbb Z_4$-quadratic phase.
Conversely $(-1)^{x_ix_{i'}}=i^{\,x_i+x_{i'}-(x_i\oplus x_{i'})}$ (check the four values), so every $\mathbb Z_4$-quadratic phase
$\theta\,i^{a\cdot x}(-1)^{q(x)}$ is $\theta\prod_j\omega_j^{\ell_j(x)}$ for the forms $\ell_j\in\{x_i\}\cup\{x_i\oplus x_{i'}\}$.

**Lift of a span.** Fix forms $\ell_1,\dots,\ell_L$ and $M:\mathbb F_2^n\to\mathbb F_2^L$, $Mx=(\ell_j(x))_j$, with image the linear code
$\mathcal C$. A product phase $p(y)=\prod_j\omega_j^{y_j}$ on $\mathbb F_2^L$ restricts to the phase $p\circ M$ on $\mathbb F_2^n$. Every
span of $s$ full-support phases is $\{p\circ M: p\in P\}$ for a span $P$ of $s$ product phases, with one fixed $M$ (all
$x_i$ and $x_i\oplus x_{i'}$, $L=n+\binom n2$), or with any smaller set of forms that suffices for the $s$ phases.

## Lemma 1 (restriction formula)

Let $f(y)=\prod_{j=1}^Lf_j(y_j)$ with $f_j:\mathbb F_2\to\mathbb C$, and write $f_j(y)=\alpha_j+\beta_j(-1)^y$. Then
$$\mathbb E_x f(Mx)=\sum_{T\in\mathcal C^\perp}\ \prod_{j\in T}\beta_j\prod_{j\notin T}\alpha_j ,$$
where $T$ runs over the dual code, read as subsets of $[L]$. The term $T=\emptyset$ is $\mathbb E_{y\in\mathbb F_2^L}f(y)$.

Proof. Expand the product: $f(y)=\sum_{T\subseteq[L]}\prod_T\beta\prod_{T^c}\alpha\,(-1)^{1_T\cdot y}$. Since $x\mapsto Mx$ is linear,
$\mathbb E_x(-1)^{1_T\cdot Mx}=\mathbb E_x(-1)^{(M^{\mathsf T}1_T)\cdot x}=[M^{\mathsf T}1_T=0]=[1_T\in\mathcal C^\perp]$. $\square$

**Phases.** Let $p,q$ be product phases with letters $\omega_j,\omega'_j\in\mu_4$ and $f=\bar pq$, so $f_j(y)=\rho_j^{\,y}$ with
$\rho_j=\bar\omega_j\omega'_j$ (up to a global unimodular constant). Split the coordinates by $\rho_j$:
- $\rho_j=1$: $\alpha_j=1$, $\beta_j=0$; so $T$ avoids $E(p,q)=\{j:\rho_j=1\}$;
- $\rho_j=-1$: $\alpha_j=0$, $|\beta_j|=1$; so $T$ contains $D_2(p,q)=\{j:\rho_j=-1\}$;
- $\rho_j=\pm i$: $|\alpha_j|=|\beta_j|=2^{-1/2}$; call this set $D_1(p,q)$, and $D=D_1\cup D_2$.

**Corollary 2.** With $\langle p,q\rangle=\mathbb E\bar pq$ on $\mathbb F_2^L$ and $\langle p,q\rangle_{\mathcal C}=\mathbb E_x\overline{p(Mx)}q(Mx)$,
$$\big|\langle p,q\rangle_{\mathcal C}-\langle p,q\rangle\big|\ \le\ 2^{-|D_1|/2}\cdot\#\{T\in\mathcal C^\perp\setminus\{0\}:\ D_2\subseteq T\subseteq D\}.$$
The set counted is the part of an affine subspace of $K=\{T\in\mathcal C^\perp: T\subseteq D\}$ (fix $T_j=1$ on $D_2$) other than $0$, so
the count is at most $2^{\dim K}$; here $K$ is the space of linear relations among the forms $\ell_j$, $j\in D$, and
$\dim K=|D|-\mathrm{rk}\{\ell_j\}_{j\in D}$. In particular the restriction is exact on the pair
($\langle p,q\rangle_{\mathcal C}=\langle p,q\rangle$) whenever the forms indexed by $D(p,q)$ are linearly independent, or more
generally whenever no relation among them contains $D_2$.

This is the Gauss-sum computation of [[S3505]] in coordinates; for the compressed chain it is the window
computation of S42820, with $D$ the window.

## What restriction does to the S4545 superspace

S4545 builds $W=e_0\otimes W(L_0)\oplus e_1\otimes W(L_1)$ along a decision tree on coordinates, with $e_0=\omega^{y_j}$ and
$e_1=\omega^{y_j}(-1)^{y_j}$. Two basis elements that separate at coordinate $j$ have $\rho_j=-1$, so $j\in D_2$: on $\mathbb F_2^L$
they are orthogonal, and after restriction they stay orthogonal unless a relation among the forms of $D$
contains $j$. So the tree survives restriction exactly when, for every pair of basis phases, no linear relation
among the forms they differ on passes through all their separating coordinates. Next: what the tree's pairs
$D(p,q)$ look like, and which codes satisfy this.
