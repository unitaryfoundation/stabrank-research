# Line 13 (round 52, wave 2): one magic qubit next to $W_b$

Status: DONE. S32893 (slope of $\chi(\phi\otimes W_b)$ above $\frac12$) neither proved nor refuted, for any non-stabilizer $\phi$. PROVED for every non-stabilizer $\phi$: every term of every decomposition is classical on qubit 0 in one of three bases (axis lemma), and $\sum_T2^{-\tilde d_s}\le6(|T|-\lceil b/2\rceil)$ with no exceptional class (Theorem 3); transferred to $\psi_{3,b}$ this improves [[S32981]] and [[S32802]] (Corollary 5). PROVED reductions: a mass form of $W$-stability, weaker than [[S32869]], gives S32893 for all $\phi$, R1 and R2; its bounded-excess form, weaker than [[S32865]], gives $\gamma(3,b)-\frac b2\to\infty$ (Theorem 6). PROVED: the $\frac56$ construction exists for exactly two Clifford classes of $\phi$ (Proposition 4'); a two-row peel gains a unit at every non-layer-uniform term (Proposition 8). Cards S33120 to S33130 in `cards-13/`.

## 0 Inputs read

- Briefs `00-brief-wave2.md`, `00-brief.md`, `README.md`.
- `04-adversary.md` Sections 1.4, 2 (and 1.1 to 1.6 for context); `08-referee-04.md` on Prop 8 (Correct, new).
- Cards S32892, S32893 (`cards-04/`), S32865, S32869 (`cards-03/`); ledger S0373, S0030, S0031, S0316.
- `01-lambda3-entangled.md` Sections 1.1 to 1.6 (Theorem A, Proposition B, the functionals F1, F2).
- `writeup/wstate/main.tex` Sections 2, 3 (projection-separation, $X$-sparsity, dual certificates) and Proposition `prop:weighted`.

## 1 Claims

### 1.1 Setting

Qubit $0$ and $R=[b]$; $\phi=\alpha|0\rangle+\beta|1\rangle$ is non-stabilizer, i.e. $\alpha\beta\ne0$ and $\rho=\beta/\alpha\notin\{\pm1,\pm i\}$. $\Psi_b=\phi\otimes W_b$, $\kappa_\phi(b)=\chi(\Psi_b)$, $B=\lceil b/2\rceil$, so $\kappa_{\phi_2}=\kappa$ of [[S32892]] for $\phi_2=|0\rangle+2|1\rangle$. For a decomposition $T$ (terms $s$ with coefficients $c_s$) put $e=|T|-B$. For a vector $t$ on $\{0\}\cup R$ write $t=|0\rangle\otimes u+|1\rangle\otimes v$ and $t(\cdot,y)\in\mathbb C^2$ for its column at $y\in\mathbb F_2^b$; the $R$-support $\tilde A_t$ is the set of $y$ with $t(\cdot,y)\ne0$, and $\tilde d_t=\dim\tilde A_t$ when it is affine. $\mathrm{Aff}(b)$ is the $\mathbb F_2$-space of affine functions $\mathbb F_2^b\to\mathbb F_2$, of dimension $b+1$.

The three axes: $|Z,x\rangle=|x\rangle$, $|X,x\rangle=|0\rangle+(-1)^x|1\rangle$, $|Y,x\rangle=|0\rangle+(-1)^xi|1\rangle$ ($x\in\mathbb F_2$, unnormalized); $F_Z=X$, $F_X=F_Y=Z$ satisfy $F_\sigma|\sigma,x\rangle=|\sigma,x+1\rangle$. The six $|\sigma,x\rangle$ are the single-qubit stabilizer states. A single-qubit vector is orthogonal to some stabilizer state iff it is a stabilizer state or $0$ (its orthogonal line is then a stabilizer line). Hence every $\langle\sigma,x|P|\phi\rangle\ne0$ for every Pauli $P$, since $P\phi$ is non-stabilizer.

Fact 0 (PROVED; elementary). (1) $\kappa_\phi=\kappa_{C\phi}$ for every single-qubit Clifford $C$ (the 24 elements permute the three axes). (2) For every non-stabilizer $\phi$, $\kappa_\phi$ is nondecreasing and subadditive in $b$, so $\kappa_{\phi,\infty}=\lim_b\kappa_\phi(b)/b$ exists and lies in $[\frac12,1]$; $\kappa_\phi(b)\le2B$. (3) $\kappa_\phi(b+1)=\chi(\phi\otimes W_b+X\phi\otimes|0^b\rangle)$.

Proof. (1) Clifford on qubit 0. (2) As in [[S32892]] (restriction of one $R$-qubit; $W_{b+b'}=W_b\otimes|0\rangle+|0\rangle\otimes W_{b'}$); $\kappa\ge B$ by $\langle0|$; $\kappa\le2B$ row by row. (3) Write $W_{b+1}=|1\rangle_1|0^b\rangle+|0\rangle_1W_b$, apply $\mathrm{CNOT}_{1\to0}$, then CNOTs from the $b$ other qubits into qubit $1$; qubit $1$ becomes $|1\rangle$ on the whole (odd-weight) support and is removed (Lemma `lem:reduce` of `writeup/wstate/main.tex` is the case without qubit 0). $\square$

### 1.2 The axis lemma

Lemma 1 (PROVED). Let $s$ be a stabilizer state on $\{0\}\cup R$. There are an axis $\sigma_s\in\{X,Y,Z\}$, an affine function $\lambda_s\in\mathrm{Aff}(b)$ and a stabilizer state $r_s$ on $R$ with support $\tilde A_s$ such that
$$s(\cdot,y)=r_s(y)\,|\sigma_s,\lambda_s(y)\rangle\qquad\text{for all }y\in\mathbb F_2^b .$$
$\lambda_s$ is unique on $\tilde A_s$, and $\sigma_s$ is unique. Precisely, with $A=\operatorname{supp}u$, $D_u$ its direction space and $k=\dim A$:
- (P) $v=0$ or $u=0$: $\sigma_s=Z$, $\lambda_s$ constant, $\tilde d_s=k$.
- (EX) $u,v\ne0$, $v=\mu X^aZ^zu$ with $a\notin D_u$: $\sigma_s=Z$, $\tilde A_s=A\cup(A+a)$, $\tilde d_s=k+1$, $\lambda_s=[y\in A+a]$ on $\tilde A_s$, $r_s=u+v$.
- (EZ, Prod) $u,v\ne0$, $v=\mu X^aZ^zu$ with $a\in D_u$: then $v=\nu Z^{z'}u$ with $\nu^4=1$; $\sigma_s=X$ if $\nu=\pm1$, $Y$ if $\nu=\pm i$; $\lambda_s(y)=z'\cdot y+[\nu\in\{-1,-i\}]$; $\tilde A_s=A$, $\tilde d_s=k$, $r_s=u$.
$s$ is a product across $0\mid R$ iff $\lambda_s$ is constant on $\tilde A_s$; then $s=|\sigma_s,\lambda_s\rangle\otimes r_s$.

Proof. By [[S0373]] (1), (2), $u,v$ are zero or stabilizer states and, if both are nonzero, $v=\mu X^aZ^zu$ with $\mu^4=1$. (P) is clear. (EX): $X^aZ^zu$ is supported on $A+a$, disjoint from $A$ since $a\notin D_u$; $A\cup(A+a)$ is an affine space with $A$ as a hyperplane, so $[y\in A+a]$ is affine on it; $r_s=(\langle0|+\langle1|)s$ is a stabilizer state or zero ([[S0373]] (1) after a Hadamard), and it is nonzero. (EZ, Prod): the $X$-parts of the Lagrangian of $u$ are exactly $D_u$, so $\sigma_{(a,z_0)}u=\pm u$ for some $z_0$; then $X^aZ^z=c\,\sigma_{(a,z_0)}Z^{z+z_0}$ with $c^4=1$, and $\sigma_{(a,z_0)}Z^{z+z_0}u=\pm Z^{z+z_0}\sigma_{(a,z_0)}u=\pm Z^{z+z_0}u$. So $v=\nu Z^{z'}u$, and $s(\cdot,y)=u(y)(|0\rangle+\nu(-1)^{z'\cdot y}|1\rangle)$, which is $u(y)|\sigma_s,\lambda_s(y)\rangle$. Uniqueness: the columns are nonzero on $\tilde A_s$ and two different axes share no state up to scalar. The product criterion: $s$ is a product iff all nonzero columns are proportional. $\square$

So the classes P, Prod (products) and EX, EZ (entangled) of the slice lemma are one picture: every term is classical on qubit 0 in one of three bases, with an affine label. A single-qubit Clifford on qubit 0 permutes the axes (Hadamard exchanges EX and EZ with real $\nu$).

### 1.3 The axis tests and the charge inequality

For $\sigma\in\{X,Y,Z\}$ and $g\in\mathrm{Aff}(b)$ define the linear map $\Lambda_{\sigma,g}$ from vectors on $\{0\}\cup R$ to vectors on $R$ by
$$(\Lambda_{\sigma,g}t)(y)=\langle\sigma,g(y)|\,t(\cdot,y)\rangle .$$

Lemma 2 (PROVED). (i) $\Lambda_{\sigma,g}$ maps stabilizer states to scalar multiples of stabilizer states or to $0$. (ii) $\Lambda_{\sigma,g}\Psi_b=\sum_jw_j|f_j\rangle$ with all $w_j\in\{\langle\sigma,0|\phi\rangle,\langle\sigma,1|\phi\rangle\}$ nonzero, so $\chi(\Lambda_{\sigma,g}\Psi_b)\ge B$. (iii) $\Lambda_{\sigma,g}s=0$ iff $\sigma=\sigma_s$ and $g=\lambda_s+1$ on $\tilde A_s$. (iv) For fixed $s$, the number of $g\in\mathrm{Aff}(b)$ with $\Lambda_{\sigma_s,g}s=0$ is $2^{b-\tilde d_s}$, a fraction $2^{-\tilde d_s-1}$.

Proof. (i) Write $g(y)=c+l\cdot y$. Then $\Lambda_{\sigma,g}=(\langle\sigma,0|\otimes\mathbb 1)\,C$ with $C=F_{\sigma}^{c}\prod_{j:l_j=1}\Lambda_j(F_\sigma)$ on qubit 0, $\Lambda_j(F)$ the gate $F$ on qubit 0 controlled by qubit $j\in R$ (a CNOT or a CZ), because $\langle\sigma,0|F_\sigma^{g(y)}=\langle\sigma,g(y)|$ ($F_\sigma$ is Hermitian). $C$ is a Clifford unitary, and a stabilizer bra on one qubit maps stabilizer states to stabilizer states or $0$ (move it to $\langle0|$ by a Clifford and restrict, [[S0373]] (1)). (ii) The column of $\Psi_b$ at $f_j$ is $\phi$ and vanishes off $E_b$; the weights are nonzero by Section 1.1; a weighted $W_b$ with nonzero weights has rank at least $B$ ([[S0317]], case $k=1$; Proposition `prop:weighted` of `writeup/wstate/main.tex`). (iii) By Lemma 1, $(\Lambda_{\sigma,g}s)(y)=r_s(y)\langle\sigma,g(y)|\sigma_s,\lambda_s(y)\rangle$. If $\sigma\ne\sigma_s$ the bracket is never $0$ (states on different axes have overlap of modulus $1/\sqrt2$ after normalization) and $r_s\ne0$ on $\tilde A_s$. If $\sigma=\sigma_s$ it vanishes iff $g(y)\ne\lambda_s(y)$. (iv) Restriction $\mathrm{Aff}(b)\to\mathrm{Aff}(\tilde A_s)$ is a surjective linear map onto a space of dimension $\tilde d_s+1$; (iii) asks for one point of the target. $\square$

Theorem 3 (PROVED; the axis charge). Let $\phi$ be any non-stabilizer qubit state and $T$ any decomposition of $\phi\otimes W_b$, $e=|T|-B$. Then for each axis $\sigma$
$$\sum_{s\in T:\ \sigma_s=\sigma}2^{-\tilde d_s}\le2e,\qquad\text{hence}\qquad\sum_{s\in T}2^{-\tilde d_s}\le6e,$$
and the number $N_{\rm prod}$ of terms that are products across $0\mid R$ satisfies $N_{\rm prod}\le6e$. In particular $\kappa_\phi(b)\ge\lceil b/2\rceil+1$ for all $b\ge1$.

Proof. Fix a test $(\sigma,g)$. Applying $\Lambda_{\sigma,g}$ to $\Psi_b=\sum_sc_ss$ writes $\Lambda_{\sigma,g}\Psi_b$ as a combination of the nonzero $\Lambda_{\sigma,g}s$, which are multiples of stabilizer states (Lemma 2 (i)); by (ii) there are at least $B$ of them, so at most $e$ terms are killed. Summing over the $2^{b+1}$ tests on axis $\sigma$ and using (iv): $\sum_{\sigma_s=\sigma}2^{b-\tilde d_s}\le2^{b+1}e$. For the products: the six tests with $g$ constant are the six stabilizer bras on qubit 0; by (iii) such a test kills $s$ iff $\lambda_s$ is constant on $\tilde A_s$ (a product) and equal to $g+1$; so each product is killed by exactly one of the six and each of the six kills at most $e$. Finally every term is killed by the test $(\sigma_s,\lambda_s+1)$, so $e\ge1$. $\square$

Remarks. (1) Every term is charged, entangled or not; nothing like the Schmidt-rank-4 escape of [[S32800]] occurs, because qubit 0 has only three axes and every stabilizer state on $\{0\}\cup R$ is classical on one of them. (2) The proof uses about $\phi$ only that it is not a stabilizer state, and about $W_b$ only that every reweighting by two nonzero values on the two sides of a hyperplane has rank at least $B$. It holds verbatim for the class $\mathcal T_b$ of targets $\phi_0\otimes|0^b\rangle+\sum_j\phi_j\otimes|f_j\rangle$ with every $\phi_j$ ($j\ge1$) non-stabilizer and $\phi_0$ arbitrary, with $B=\lceil b/2\rceil$ (Proposition `prop:weighted` covers the point mass at $0$). (3) On the block decomposition of $\phi_2\otimes W_{3l}$ ([[S32892]]): $l$ terms $|X,0\rangle\otimes u_B$ and $l$ terms $|1\rangle\otimes w_B$ with $\tilde d=2$, $\frac l2$ point pairs with $\tilde d=1$; $\sum2^{-\tilde d}=\frac34l$ against $6e=6l$. (4) $T$ may be any finite family of stabilizer states (repetitions allowed) with $\Psi_b$ in its span; the proof only counts the nonzero images.

### 1.4 Consequences inside classes (every non-stabilizer $\phi$)

Corollary 4 (PROVED). Let $T$ decompose $\phi\otimes W_b$.
(a) (Products.) If every term is a product across $0\mid R$, then $|T|\ge\frac65B$: slope at least $\frac35$ in this class.
(b) (Bounded dimension.) If every entangled term has $\tilde d_s\le d$, then $|T|\le6e(1+2^d)$, so $|T|\ge\frac{K}{K-1}B$ with $K=6(1+2^d)$: slope at least $\frac12\cdot\frac K{K-1}>\frac12$.
(c) (One axis.) If all terms lie on one axis and have $\tilde d_s\le d$, then $|T|\ge\frac{K}{K-1}B$ with $K=2^{d+1}$.
(d) (Small cells.) $\kappa_\phi(1)=\kappa_\phi(2)=2$ and $\kappa_\phi(3)\in\{3,4\}$ for every non-stabilizer $\phi$, with $\kappa_\phi(3)=3$ for the harmonic $\phi$ of Proposition 4' (in particular $\kappa_{\phi_2}(3)=3$).

Proof. (a) $|T|=N_{\rm prod}\le6e=6(|T|-B)$. (b) $N_E2^{-d}\le\sum_T2^{-\tilde d_s}\le6e$ and $N_{\rm prod}\le6e$. (c) The per-axis bound $\sum2^{-\tilde d_s}\le2e$. (d) Theorem 3 gives $\kappa_\phi(b)\ge B+1$, and $\kappa_\phi(b)\le2B$; Proposition 4' with $l=1$. $\square$

Proposition 4' (PROVED; which $\phi$ have the $\frac56$ construction). Call $\phi$ harmonic if $\phi=X+Z$ with $X$, $Z$, $X-Z$ nonzero multiples of single-qubit stabilizer states; equivalently $[\phi]\in\mathbb{CP}^1$ is the harmonic conjugate of a stabilizer point $[X-Z]$ with respect to two other stabilizer points $[X],[Z]$. For harmonic $\phi$,
$$\phi\otimes W_{3l}=\sum_{j=1}^l\bigl(X\otimes u_{B_j}+Z\otimes w_{B_j}\bigr)-(X-Z)\otimes\sum_{j=1}^l|f_{B_j}\rangle,$$
so $\kappa_\phi(3)=3$ and $\kappa_\phi(3l)\le2l+\lceil l/2\rceil$, slope at most $\frac56$. Up to single-qubit Cliffords there are exactly two harmonic classes: Bloch vectors $\frac15(4,0,3)$ (the orbit of $\phi_2$: $X=|0\rangle+|1\rangle$, $Z=|1\rangle$) and $\frac13(2,2,1)$ (the orbit of $|0\rangle+(1+i)|1\rangle$; an instance is $2|0\rangle+(1-i)(|0\rangle+|1\rangle)$, with $X-Z=(1+i)(|0\rangle+i|1\rangle)$).

Proof. On a block, $u_B=\delta_B+f_B$, $w_B=\delta_B-f_B$; the $\delta_B$-coefficient is $X+Z=\phi$ and the $f_B$-coefficient is $X-Z-(X-Z)=0$. The junk $(X-Z)\otimes\sum_j|f_{B_j}\rangle$ has rank $\lceil l/2\rceil$ (pairs of points). Conversely, if $\phi\otimes\delta_B=X\otimes u_B+Z\otimes w_B+J\otimes f_B$ with $X,Z,J$ multiples of stabilizer states, comparing coefficients gives $X+Z=\phi$ and $J=Z-X$, so $\phi$ is harmonic: this block scheme works exactly for harmonic $\phi$. Harmonic conjugation is Clifford-invariant, and the rotation group of the octahedron is transitive on its $12$ edges; antipodal pairs $[X],[Z]$ give stabilizer conjugates. For the edge $\{|0\rangle,|+\rangle\}$ (ratios $0,1$) the conjugate of ratio $t$ is $t/(2t-1)$; the other four vertices $t=\infty,-1,i,-i$ give $\frac12,\frac13,\frac{2\mp i}5$, and the edge stabilizer (the half-turn exchanging the two endpoints) exchanges $\infty\leftrightarrow-1$ and $i\leftrightarrow-i$. The Bloch vectors are $\frac15(4,0,3)$, $\frac15(4,0,3)$ up to symmetry, and $\frac13(2,\mp1,2)$. $\square$

So the known $\frac56$ upper bound is special to two Clifford classes; for other $\phi$ (e.g. the $T$ state, Bloch $\frac1{\sqrt2}(1,1,0)$) the best construction I know is the trivial $2\lceil b/2\rceil$. A uniform lower bound must be consistent with $\frac56$ on these two classes.

### 1.5 Transfer to $\psi_{3,b}$

Corollary 5 (PROVED). Let $T$ be any family of stabilizer states on $L\cup R$ with $\psi_{3,b}=W_3\otimes W_b$ in its span, $e=|T|-\lceil b/2\rceil$, and let $\tilde d_s$ be the dimension of the projection of $\operatorname{supp}s$ to $\mathbb F_2^R$. Then
$$\sum_{s\in T}2^{-\tilde d_s}\le6e .$$
If $T\subseteq\mathcal D(3,b)$ and $k_s$ is the slice dimension ([[S32891]]), then $\tilde d_s\le k_s+2$ and $\sum_{s\in T}2^{-k_s}\le24e$.

Proof. Let $M=(\langle+|_1\otimes\langle1|_3)\,V\,\Pi$ on $L$, with $\Pi=\frac12(\mathbb 1+X_1X_2)$, $V$ and the unnormalized $\langle+|=\langle0|+\langle1|$ as in [[S32892]]: $V\Pi W_3=(|0\rangle+|1\rangle)\otimes\frac12\phi_2\otimes|1\rangle$, so $M\psi_{3,b}=\phi_2\otimes W_b$ with qubit 2 of $L$ playing qubit 0. $M$ acts on $L$ only and maps stabilizer states to stabilizer states or $0$; so $(Ms)(\cdot,y)=0$ whenever $s(\cdot,y)=0$, and $\tilde d_{Ms}\le\tilde d_s$. Let $T'=\{Ms:Ms\ne0\}$ (as a family), $e'=|T'|-B\le e$. Theorem 3 (Remark 4) gives $\sum_{T'}2^{-\tilde d_{Ms}}\le6e'$, and the $e-e'$ terms killed by $M$ contribute at most $1$ each. So $\sum_T2^{-\tilde d_s}\le6e'+(e-e')\le6e$. For $s\in\mathcal D(3,b)$ the support lies over the plane $P$, its fibres are cosets of $D_s$, so its dimension, and that of its $R$-projection, is at most $k_s+2$. $\square$

