# Referee report S42165 / U1: Theorem 4.1 (shifted crossing)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026), github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, files `build/curvature.tex` (Subsection "The integral crossing identity", `thm:crossing`) and `build/crossing-appendix.tex` (the whole proof, `\input` inside curvature.tex). Read verbatim in the browser pane. The notation $E_{ab}(q)=\Delta_{\{a,b\}}(q)$ (the wire of dimension $q$, i.e. the identity matrix placed on parties $a,b$) was checked in `prices.tex`, Subsection "Placement".

Card served: S42165 (preprint Thm 1.2 `thm:flats`). This report covers only unit U1.

## Statement checked

Let $t,u>0$, $S=t^2+u^2$, $-S<\delta<S$. There are integers $d_X,d_Y$ (depending on $n$) with $\log_2 d_X=nt+o(n)$, $\log_2 d_Y=nu+o(n)$ and a decomposition
$E_{X_+X_-}(d_X)\,E_{Y_+Y_-}(d_Y)=T_++T_-$
where $T_+$ has flattening rank at most $2^{n\sqrt{S+\delta}+o(n)}$ on the cut $X_+Y_+\mid X_-Y_-$ and $T_-$ has flattening rank at most $2^{n\sqrt{S-\delta}+o(n)}$ on the cut $X_+Y_-\mid X_-Y_+$. The tensors and both matrix factorizations can be taken over $\mathbb Z$, so the statement holds over every field.

## Step-by-step check

### 1. Fermion setup and energy grading

Exterior algebra over $\mathbb Z$ on generators $e_i$, $i\ge0$; $c_i$ = left wedge, $a_i$ = signed deletion (interior product). The relations $c_ic_j=-c_jc_i$, $a_ia_j=-a_ja_i$, $a_ic_j+c_ja_i=\mathbf 1_{i=j}$ are the standard CAR; correct. In mode language $c_i=\psi_{-i-1/2}$, $a_i=\psi_{i+1/2}$ for the neutral (NS) free fermion, $\{\psi_r,\psi_s\}=\delta_{r+s,0}$.

Grading claim: the summand $c_iz^i$ raises $h$ by $i+1/2$ = exponent $+1/2$; the summand $a_iz^{-i-1}$ lowers it by $i+1/2$ = exponent $+1/2$. Divided derivative: the coefficient of $z^{b'}$ in $\psi_j$ comes from exponent $b'+j$, so it shifts by $b'+j+1/2$. Hence $[z^b]Y_I$ shifts $h$ by $b+\sum_{i\in I}(i+1/2)=b+h(I)$. Checked.

Well-definedness of $[z^b]Y_I$ as an operator (filled in): in a normal monomial applied to a fixed state the deletion modes lie in the input, and for creations $\binom{r}{j}\ne0$ forces $r\ge j$, so creation exponents $r-j\ge0$; with the total exponent fixed only finitely many terms act nonzero. Note $\binom{-i-1}{j}=(-1)^j\binom{i+j}{j}$, so all coefficients are integers. Normal ordering by permutation signs is well defined because creations anticommute among themselves and deletions likewise; hence skew-symmetry of the normal product. Checked.

### 2. The contraction kernel

The contraction of $\psi(z)$ (deletion part) with $\psi(w)$ (creation part) is $\sum_{r\ge0}\{a_r,c_r\}z^{-r-1}w^r=\sum_{r\ge0}z^{-r-1}w^r$, the expansion of $1/(z-w)$ in $w/z$. For $\psi_i(z),\psi_j(w)$ it is $\sum_r\binom{-r-1}{i}\binom{r}{j}z^{-r-1-i}w^{r-j}$, the termwise divided derivative. Redone:
$\partial_z^{(i)}(z-w)^{-1}=\binom{-1}{i}(z-w)^{-1-i}=(-1)^i(z-w)^{-1-i}$ and $\partial_w^{(j)}(z-w)^{-k}=\binom{k+j-1}{j}(z-w)^{-k-j}$, so with $k=i+1$ the kernel is $(-1)^i\binom{i+j}{i}(z-w)^{-(i+j+1)}$. Matches the paper.

Reversed kernel: $\partial_w^{(j)}\partial_z^{(i)}(w-z)^{-1}=(-1)^j\binom{i+j}{i}(w-z)^{-(i+j+1)}$ expanded in $z/w$, and $(-1)^j(w-z)^{-(i+j+1)}=(-1)^{i+1}(z-w)^{-(i+j+1)}$. Matches the paper's identity; i.e. the reversed kernel is minus the same rational function, expanded in the other region.

### 3. The identity `eq:crossing-field`

Write $Y_I=:A_1\cdots A_m:$, $Y_J=:B_1\cdots B_m:$ (increasing indices). Wick's theorem for a product of two normal products of linear fermion fields (classical; filled in: it follows by moving each deletion part of an $A$ past the creation parts of the $B$'s with $A^-B^+=-B^+A^-+\{A^-,B^+\}$, no contractions inside a block since each block is already normal) gives a sum over partial matchings of the sign of the permutation bringing each pair $(A_k,B_l)$ together, times the kernels, times the normal product of the unmatched fields. Paper's description agrees.

