# Line 17: fresh attack on R1 (unanchored)

Status: R1 NOT reached. Four PROVED results by methods that never count killed terms (global span arguments: rationality, symmetry, pencils), one PROVED class result, and one new open statement that every magic-qubit route to R1 must pass through.

Ids used: S33340–S33345. Proposed cards: `cards-17/`.

## 0 Inputs read

- `00-brief.md`; from `README.md` only the result statements (S32800, S32802, S32803, S32806, S32892, S32893, S32940 and the list of open statements). No route file 01–13 was opened.
- Cards: S0030, S0031, S0311, S0316, S0317, S0318, S0319, S0320, S0321, S0323, S0326, S0345, S0350, S0363, S0364, S0366, S0367, S0368, S0373; found by search: S0335, S0380, S1663, S1664.

Notation. $g_m=\mathbf 1\{y\in\mathbb F_2^m:|y|\le1\}$ and $\gamma(3,b)=\chi(g_2\otimes g_{b-1})$ ([[S0326]]). $\theta_t=|0\rangle+t|1\rangle$. $\mu_4=\{\pm1,\pm i\}$, $K=\mathbb Q(\zeta_8)$. For a subspace $U$, $\chi_{\rm sub}(U)$ is the least $r$ such that $U$ lies in the span of $r$ stabilizer states.

## 1 Claims

### 17.1 The two-term decompositions of $g_2$ (PROVED)

**Lemma 17.1.** Up to the order of the terms and rescaling each term, $g_2=(1,1,1,0)$ (coordinates $00,01,10,11$) has exactly six decompositions into two stabilizer states:
D1 $(1,1,1,1)-|11\rangle$; D2 $(1,1,1,-1)+|11\rangle$; D3 $\frac12(1,1,1,1)+\frac12(1,1,1,-1)$; D4 $(|00\rangle+|01\rangle)+|10\rangle$; D5 $(|00\rangle+|10\rangle)+|01\rangle$; D6 $|00\rangle+(|01\rangle+|10\rangle)$.

*Proof.* Write $g_2=as+s'$ with $s$ normalised to $s(x_0)=1$ at the first point $x_0$ of its support. Two-qubit stabilizer states have support $1$, $2$ or $4$ (a flat), with unimodular phase ratios in $\mu_4$, and on support $4$ they are $(1,\alpha,\beta,\pm\alpha\beta)$ with $\alpha,\beta\in\mu_4$.

(i) $|{\rm supp}\,s|=1$. $s=|11\rangle$: $(1,1,1,-a)$ is a stabilizer state iff $a=\pm1$ (D1, D2). $s=|00\rangle$: $(1-a,1,1,0)$ has support $3$ unless $a=1$ (D6). $s=|01\rangle$ or $|10\rangle$: likewise only $a=1$ (D5, D4).

(ii) $|{\rm supp}\,s|=2$. On $\{01,10\}$: $(1,1-a,1-a\alpha,0)$; support $\{00\}$ needs $a=\alpha=1$ (D6); support $\{00,x\}$ needs $|1-\bar\alpha|=1$, false for $\alpha\in\mu_4$. On $\{00,01\}$ or $\{00,10\}$: only $a=\alpha=1$ (D4, D5), the alternative again needs $|1-\bar\alpha|=1$. On $\{00,11\}$, $\{01,11\}$, $\{10,11\}$: the residual keeps two of the points $00,01,10$ and acquires $11$, so it has full support, which forces $|1-a|=|a|=1$, $a=e^{\pm i\pi/3}$, and a phase ratio $e^{\mp i\pi/3}\notin\mu_4$.