This improves [[S32981]] (b) ($\sum_T2^{-k_s}\le67.2e$) to $24e$, and [[S32802]] (iii) ($\sum_{T_4}2^{-\tilde d_s}\le14e$, Schmidt-rank-4 terms only) to $6e$ over all terms. It does not replace [[S32800]] (Theorem A), which charges Schmidt-rank-$\le2$ terms at a rate independent of dimension.

### 1.6 Reductions: $W$-stability gives S32893 for every $\phi$, hence R1 and R2

Two statements about $W$ alone, weaker than [[S32869]] and [[S32865]] (OPEN):
- (WM) There are $\epsilon,\eta>0$, $m_0$ such that for $m\ge m_0$ every family $S$ of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le(\frac12+\epsilon)m$ has $\sum_{t\in S}2^{-\dim\operatorname{supp}t}\ge\eta m$.
- (WM$_\infty$) For every $K$, $\min\{\sum_{t\in S}2^{-\dim\operatorname{supp}t}:\ W_m\in\operatorname{span}S,\ |S|\le\frac m2+K\}\to\infty$ as $m\to\infty$.
[[S32869]] implies (WM) with $\eta=\beta2^{-w}$; [[S32865]] implies (WM$_\infty$), since $\beta_Km2^{-w_K}\to\infty$.