Reversed product, redone: start from $B_1\cdots B_mA_1\cdots A_m$. Passing to $A_1\cdots A_mB_1\cdots B_m$ costs $(-1)^{m\cdot m}$; then the forward permutation; then flipping each of the $k$ pairs to $(B,A)$ order costs $(-1)^k$; the unmatched fields are put into the forward final order, which is legitimate because the normal product is skew (the reorder sign is absorbed in the same permutation). Each reversed kernel is $-1$ times the forward rational kernel, giving another $(-1)^k$. So $(-1)^{m^2}Y_J(w)Y_I(z)$ is the same Wick sum with every kernel product expanded in $z/w$. Checked.

Pole orders, redone: $L=h+h'-1=\sum_Ii+\sum_Jj+m-1\ge0$, an integer. A matching with $k$ pairs has total pole order $p=\sum_{\text{matched}}(i+j)+k$, so $L-p=\sum_{\text{unmatched}}i+\sum_{\text{unmatched}}j+(m-k)-1$. For $k<m$ this is $\ge0$, so $(z-w)^L\iota(z-w)^{-p}=(z-w)^{L-p}$ is a polynomial in both expansions and the difference vanishes. For $k=m$, $p=L+1$ and the difference is $\iota_{z,w}(z-w)^{-1}-\iota_{w,z}(z-w)^{-1}=\sum_{r\ge0}z^{-r-1}w^r+\sum_{r\ge0}z^rw^{-r-1}=\sum_{s\in\mathbb Z}z^{-s-1}w^s$. Checked.

Constant $C_{IJ}$, redone: a full matching is a bijection $\sigma:I\to J$. Wick sign: from $A_1..A_mB_1..B_m$ reorder the $B$'s to $B_{\sigma(1)}..B_{\sigma(m)}$ (sign $\mathrm{sgn}\,\sigma$), then interleave (sign $(-1)^{\binom m2}$). Kernel product $(-1)^{\sum_Ii}\prod_i\binom{i+\sigma(i)}{i}(z-w)^{-(L+1)}$. Summing over $\sigma$:
$C_{IJ}=(-1)^{\binom m2+\sum_{i\in I}i}\det[\binom{i+j}{i}]_{i\in I,j\in J}$. Matches the paper exactly.

Hand checks (evidence): $I=J=\{0\}$: $L=0$, the identity is $\{\psi(z),\psi(w)\}=\delta(z,w)$, $C=1$. Correct. $I=\{1\},J=\{0\}$: $L=1$, $\{\partial_z\psi(z),\psi(w)\}=\partial_z\delta(z,w)$ and $(z-w)\partial_z\delta(z,w)=-\delta(z,w)$; formula gives $C=(-1)^{0+1}\binom11=-1$. Correct.

### 4. Formal expansions (coefficientwise justification)