(iii) $|{\rm supp}\,s|=4$, $s=(1,\alpha,\beta,\gamma)$. If the residual has support $1$ it is case (i). Support $2$ is impossible: it needs two of $1-a,1-a\alpha,1-a\beta$ to vanish, so $a\in\mu_4$ and the third entry has modulus in $\{\sqrt2,2\}$ while the $11$ entry has modulus $1$. Full support needs $|1-a|=|1-a\alpha|=|1-a\beta|=|a|$, so ${\rm Re}\,a={\rm Re}\,a\alpha={\rm Re}\,a\beta=\frac12$; with $a=\frac12+iy$ this allows $\alpha,\beta\in\{1,\pm i\}$, $y$ forced to $\mp\frac12$ when a $\pm i$ occurs. For $\alpha=\beta=1$ the residual $(1-a)(1,1,1,-a\gamma/(1-a))$ is a stabilizer state iff $a/\bar a=\pm1$, i.e. $a=\frac12$ (D3). For $(\alpha,\beta)=(1,i)$, $a=\frac{1-i}2$: residual $\frac{1+i}2(1,1,-i,\mp1)$, whose last entry should be $\pm(-i)$; not a stabilizer state. For $(i,i)$: residual $\frac{1+i}2(1,-i,-i,\mp i)$, last entry should be $\pm1$; no. The remaining cases are complex conjugates or the qubit swap of these. $\square$

### 17.2 The magic qubit at $b=3$ (PROVED)

**Proposition 17.2.** For $t\notin\mu_4\cup\{0\}$, $\chi(\theta_t\otimes W_3)\ge3$, while $\chi(W_3)=2$. At $t=2$ equality holds: $\theta_2\otimes g_2=(|0\rangle+|1\rangle)\otimes(1,1,1,1)-|0\rangle\otimes|11\rangle+|1\rangle\otimes(1,1,1,-1)$.

*Proof.* The parity circuit of [[S0326]] on $R$ gives $\chi(\theta_t\otimes W_3)=\chi(\theta_t\otimes g_2)$. By the slice lemma [[S0373]](4) with slices $g_2$ and $tg_2$, rank $2$ needs a two-term decomposition $g_2=c_1u_1+c_2u_2$ (one of D1–D6) and $\mu_j\in\mu_4\cup\{0\}$, Paulis $P_j$, with $c_1\mu_1P_1u_1+c_2\mu_2P_2u_2=tg_2$. Both $\mu_j\ne0$, since $tg_2$ is not a stabilizer state. A Pauli preserves the support size and the direction of a two-point support, and maps a full-support state to a full-support state with entries of one modulus. D1, D2: the full-support image has nonzero entries at all four points, so the one-point image must sit at $11$ and $t=\pm\mu_1\in\mu_4$. D3: cancellation at $11$ forces $\mu_2=\pm\mu_1$, and then the $00$ entry is in $\{0,\pm\mu_1\}$. D4, D5, D6: the two-point image (direction $01$, $10$, resp. $11$) and the one-point image must cover $\{00,01,10\}$ without touching $11$, which fixes them as the original supports, and then $t=\pm\mu_1$. In all cases $t\in\mu_4$. The identity at $t=2$ is checked slice by slice: slice $0$ is $(1,1,1,1)-|11\rangle=g_2$, slice $1$ is $(1,1,1,1)+(1,1,1,-1)=2g_2$. $\square$

So the magic qubit costs one term at $b=3$, and $\gamma(3,3)=3$ ([[S0321]]) is consistent with [[S32892]]. The identity at $t=2$ works because $2=2\lambda-\mu$ with $\lambda=1$, $\mu=0$: a rational coincidence that a generic $t$ does not have (17.3).

### 17.3 The generic magic qubit and the pencil of decompositions (PROVED)

Let $\sigma(b)=\chi_{\rm sub}(\mathbb C^2\otimes W_b)$, the least number of stabilizer states on $1+b$ qubits whose span contains both $|0\rangle\otimes W_b$ and $|1\rangle\otimes W_b$.