Theorem 6 (PROVED; reductions). (a) (WM) implies $\kappa_\phi(b)\ge(\frac12+\min(\epsilon,\frac\eta{12}))\,b$ for $b\ge m_0$ and every non-stabilizer $\phi$; hence $\lambda(3)\ge\frac12+\min(\epsilon,\frac\eta{12})$ and $\liminf_n\chi(D^n_2)/n\ge\frac12+\min(\epsilon,\frac\eta{12})$ (R1 and R2). (b) (WM$_\infty$) implies $\kappa_\phi(b)-\frac b2\to\infty$ for every non-stabilizer $\phi$; hence $\gamma(3,b)-\frac b2\to\infty$ and $\chi(D^n_2)-\frac n2\to\infty$. (c) In particular [[S32869]] gives R1 with $\lambda(3)\ge\frac12+\min(\epsilon,\beta2^{-w}/12)$, and [[S32865]] gives $\chi(D^n_2)-\frac n2\to\infty$.

Proof. Let $T$ decompose $\phi\otimes W_b$. Contracting with $\langle0|$ (a stabilizer bra, $\langle0|\phi\rangle=\alpha\ne0$) gives the family $S=\{u_s\ne0\}$ with $W_b\in\operatorname{span}S$ and $|S|\le|T|$. By Lemma 1, $\tilde A_s\supseteq\operatorname{supp}u_s$ has dimension at most $\dim\operatorname{supp}u_s+1$, so $\sum_{s\in T}2^{-\tilde d_s}\ge\frac12\sum_{t\in S}2^{-\dim t}$. (a) If $|T|\le(\frac12+\epsilon)b$, (WM) and Theorem 3 give $\frac12\eta b\le6e$, so $|T|\ge B+\frac\eta{12}b$. Then $\gamma(3,b)\ge\kappa_{\phi_2}(b)$ ([[S32892]]) and $\chi(D^n_2)\ge\gamma(3,n-3)$ ([[S0320]]). (b) Fix $K$. If $|T|\le\frac b2+K$ then $e\le K$ and $\frac12\sum_S2^{-\dim t}\le6K$, false for $b$ large by (WM$_\infty$). So $\kappa_\phi(b)>\frac b2+K$ eventually; then $\gamma(3,b)-\frac b2\to\infty$ and $\chi(D^n_2)-\frac n2\ge\gamma(3,n-3)-\frac{n-3}2-\frac32\to\infty$. (c) From the two implications above. $\square$