The paper truncates modes at $N$, applies the finite-dimensional Wick theorem, and passes to the limit. Checked each claim: (a) a monomial $z^bw^{b'}$ of $Y_I(z)Y_J(w)$ between fixed states has intermediate energy (input) $+b'+h'$, finitely many states, so composition is a finite sum; (b) a normal block between fixed states uses deletion modes from the input and creation modes from the output, so its matrix coefficient is a Laurent polynomial, also for the unmatched two-variable normal product; (c) contracted creation modes $r$ under a $j$-fold derivative have $w$-power $r-j\ge0$, so fixing the total $w$-power (and the finitely many unmatched monomials) bounds the contracted modes; symmetrically for the reversed product with the $z$-power. Thus each coefficient is a finite sum that stabilizes in $N$, and multiplying by the polynomial $(z-w)^L$ is harmless. Because the unmatched normal product has Laurent-polynomial matrix entries, the products with $\iota_{z,w}(z-w)^{-p}$ and associativity with $(z-w)^L$ are well defined. Integrality is clear. Checked; no gap.

### 5. The two cuts and the intermediate dimensions

Coefficient $[z^{-s-1}w^s]$ with $(z-w)^L=\sum_{a=0}^L\binom La(-1)^az^{L-a}w^a$ gives, redone,
$C_{IJ}\,\mathrm{Id}=\sum_{a=0}^L\binom La(-1)^a\big([z^{-s-1-L+a}]Y_I\,[w^{s-a}]Y_J-(-1)^{m}[w^{s-a}]Y_J\,[z^{-s-1-L+a}]Y_I\big)$.
First product: $[w^{s-a}]Y_J$ shifts by $s-a+h'\le s+H$, so intermediate energy $\le E+H+s$. Second: $[z^{-s-1-L+a}]Y_I$ shifts by $-s-1-L+a+h=a-s-h'$, and $a\le L$ gives intermediate energy $\le E-s+h-1\le E+H-s$ (paper states $\le E+H-s$; filled in). Total shift is $0$ in both, consistent with the right side.

Entry $(I,J,\alpha,\beta)$ of the first term is $\sum_{a,\gamma}[\ldots]\langle\alpha|Y_I|\gamma\rangle\langle\gamma|Y_J|\beta\rangle$: one factor depends on $(I,\alpha)$, the other on $(J,\beta)$, inner index $(a,\gamma)$, so rank $\le(L+1)D(E+H+s)$ on $X_+Y_+\mid X_-Y_-$ with $(I,J,\alpha,\beta)=(X_+,X_-,Y_+,Y_-)$. Second term: factors on $(J,\alpha)$ and $(I,\beta)$, cut $X_+Y_-\mid X_-Y_+$, rank $\le(L+1)D(E+H-s)$. Cut labels agree with the theorem.

Block count: $h(I)\ge\sum_{k<m}(k+1/2)=m^2/2$, so $m\le\sqrt{2H}$ (paper's $m\le2H$ is cruder and still fine); $h,h'$ are half-integers in $(0,H]$; $L+1\le 2H$. So the number of blocks and $\max(L+1)$ are $\mathrm{poly}(H+1)$. Summing blocks (inner indices tagged by block) gives sizes $\mathrm{poly}(H+1)D(E+H\pm s)$, and the target is $C\otimes\mathrm{Id}_{D(E)}$ with $C$ indexed by the $D(H)-1$ nonempty sets of energy $\le H$. Checked.

Toy case (evidence): $H=E=1/2$, $s=0$: only $I=J=\{0\}$, the identity is $a_0c_0+c_0a_0=1$ on $\{\emptyset,\{0\}\}$; $T_+=a_0c_0$ and $T_-=c_0a_0$ are the two rank-one projections, within the bounds $D(1)=2$.

### 6. Binomial determinant, signs, unimodularity

Redone. $M_{ij}=\binom{i+j}{i}=\sum_\ell\binom i\ell\binom j\ell$ (Vandermonde, $\binom j\ell=\binom{j}{j-\ell}$), so $M=PP^{\mathsf T}$ with $P_{i\ell}=\binom i\ell$ lower unitriangular. Cauchy--Binet: $\det M[I,J]=\sum_K\det P[I,K]\det P[J,K]$. If $k_t>i_t$ for some $t$ (sorted lists), the $m-t+1$ columns $k_t,\ldots,k_m$ are supported on the $m-t$ rows $i_{t+1},\ldots,i_m$, so $\det P[I,K]=0$; hence nonzero terms have $K\le I$ and $K\le J$ componentwise, so $h(K)\le H$ and restricting $K$ to the energy downset loses nothing. $P^{[m]}$ is then square on $m$-sets of energy $\le H$; $\det P[I,I]=1$ (lower unitriangular submatrix); and $K\le I$ componentwise with $K\ne I$ implies $K<I$ lexicographically, so $P^{[m]}$ is unit lower triangular in lex order. The block is $C^{(m)}=\mathrm{diag}(\epsilon_I)P^{[m]}(P^{[m]})^{\mathsf T}$ with $\epsilon_I=(-1)^{\binom m2+\sum_Ii}$, so $\det C^{(m)}=\pm1$ and $C^{-1}$ is integral. Hand check: $I=\{0,1\},J=\{0,2\}$: $\det[[1,1],[1,3]]=2$, and Cauchy--Binet gives $K=\{0,1\}$: $1\cdot2$, $K=\{0,2\}$: $0\cdot1$, total $2$. Correct.

Applying $C^{-1}$ at $X_+$ maps $\sum C_{IJ}e_I\otimes e_J$ to $\sum_Ie_I\otimes e_I$; it acts on one side of each cut, so neither factorization grows. Result: $E_{X_+X_-}(D(H)-1)\,E_{Y_+Y_-}(D(E))=T_++T_-$ over $\mathbb Z$, and reduction to any field keeps the factorizations. Checked.

### 7. State count $\log_2D(H)\sim c\sqrt H$

Redone. $\mathcal Z(\lambda)=\sum_Ie^{-\lambda h(I)}=\prod_i(1+e^{-\lambda(i+1/2)})$, $\ln\mathcal Z$ a midpoint Riemann sum, $\sim A/\lambda$ with $A=\int_0^\infty\ln(1+e^{-x})dx=\pi^2/12$. Integration by parts: $\int_0^\infty\ln(1+e^{-x})dx=\int_0^\infty x/(e^x+1)dx$, so mean energy $\sim A/\lambda^2$. Variance $\sum x_i^2p_i(1-p_i)\le\sum x_i^2e^{-\lambda x_i}=O(\lambda^{-3})$. Upper: $D(H)\le e^{\lambda H}\mathcal Z(\lambda)$, at $\lambda=\sqrt{A/H}$ gives $\ln D(H)\le2\sqrt{AH}(1+o(1))$. Lower: at $\lambda=\sqrt{A/((1-\epsilon)H)}$ the mean is $(1-\epsilon)H(1+o(1))$, s.d. $O(H^{3/4})$, Chebyshev puts mass $1-o(1)$ on $[(1-2\epsilon)H,H]$, and on that window $1\ge e^{-\lambda(h-(1-2\epsilon)H)}$, so the count is $\ge(1-o(1))\mathcal Z e^{\lambda(1-2\epsilon)H}$, giving $\ln D(H)\ge\sqrt{AH}\,(2-3\epsilon)/\sqrt{1-\epsilon}\,(1+o(1))\to2\sqrt{AH}$. So $\log_2D(H)\sim c\sqrt H$, $c=2\sqrt A/\ln2=\pi/(\sqrt3\ln2)$. Cross-check: states of energy $h$ are partitions of $2h$ into distinct odd parts, whose count is $\exp(\pi\sqrt{N/6}(1+o(1)))$ at $N=2H$, i.e. $\exp(\pi\sqrt{H/3})$; agrees.

### 8. Parameter choice

$H=(nt/c)^2$, $E=(nu/c)^2$, $s=\lfloor\delta n^2/c^2\rfloor$. Then $E+H\pm s=(n/c)^2(S\pm\delta)+O(1)$, positive for large $n$ since $|\delta|<S$. Hence $\log_2D(E+H\pm s)=n\sqrt{S\pm\delta}+o(n)$, $\log_2(D(H)-1)=nt+o(n)$, $\log_2D(E)=nu+o(n)$, and $\log_2\mathrm{poly}(H+1)=O(\log n)=o(n)$. With $d_X=D(H)-1$, $d_Y=D(E)$ this is exactly the statement of Thm 4.1, cuts included. ($H,E$ need not be integers or half-integers; $D$ is defined for real arguments, so the paper's "Fix $H,E\ge1$" is harmless.)

## Citations used

- `\cite{Anthropic}` and `\cite{Khoruzhii}`: attribution only, in the paragraph before the theorem ("originates in work of", "gives an integral construction"). Neither is invoked in the proof; no step rests on them.
- `\cite{KacWang}`: background on free fermions / vertex superalgebras only.
- Unnamed classical inputs: Wick's theorem for free fermions (sketched in the text; standard, e.g. Kac, "Vertex algebras for beginners"), Vandermonde's identity, Cauchy--Binet, Chebyshev's inequality, Riemann-sum asymptotics. All classical.

## Issues

1. (minor/expository) Wick's theorem for two normal-ordered blocks is used with only a sketch of the sign rule; standard, filled in above.
2. (minor/expository) The reversed-product sign argument silently reorders the unmatched fields into the forward order; legitimate by skew-symmetry of the normal product, filled in.
3. (minor/expository) The bound $E-s-h'+a\le E+H-s$ needs $a\le L=h+h'-1$ and $h\le H$; not spelled out, filled in.
4. (minor) $m\le2H$ is stated; the sharp bound is $m\le\sqrt{2H}$. Either suffices.
5. (minor/expository) The $o(n)$ terms come from $\sim$ asymptotics with no explicit rate; none is needed in this unit.

No Gap found. The construction is self-contained and integral over $\mathbb Z$; the only external inputs are classical.

## Verdict

Verdict U1: Correct