**Theorem 17.3.** (a) $\chi(\theta_t\otimes W_b)\le\sigma(b)$ for every $t\in\mathbb C$, with equality for every $t\notin K$ and every $b$ simultaneously.
(b) $\sigma$ is nondecreasing and subadditive, so $\lambda_{\rm gen}=\lim_b\sigma(b)/b=\inf_b\sigma(b)/b$ exists, and $\frac12\le\lambda_{\rm gen}\le1$.
(c) $\sigma(b)\ge\lceil b/2\rceil+1$ for $b\ge1$.
(d) (alignment) If $s_1,\dots,s_r$ span a space containing $\mathbb C^2\otimes W_b$ and $r=\lceil b/2\rceil+e$, then for each of the six stabilizer qubit states $y$ at most $e$ of the $s_j$ have the form $y\otimes w$. Hence at least $r-6e$ of them have Schmidt rank $2$ across $L\,|\,R$.
(e) For every $b$, $\chi((|0\rangle+2|1\rangle)\otimes W_b)\le\sigma(b)$; so if the slope of [[S32893]] exceeds $\frac12$, then $\lambda_{\rm gen}>\frac12$.

*Proof.* (a) If $V$ is a span of $\sigma(b)$ stabilizer states containing $\mathbb C^2\otimes W_b$, it contains $\theta_t\otimes W_b$ for every $t$. Conversely let $V$ be spanned by $r$ stabilizer states with $\theta_t\otimes W_b=x+ty\in V$, $x=|0\rangle W_b$, $y=|1\rangle W_b$. If $x+\tau y\in V$ for two values of $\tau$, then $x,y\in V$ and $r\ge\sigma(b)$. Otherwise $t$ is the only solution. Write $V$ as the column space of a matrix $B$ with entries in $K$ (stabilizer states have coordinates in $K$). The set of $(\lambda,\tau)$ with $B\lambda=x+\tau y$ is an affine space cut out by linear equations over $K$; it is nonempty, so it has a $K$-rational point, and its $\tau$-coordinate is the unique solution $t$. So $t\in K$. Hence for $t\notin K$ every span containing $\theta_t\otimes W_b$ has at least $\sigma(b)$ terms.

(b) Restricting the last qubit to $0$ maps $\mathbb C^2\otimes W_b$ onto $\mathbb C^2\otimes W_{b-1}\otimes|0\rangle$ and stabilizer states to stabilizer states or $0$, so $\sigma(b-1)\le\sigma(b)$. If $V_1\supseteq\mathbb C^2\otimes W_{b_1}$ and $V_2\supseteq\mathbb C^2\otimes W_{b_2}$, then $V_1\otimes|0^{b_2}\rangle+(\mathrm{id}_L\otimes|0^{b_1}\rangle)\otimes V_2$ (qubits reordered) contains $\varphi\otimes W_{b_1}\otimes|0\rangle+\varphi\otimes|0\rangle\otimes W_{b_2}=\varphi\otimes W_{b_1+b_2}$ for every $\varphi$. Fekete's lemma gives the limit. The bounds: $\sigma(b)\ge\chi(W_b)=\lceil b/2\rceil$ by (a) and restriction, and $\sigma(b)\le2\lceil b/2\rceil$ by spanning $|0\rangle W_b$ and $|1\rangle W_b$ separately.

(c) Suppose $r=\lceil b/2\rceil=\chi(W_b)$ ([[S0030]]). Then $|0\rangle\otimes W_b=\sum_ja_js_j$ needs all $r$ coefficients nonzero, so it is an optimal decomposition; $Z_L$ fixes $|0\rangle\otimes W_b$ and $X_L$ anticommutes with $Z_L$, so by [[S0316]] every $s_j$ is a $Z_L$-eigenvector. The same argument with $|+\rangle\otimes W_b$ and the pair $(X_L,Z_L)$ makes every $s_j$ an $X_L$-eigenvector. No nonzero vector is an eigenvector of two anticommuting unitaries. So $r\ge\chi(W_b)+1$.