Comparison. The coordinator's SKETCH (brief of wave 2, line 10 checks it) derives R1 from [[S32869]] through [[S32800]] and [[S32802]], with $\min(\epsilon,\beta/(11.2+56\cdot2^w))$. Theorem 6 uses only [[S32892]], the slice lemma and Theorem 3, needs only the weaker (WM), and gives $\beta/(12\cdot2^w)$. The direct route through Corollary 5 (contract $\psi_{3,b}$ with $\langle e_1|_L$, $\tilde d_s\le\dim s_{e_1}+3$) gives $\eta/48$.

Proposition 7 (PROVED; $\kappa_\phi$ is a stability question). $\kappa_{\phi,\infty}>\frac12$ holds iff (TWM$_\phi$): there are $\epsilon,\eta>0$ such that every decomposition $T$ of $\phi\otimes W_b$, $b\ge b_0$, with $|T|\le(\frac12+\epsilon)b$ has $\sum_{s\in T}2^{-\tilde d_s}\ge\eta b$.

Proof. If (TWM$_\phi$), Theorem 3 gives $e\ge\eta b/6$ for such $T$. Conversely $\kappa_\phi$ is subadditive, so $\kappa_\phi(b)\ge\kappa_{\phi,\infty}b$ for every $b$ (Fekete), and for $\epsilon<\kappa_{\phi,\infty}-\frac12$ the hypothesis of (TWM$_\phi$) is never met. $\square$

So S32893 is equivalent to a stability statement for pairs of decompositions of $W_b$ (the two rows, related termwise by Paulis and phases), and it follows from the one-row statement (WM). A counterexample to S32893 must have, for every fixed $d$, all but $o(b)$ terms of $R$-dimension above $d$ (Theorem 3), and all but $o(b)$ terms entangled across $0\mid R$.

### 1.7 The two-row peel

The proof of $\chi(W_n)=\lceil n/2\rceil$ ([[S0030]], [[S0031]]) runs on two rows without change, and it shows where a second unit could come from.

Proposition 8 (PROVED). Let $\mathcal T_n$ be as in Remark (2) of Theorem 3 and $h(n)=\min_{\Psi\in\mathcal T_n}\chi(\Psi)$. (a) $h(n)\ge\min\bigl(2n,1+h(n-2)\bigr)$, which with Theorem 3 gives only $h(n)\ge\lceil n/2\rceil+1$. (b) Call a peel step good if it lands in $\mathcal T_{n-1}$. For $\Psi\in\mathcal T_n$, a decomposition $T$, and any sequence of peel steps ending at a stage $n_f\ge1$, $|T|\ge\lceil n/2\rceil+1+g$, where $g$ is the number of good steps taken from an even stage. (c) For $\Psi=\phi\otimes W_b$: a term $s$ admits a good first step (one killing $s$) if either the direction space of $\tilde A_s$ contains some $f_n$, or $\tilde A_s$ contains two layer points $f_k,f_n$ whose columns satisfy $s(\cdot,f_k)\ne\pm s(\cdot,f_n)$. Hence if $b$ is even and some term of $T$ has two layer columns that are not equal up to sign, then $|T|\ge B+2$.