(d) Let $k$ terms have the form $y^\perp\otimes w$ ($y^\perp$ the stabilizer state orthogonal to $y$). Apply $|y\rangle\langle y|\otimes I$ to $y\otimes W_b=\sum_jc_js_j$: those $k$ terms vanish and the others become stabilizer states $y\otimes w_j$, so $\chi(W_b)\le r-k$, i.e. $k\le e$. A product stabilizer state has a stabilizer qubit factor, one of the six. (e) is (a) at $t=2$ read as an inequality. $\square$

**Remark (pencil).** For a single decomposition $T$ of $\varphi_0\otimes\psi_R$ with span $V$, the set $W_T=\{\varphi:\varphi\otimes\psi_R\in V\}$ is a linear subspace containing $\varphi_0$. Either $W_T=\mathbb C\varphi_0$ (rigid), or $T$ serves a whole pencil $U\ni\varphi_0$ and $|T|\ge\chi_{\rm sub}(U\otimes\psi_R)$. The proof of (a) says: rigid decompositions only exist at $K$-rational $\varphi_0$. Proposition 17.2 shows they do occur at $\varphi_0=\theta_2$, $b=3$: its decomposition spans neither $|0\rangle g_2$ nor $|1\rangle g_2$ (slice $0$ of $|0\rangle g_2$ forces coefficient $1$ on the first term, then slice $1$ cannot vanish). The generic part of (a) is the case $U=\mathbb C^2\otimes W_b$ of [[S0335]]; the rationality argument is the one used there for transcendental $z$.

### 17.4 Symmetric spans are expensive (PROVED, one classical input)

$S_b$ acts on the $R$-coordinates. Classical fact (F): for $n\ge5$ every irreducible complex representation of $S_n$ of dimension $<n-1$ is one-dimensional (the minimal degree of a nonlinear irreducible character of $S_n$, $n\ge5$, is $n-1$; for $A_n$, $n\ge6$, the same holds with "one-dimensional" meaning trivial). Fact (F) is the only input not proved here.

**Theorem 17.4.** Let $a\ge1$, let $T$ be a decomposition of $\psi_{a,b}=W_a\otimes W_b$ into stabilizer states with span $V$, and let $\Omega\subseteq R$ with $|\Omega|\ge6$. If $V$ is invariant under ${\rm Sym}(\Omega)$ (or under ${\rm Alt}(\Omega)$), then $|T|\ge\dim V\ge|\Omega|-1$.

*Proof.* Suppose $\dim V\le|\Omega|-2$. By complete reducibility and (F), $V$ is a sum of one-dimensional ${\rm Sym}(\Omega)$-modules, trivial or sign. A sign vector $v$ vanishes: for any $x$, two of three fixed coordinates of $\Omega$ agree, the transposition $\tau$ of those two fixes $x$, and $v(x)=v(\tau x)=-v(x)$. So $V$ consists of ${\rm Sym}(\Omega)$-invariant functions (for ${\rm Alt}(\Omega)$: trivial modules only, and ${\rm Alt}(\Omega)$-orbits on $\mathbb F_2^{a+b}$ equal ${\rm Sym}(\Omega)$-orbits because every string has two equal $\Omega$-coordinates). Every term $s\in T$ lies in $V$, so it is a ${\rm Sym}(\Omega)$-invariant stabilizer state, and by [[S1664]](b) for the Young subgroup ${\rm Sym}(\Omega)\times\prod\{\text{singletons}\}$ it lies in $\mathcal S_\Delta$, $\Delta$ the complement of $\Omega$ ([[S1663]]). $\mathcal S_\Delta$ is a linear space, so $\psi_{a,b}\in\mathcal S_\Delta$. Fix $x_L=e_1$ and $x_{R\setminus\Omega}=0$: then $\psi_{a,b}(x)=[\,|x_\Omega|=1\,]$, a function $F(|x_\Omega|)$ with $F(1)=1$, $F(5)=0$, which is not in $V_{|\Omega|}$ because $1<5\le|\Omega|-1$. Contradiction. $\square$