Proof. (a) If every term has $R$-support a single point, each column $f_j$ needs two terms ($\phi_j$ is not a stabilizer state), so $|T|\ge2n$. Otherwise some $s$ has $q\in L_s$ with $R$-part $a_R$ of its $X$-part nonzero; say $a_n=1$, $\bar a=a_R+f_n$. By (P1) of `writeup/wstate/main.tex`, $\Pi=\Pi_{\epsilon\sigma_q}$ kills $s$ for one sign. Write $\sigma_q=Q_0\otimes Q_R$ with both factors Hermitian Paulis. The only point of $E_n\cup\{0\}$ with $y_n=1$ is $f_n$, so
$$(\Pi\Psi)|_{y_n=0}=\tfrac12\bigl(\Psi_{n-1}+\epsilon\theta\,Q_0\phi_n\otimes|\bar a\rangle\bigr),\qquad\theta=i^{a_R\cdot b_R}(-1)^{b_n},$$
$\Psi_{n-1}$ the part of $\Psi$ on $E_{n-1}\cup\{0\}$. As in Lemma `lem:xsparse`: if $\bar a=0$ the result is in $\mathcal T_{n-1}$; if $\bar a=f_k$ restrict $y_k=0$, if $|\bar a|\ge2$ restrict $y_p=0$ with $\bar a_p=1$; in both cases the result is in $\mathcal T_{n-2}$ (up to the factor $\frac12$), and $\mathcal T_{n-1}$ restricts into $\mathcal T_{n-2}$. Restrictions and $\Pi$ map stabilizer states to stabilizer states or $0$.
(b) Put $E=|T|-\lceil n/2\rceil$. A step gives $T'$ with $|T'|\le|T|-1$. Landing in $\mathcal T_{n-1}$: $E'\le E-1$ if $n$ is even, $E'\le E$ if $n$ is odd. Landing in $\mathcal T_{n-2}$: $E'\le E$. At the end $E\ge1$ by Theorem 3 (class $\mathcal T$, any $n\ge1$).
(c) Case $\bar a=0$: lands in $\mathcal T_{b-1}$. Case $\bar a=f_k$: the new column at $f_k$ is $\frac12(\phi+\epsilon\theta Q_0\phi)$. If $\theta=\pm i$, then $\frac1{\sqrt2}(\mathbb 1\pm iQ_0)$ is a Clifford unitary (a scalar if $Q_0=\mathbb 1$), the column is non-stabilizer, and we land in $\mathcal T_{b-1}$ with no second restriction. So we need $q\in L_s$ with $X$-part $(a_0,f_k+f_n)$ and $b_k+b_n$ odd. Evaluating $\sigma_qs=\eta s$ at the column $f_k$ with (eq:weyl) gives
$$s(\cdot,f_k)=\pm\,i^{b_k+b_n}\,Q_0\,s(\cdot,f_n),\qquad Q_0=\sigma_{(a_0,b_0)}.$$
Write $c_k,c_n$ for the two columns, stabilizer vectors on one axis $\sigma_s$ with $|c_k|=|c_n|$, so $c_k=\gamma c_n$ or $c_k\perp c_n$, $\gamma^4=1$. If $c_k=\pm ic_n$: some $q$ with $X$-part $(a_0,f_k+f_n)$ lies in $L_s$ (the $X$-parts of $L_s$ are the directions of $\operatorname{supp}s$, which contains points over $f_k$ and $f_n$), and any such $q$ has $Q_0c_n\propto c_n$ (else $Q_0c_n\perp c_n$ while $c_k\propto c_n$), so the display forces $b_k+b_n$ odd. If $c_k\perp c_n$: for $\sigma_s=Z$ the support is a graph, $(1,f_k+f_n)$ is the only admissible $X$-part, and since $(1,0)$ is not a direction of $\operatorname{supp}s$ some $b'\perp\operatorname{dir}(\operatorname{supp}s)$ has $b'_0=1$, hence $b'_k+b'_n=1$; replacing $b$ by $b+b'$ flips the parity. For $\sigma_s\in\{X,Y\}$ both $X$-parts $(0,f_k+f_n)$, $(1,f_k+f_n)$ occur and they differ by the element with $X$-part $(1,0)$, which is $\sigma_s\otimes Z^{z'}$ up to sign with $z'$ the twist of Lemma 1 (conjugate $\sigma_s\otimes\mathbb 1$ by the CZs that create the twist); $c_k\perp c_n$ means $z'_k\ne z'_n$, so the two parities differ and one is odd. Then (b) with $n=b$ even. $\square$

Remark. In an optimal decomposition every term is $Z_R$-odd ([[S0316]]: $\Psi_b$ is fixed by $Z^{\mathbf 1_R}$ up to sign), so its $R$-support lies in the odd-weight strings and the first case of (c) does not occur. Call $T$ layer-uniform if every term has all its layer columns $s(\cdot,f_j)$, $f_j\in\tilde A_s$, equal up to sign; on the layer such a term acts as a product $\tau_s\otimes\ell_s$ with $\tau_s$ one of the six stabilizer states. By (c), at even $b$ every decomposition with $B+1$ terms is layer-uniform. The block decomposition of [[S32892]] is layer-uniform (columns $|X,0\rangle$, resp. $|1\rangle$, with coefficient $+1$ at all layer points; the point pairs miss the layer), so none of its first steps is good. To get slope from (b) one would need good steps at a positive fraction of the even stages of some peel; I could not force them (Section 2).

### 1.8 One axis: cut decompositions of $W_b$

Proposition 9 (PROVED; reformulation). Terms $s$ of axis $Z$ with data $(r_s,\lambda_s)$ of Lemma 1 decompose $\phi\otimes W_b$ with coefficients $c_s$ iff
$$\sum_sc_s\,r_s\mathbf 1_{\{\lambda_s=0\}}=\alpha W_b\qquad\text{and}\qquad\sum_sc_s\,r_s\mathbf 1_{\{\lambda_s=1\}}=\beta W_b .$$
Then $\{r_s\}$ decomposes $(\alpha+\beta)W_b$, and each half-family $\{r_s\mathbf 1_{\{\lambda_s=x\}}\}$ (restrictions to affine hyperplanes, or the whole term, or nothing) decomposes a nonzero multiple of $W_b$, the two multiples having the non-stabilizer ratio $\rho$. A general decomposition is three such families, one per axis, with $|\sigma,x\rangle$ in place of $|x\rangle$.

Proof. Read off the two components of $\sum_sc_sr_s(y)|\lambda_s(y)\rangle=\phi\,W_b(y)$; the restriction of a stabilizer state to an affine hyperplane is a stabilizer state or $0$. $\square$

So a one-axis decomposition is a decomposition of $W_b$ whose terms are cut by hyperplanes so that the two halves add up to two prescribed multiples of $W_b$. In this language Theorem 3 on one axis says: the cuts can be "undone" by a test $g$ only rarely, $\sum_s2^{-\tilde d_s}\le2e$.

## 2 Obstruction

What is proved: for every non-stabilizer $\phi$ every term of every decomposition of $\phi\otimes W_b$ is charged at rate $2^{-\tilde d_s}$ (Theorem 3), with no exceptional class. So everything reduces to the regime where almost all terms have unbounded $R$-dimension. Theorem 3 is an upper bound on the low-dimensional mass $\sum_s2^{-\tilde d_s}$. The slope needs a lower bound on it, and that is a statement about how $W_b$ can be built from high-dimensional pieces whose junk cancels. Heuristically (not a theorem), no functional of the kinds used here (Cliffords, Pauli projections, stabilizer bras on qubit 0 or on $R$) sees that cancellation: each one kills a high-dimensional term with probability about $2^{-\tilde d}$, and the two-row peel (Proposition 8) gains only at non-layer-uniform terms.