**Corollary 17.4'.** (i) R1 holds in the class of decompositions whose span is invariant under ${\rm Sym}(\Omega)$ for some $|\Omega|\ge\beta b$, $\beta>\frac12$: such decompositions have at least $\beta b-1$ terms. (ii) If $b\ge6$ and $|T|\le b-2$, some transposition $\pi\in S_b$ has $\pi V\ne V$, so $\psi_{a,b}\in V\cap\pi V$ lies in two distinct $|T|$-dimensional stabilizer spans. Since $\lambda(3)\le\frac56$ ([[S0350]]), for all large $b$ no optimal span of $\psi_{3,b}$ is unique; the uniqueness clause of [[S0380]] holds for generic perturbations of a span, never for these symmetric targets. (iii) The stabilizer $H_V\le S_b$ of the span of any decomposition with $|T|\le b-2$ contains ${\rm Sym}(\Omega)$ for no $\Omega$ with $|\Omega|\ge\max(6,|T|+2)$.

*Proof.* (i) is the theorem. (ii) $S_b$ is generated by transpositions; if all fixed $V$, the theorem with $\Omega=R$ gives $|T|\ge b-1$. (iii) is the theorem. $\square$

Every known small decomposition (pairs for $W_b$, the $(3,3)$ blocks of [[S0319]]) has a span whose symmetry is block-wise (subgroups of $S_2\wr S_{b/2}$ or $S_3\wr S_{b/3}$), with no evident ${\rm Sym}(\Omega)$ for $|\Omega|\ge4$, so 17.4 does not touch them. Block-wise symmetry with large blocks is handled next.

**Theorem 17.4+.** Let $Y=\prod_i{\rm Sym}(B_i)$ for disjoint blocks $B_i\subseteq R$. If the span $V$ of a decomposition $T$ of $\psi_{a,b}$ ($a\ge1$) is $Y$-invariant, then $|T|\ge\dim V\ge\sum_{i:\,|B_i|\ge6}(|B_i|-1)$. In particular if the blocks of size $\ge6$ cover at least $\beta b$ coordinates of $R$, then $|T|\ge\frac56\beta b$, which exceeds $\frac b2$ when $\beta>\frac35$.

*Proof.* Decompose $V=\bigoplus_k\rho_k$ into irreducible $Y$-modules, $\rho_k=\bigotimes_i\rho_{k,i}$. Fix a block $B_i$ with $|B_i|\ge6$. If every $\rho_{k,i}$ were one-dimensional, every vector of $V$ would be a sum of ${\rm Sym}(B_i)$-invariant and ${\rm Sym}(B_i)$-sign vectors; the latter vanish (proof of 17.4), so all terms would be ${\rm Sym}(B_i)$-invariant and the proof of 17.4 with $\Omega=B_i$ gives a contradiction. So some $\rho_k$ has $\dim\rho_{k,i}\ge|B_i|-1$ by (F). Let $J(k)$ be the set of large blocks on which $\rho_k$ is non-linear; every large block lies in some $J(k)$, and $\dim\rho_k\ge\prod_{i\in J(k)}(|B_i|-1)\ge\sum_{i\in J(k)}(|B_i|-1)$ since every factor is at least $5$. Summing over $k$ gives the bound. Finally $|B_i|-1\ge\frac56|B_i|$ for $|B_i|\ge6$. $\square$

The threshold $6$ is sharp for this argument: ${\rm Sym}(3)$-invariant stabilizer states span $W_3$ (the states $u,v$ of [[S0318]] are symmetric), so blocks of size $3$ cost nothing, and the $(3,3)$ block construction lives exactly there. Weights $1$ and $5$ inside a block are where the $|x|\bmod4$ periodicity of [[S1664]] first separates $W$ from the symmetric stabilizer span.

### 17.5 Why these methods are not blind to the obstruction terms (SKETCH, explanatory)

The obstruction of the round is a statement about kill probabilities: a Schmidt-rank-4 term of large $R$-dimension is annihilated by a projection or contraction with probability about $2^{-\dim}$. Theorems 17.3 and 17.4 never apply a projection to an unknown term. They use only properties of the span $V=\mathrm{span}(T)$ that hold for every stabilizer state alike: coordinates in $K$ (17.3a), the Pauli symmetry lemma on all terms at once (17.3c), and the $S_b$-module structure of $V$ together with the classification of invariant stabilizer states (17.4). A maximally entangled term of dimension $b$ is treated exactly like a basis state. The price is the converse blindness: span arguments see only what is forced on $V$ by the target's symmetry or rationality, and $\psi_{3,b}$ is rational and its optimal spans need not be symmetric.

Two concrete readings. (1) If the magic-qubit route ([[S32892]] then [[S32893]]) is to prove R1, it must prove $\lambda_{\rm gen}>\frac12$ first (17.3e); $\lambda_{\rm gen}$ is a cleaner target because the span must contain the whole pencil $\mathbb C^2\otimes W_b$, and (17.3d) all but $6e$ terms are then entangled. (2) The rank at $t=2$ can be strictly below the generic rank only through rigid, $K$-rational coincidences such as the identity of 17.2; whether such coincidences can persist along $b$ with $o(b)$ excess is exactly the gap between [[S32893]] and $\lambda_{\rm gen}$.

## 2 Obstruction and the smallest open statements

**Where the span methods stop (PROVED dichotomy).** For one magic qubit the pencil of a decomposition $T$ of $\theta_t\otimes W_b$ is $W_T\in\{\mathbb C\theta_t,\mathbb C^2\}$. Hence $\chi(\theta_t\otimes W_b)=\min(\sigma(b),\rho_t(b))$, where $\rho_t(b)$ is the least size of a rigid decomposition ($W_T=\mathbb C\theta_t$), and $\rho_t(b)<\infty$ only for $t\in K$ (17.3a). For two magic qubits (R1 proper) $W_T$ is a subspace of $\mathbb C^4$ through $g_2$ and $|T|\ge\chi_{\rm sub}(W_T\otimes g_{b-1})$. Span arguments can bound $\sigma$ and subspace ranks; they cannot see a rigid $K$-rational decomposition, and 17.2 shows rigid decompositions really are cheaper at $t=2$, $b=3$. A proof of R1 therefore needs, besides a span bound, one statement that uses the actual value $g_2=(1,1,1,0)$, i.e. the zero at $11$ (the vanishing of $\sum_jc_j(\langle11|\otimes I)s_j$).