The smallest precise open statements that would finish (Theorem 6, Proposition 7; (O2) implies (O3), and (O1) is the bounded-excess analogue of (O2)):

(O1) (WM$_\infty$, S33123) For each $K$, decompositions of $W_m$ with at most $\frac m2+K$ terms have $\sum2^{-\dim}\to\infty$. Gives $\kappa_\phi(b)-\frac b2\to\infty$ for all $\phi$, $\gamma(3,b)-\frac b2\to\infty$ and $\chi(D^n_2)-\frac n2\to\infty$. Implied by [[S32865]].

(O2) (WM, S33122) Decompositions of $W_m$ with at most $(\frac12+\epsilon)m$ terms have $\sum2^{-\dim}\ge\eta m$. A statement about $W$ alone, implied by [[S32869]] and strictly weaker in form (mass instead of a count of bounded-dimension terms). Gives S32893 for every non-stabilizer $\phi$, R1 and R2.

(O3) (TWM$_\phi$, equivalent to S32893 by Proposition 7) the same mass bound for the two rows jointly, i.e. only for pairs of decompositions of $W_b$ related termwise by a Pauli and a phase. The two-row structure is the only extra input over (O2); I found no way to use it beyond Theorem 3. Partial evidence that it bites: the pairings and the $W_4$-blocks are twist-rigid (if every term $u$ of either is replaced by $\nu_uZ^{z_u}u$ and the sum is still a multiple $\rho W$, then $\rho^4=1$), but I have no general statement.

## Hand-back

File `attacks/round52-first-rungs/13-magic-qubit-W.md`; cards in `cards-13/` (S33120 to S33130; S33131 to S33149 unused). S32893 stays open, for every $\phi$.

- PROVED (S33120; Lemma 1, Lemma 2, Theorem 3). Let $\phi$ be any non-stabilizer qubit and $T$ any decomposition of $\phi\otimes W_b$, $e=|T|-\lceil b/2\rceil$.
  - Every term is classical on qubit 0 in the $X$, $Y$ or $Z$ basis, with an affine label in $y$.
  - Tests: contract qubit 0 with $\langle\sigma,g(y)|$, $g$ affine. Each test maps the target to a weighted $W_b$, so it kills at most $e$ terms, and it kills a term with probability $2^{-\tilde d_s-1}$ on the term's axis.
  - Hence $\sum_T2^{-\tilde d_s}\le6e$, at most $6e$ product terms, and $\chi(\phi\otimes W_b)\ge\lceil b/2\rceil+1$. Unlike $W_3\otimes\phi$ ([[S32800]]), no class of terms escapes.
  - Corollaries: product decompositions need $\frac65\lceil b/2\rceil$ terms; bounded-dimension classes have slope above $\frac12$.
- PROVED (S33121): for every decomposition of $\psi_{3,b}$, $\sum_T2^{-\tilde d_s}\le6e$ over all terms. Over $\mathcal D(3,b)$, $\sum_T2^{-k_s}\le24e$. This improves [[S32981]] ($67.2e$) and [[S32802]] ($14e$, $T_4$ only).
- PROVED reductions (S33127, S33128, with S33124, S33125).
  - (WM, S33122): every family spanning $W_m$ with at most $(\frac12+\epsilon)m$ states has $\sum2^{-\dim}\ge\eta m$. It is implied by [[S32869]].
  - (WM) gives $\chi(\phi\otimes W_b)\ge(\frac12+\min(\epsilon,\frac\eta{12}))b$ for every $\phi$, hence $\lambda(3)>\frac12$ (R1) and R2. This is a shorter route from [[S32869]] to R1 than the wave-2 SKETCH, with constant $\beta2^{-w}/12$.
  - The bounded-excess form (S33123, implied by [[S32865]]) gives $\chi(\phi\otimes W_b)-\frac b2\to\infty$, $\gamma(3,b)-\frac b2\to\infty$ and $\chi(D^n_2)-\frac n2\to\infty$.
  - Proposition 7: S32893 is equivalent to the same mass bound for the two rows jointly.
- PROVED (S33130): the $\frac56$ block construction works exactly when $\phi=X+Z$ with $X$, $Z$, $X-Z$ stabilizer multiples. Up to Cliffords there are two such classes: Bloch $\frac15(4,0,3)$ ($\ni|0\rangle+2|1\rangle$) and $\frac13(2,2,1)$ ($\ni|0\rangle+(1+i)|1\rangle$, new). For other $\phi$, e.g. the $T$ state, I know nothing below $2\lceil b/2\rceil$.
- PROVED (S33129): two-row peel.
  - At even $b$, a term with two layer columns not equal up to sign forces $|T|\ge\lceil b/2\rceil+2$.
  - Along any peel, the excess drops at each such good step taken from an even stage.
  - So excess-one decompositions are layer-uniform, as the block decomposition is.
- OPEN, smallest statements: (WM) S33122, and its bounded-excess form S33123, both about $W$ alone; S33126 (all $\phi$). The missing ingredient is a lower bound on low-dimensional mass, i.e. junk cancellation, not another charging functional.