**Symmetry.** 17.4+ handles spans with large Young symmetry; optimal spans of $\psi_{3,b}$ are never fully symmetric (17.4'(ii)), and the known cheap ones have blocks of size at most $3$, below the threshold $6$.

Open statements, smallest first.

- **(O1) = S33344 (OPEN).** $\lambda_{\rm gen}>\frac12$: there are $\varepsilon>0$, $C$ with $\chi_{\rm sub}(\mathbb C^2\otimes W_b)\ge(\frac12+\varepsilon)b-C$; equivalently $\chi(\theta_t\otimes W_b)\ge(\frac12+\varepsilon)b-C$ for one (every) $t\notin\mathbb Q(\zeta_8)$. Necessary for the magic-qubit route to R1 (17.3e, reduction S33345). By 17.3(d) a counterexample consists, up to $6e$ terms, of Schmidt-rank-2 terms $(I\otimes C_j)(|\Phi\rangle\otimes|0^{b-1}\rangle)$, $C_j$ Clifford on $R$, whose span contains every $\varphi\otimes W_b$: the obstruction terms again, but now the whole pencil can be used. Known: $\lceil b/2\rceil+1\le\sigma(b)\le2\lceil b/2\rceil$, $\sigma(3)\in\{3,4\}$. Conjecture: $\sigma(b)=2\lceil b/2\rceil$.
- **(O2) (OPEN).** Rigid coincidences: is $\rho_2(b)\ge\sigma(b)-o(b)$? With (O1) this puts the slope of [[S32893]] above $\frac12$, hence R1 by [[S32892]].
- **(O3) (OPEN).** Block symmetry below the threshold: does a decomposition of $\psi_{3,b}$ whose span is invariant under ${\rm Sym}(B_1)\times\dots\times{\rm Sym}(B_k)$, all $|B_i|\in\{3,4,5\}$, covering $R$, need $(\frac12+\varepsilon)b$ terms? Blocks of size $3$ are where the $(3,3)$ construction lives, so the answer needs the cross-block structure.

Not attempted: an $\mathbb F_2$ polynomial method on the label maps of Schmidt-rank-4 terms (each such term $s$ has one stabilizer basis $B_s$ of the two $L$-qubits, and $\langle z|_Rs$ is a multiple of an element of $B_s$ for every $R$-point $z$; this follows from the Pauli relation between $R$-slices). The anatomy card S32801 probably contains it; it was not read.

## Hand-back

Line 17 (unanchored). R1 is not reached. Every method here avoids counting killed terms. They work with the span of a decomposition (rationality, the pencil, $S_b$-module structure), so a maximally entangled term of full dimension counts like any other term.

- **S33340 (PROVED)** $g_2=(1,1,1,0)$ has exactly six two-term stabilizer decompositions D1–D6.
- **S33341 (PROVED)** $\chi(\theta_t\otimes W_3)\ge3>\chi(W_3)$ for $t\notin\mu_4\cup\{0\}$. Equality at $t=2$ through an explicit rigid identity.
- **S33342 (PROVED)** Generic magic qubit, with $\sigma(b)=\chi_{\rm sub}(\mathbb C^2\otimes W_b)$: $\chi(\theta_t\otimes W_b)\le\sigma(b)$, with equality for all $b$ when $t\notin\mathbb Q(\zeta_8)$. $\sigma$ is subadditive with slope $\lambda_{\rm gen}\in[\frac12,1]$, and $\sigma(b)\ge\lceil b/2\rceil+1$. Alignment: at most $6e$ terms are products. One-qubit dichotomy: $\chi(\theta_t\otimes W_b)=\min(\sigma,\rho_t)$, where $\rho_t$ counts rigid decompositions, which exist only for $t\in K$.
- **S33343 (PROVED, using the classical minimal-degree theorem for $S_n$)** Suppose the span of a decomposition of $W_a\otimes W_b$ is invariant under $\prod{\rm Sym}(B_i)$ on $R$. Then it has at least $\sum_{|B_i|\ge6}(|B_i|-1)$ terms. This gives R1 in the class of such spans whose blocks of size $\ge6$ cover more than $\frac35$ of $R$. For large $b$, optimal spans of $\psi_{3,b}$ are neither $S_b$-invariant nor unique.
- **S33344 (OPEN)** $\lambda_{\rm gen}>\frac12$, the generic-qubit form of R1.
- **S33345 (reduction, PROVED)** If the slope in [[S32893]] is above $\frac12$, then S33344 holds. So S33344 is necessary for the magic-qubit route to R1.
- Smallest open statements: S33344, then (O2) $\rho_2(b)\ge\sigma(b)-o(b)$ (rigid $t=2$ coincidences stay rare), and together they give R1. (O3) is the same question for block symmetry below size $6$. Span methods cannot see the specific zero of $g_2$ at $11$, and 17.2 shows that zero really lowers the rank at $b=3$.
- Cards: `attacks/round52-first-rungs/cards-17/S33340`–`S33345`. Ids S33346–S33369 unused. No `ledger/` edits, no code, no 2-adic arguments.

