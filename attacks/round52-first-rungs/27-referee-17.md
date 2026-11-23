# Line 27: referee of line 17 (fresh attack on R1)

Status: DONE. No Statement of S33340–S33345 is wrong. Correct: S33340, S33341 (a duplicate of line 13's S33120 and S33130), S33345 (the direction is right), S33343 (with a citation fix for the minimal-degree theorem). Correct with fixes outside the Statements: S33342 ((c) and (d) are implied by S33120; $\sigma(3)\in\{3,4\}$ is now $\sigma(3)=4$). New PROVED cards: S33460 ($\sigma(b)\ge\lceil b/2\rceil+2$ for $b\ge3$, $\sigma(3)=\sigma(4)=4$, so the rigid $t=2$ decomposition at $b=3$ is strictly cheaper) and S33461 (equality off $\mathbb Q(i)$, which covers the $T$ state).

Object: `17-fresh-attack-R1.md`, cards `cards-17/` S33340–S33345. Referee ids S33460–S33479 (`cards-27/`).

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave2b.md`; the object `17-fresh-attack-R1.md` (all sections) and its cards S33340–S33345.
- Line 13: `13-magic-qubit-W.md` (all), `20-referee-13.md`, card list of `cards-13/`; `cards-04/` S32892, S32893.
- Ledger S0316, S0373, S0335, S0326, S0030, S0301, S0343, S1663, S1664, S0318, S0319 (statements).

Notation as in the object: $g=g_2=(1,1,1,0)$ on $00,01,10,11$; $h=(1,1,1,1)$, $h'=(1,1,1,-1)$; $\theta_t=|0\rangle+t|1\rangle$; $x=|0\rangle W_b$, $y=|1\rangle W_b$, $U_b=\mathbb C^2\otimes W_b$; $\kappa_\phi(b)=\chi(\phi\otimes W_b)$; $B=\lceil b/2\rceil$.

## 1 S33342 (generic magic qubit, sigma(b))

### 1.1 Definition of $\sigma(b)$

$\sigma(b)=\chi_{\rm sub}(U_b)$, the least number of stabilizer states on $1+b$ qubits whose span contains $x$ and $y$. Well defined and finite ($\le2B$, row by row). Fine.

### 1.2 (a) upper bound: Correct

A span $V\supseteq U_b$ of $\sigma(b)$ stabilizer states contains $\theta_t\otimes W_b=x+ty$, so $\theta_t\otimes W_b$ is a combination of those $\sigma(b)$ states and $\kappa_{\theta_t}(b)\le\sigma(b)$, for every $t$ (and for $|1\rangle$).

### 1.3 (a) equality off $\mathbb Q(\zeta_8)$: Correct (the key arithmetic step checks)

Let $T=\{s_1,\dots,s_r\}$ decompose $x+ty$, $V=\operatorname{span}T$. The set $\Theta=\{\tau: x+\tau y\in V\}$ is the image of the affine solution set of the linear system $B\lambda-\tau y=x$ ($B$ the matrix with columns $s_j$) under the coordinate $\tau$, so it is an affine subspace of $\mathbb C$: a point or all of $\mathbb C$.
- If $\Theta=\mathbb C$ (two values suffice): $(\tau_1-\tau_2)y\in V$, so $y\in V$, then $x\in V$, so $r\ge\sigma(b)$. Fine.
- If $\Theta=\{t\}$: the system has coefficient matrix $[B\,|\,-y]$ and right side $x$. Scale each $s_j$ to entries in $\{0,\pm1,\pm i\}$ (a stabilizer state is a multiple of $i^{\ell(z)}(-1)^{q(z)}\mathbf 1_A(z)$); $x,y$ are $0/1$ vectors. So all data lie in $F=\mathbb Q(i)$. A linear system over $F$ that is solvable over $\mathbb C$ is solvable over $F$ (equal ranks of the coefficient and augmented matrices do not depend on the field). An $F$-solution has $\tau$-coordinate in $\Theta=\{t\}$, so $t\in F$.

The step "a decomposition at transcendental or non-cyclotomic $t$ must contain the whole pencil" is exactly the dichotomy $\Theta\in\{\{t\},\mathbb C\}$ plus $F$-rationality of a point of $\Theta$; both are sound. The second sentence of the Statement ((a): a cheaper decomposition has $t\in\mathbb Q(\zeta_8)$ and its span meets $U_b$ only in $\mathbb C\,\theta_t\otimes W_b$) follows: $V\cap U_b$ is a subspace of the plane $U_b$ containing $x+ty$; if it were the plane then $r\ge\sigma(b)$.

Sharpening (not a fix; card S33461): the field can be $\mathbb Q(i)$, not only $\mathbb Q(\zeta_8)$: unnormalized stabilizer states have entries in $\{0,\pm1,\pm i\}$, and the factor $2^{-k/2}$ is a scalar that does not change the span. So $\kappa_{\theta_t}(b)=\sigma(b)$ for every $t\notin\mathbb Q(i)$ and every $b$, including the $T$-state ratio $t=e^{i\pi/4}\in\mathbb Q(\zeta_8)\setminus\mathbb Q(i)$, which the object's statement does not cover. This is the field used in [[S0335]] (whose referee checked the "$\mathbb Q(i)$-forms" argument). The object's comparison "the rationality argument is the one used there" is accurate.

Also note: the exceptional set $\{t:\kappa_{\theta_t}(b)<\sigma(b)\}$ is finite for each $b$ ([[S0335]], finite-union argument applied to $U=U_b$: $S(U_b)=\max_{\psi\in U_b}\chi(\psi)=\sigma(b)$ by (a) and [[S0335]]); the object does not claim finiteness, and it does not need it.

### 1.4 One-qubit dichotomy (Section 2 of the object): Correct

$W_T=\{\varphi:\varphi\otimes W_b\in V\}$ is a subspace of $\mathbb C^2$ through $\theta_t$, so $\mathbb C\theta_t$ or $\mathbb C^2$; in the second case $|T|\ge\sigma(b)$. Hence $\kappa_{\theta_t}(b)=\min(\sigma(b),\rho_t(b))$ with $\rho_t=\infty$ when no rigid decomposition exists, and $\rho_t<\infty$ only for $t\in\mathbb Q(i)$ (1.3). Correct.

### 1.5 (b) monotonicity, subadditivity, $\frac12\le\lambda_{\rm gen}\le1$: Correct

- Monotone: $I\otimes\langle0|_{b}$ (last $R$-qubit) sends $x,y$ to $|0\rangle W_{b-1},|1\rangle W_{b-1}$ and stabilizer states to stabilizer states or $0$ ([[S0373]](1)). Fine.
- Subadditive: $s_j\otimes|0^{b_2}\rangle$ and $|0^{b_1}\rangle\otimes s'_k$ (qubits reordered) are stabilizer; their span contains $\varphi\otimes(W_{b_1}\otimes|0^{b_2}\rangle+|0^{b_1}\rangle\otimes W_{b_2})=\varphi\otimes W_{b_1+b_2}$ for both basis vectors $\varphi$. Fine. Fekete gives $\lambda_{\rm gen}=\inf_b\sigma(b)/b$.
- $\sigma(b)\ge B$: apply $\langle0|_L$. $\sigma(b)\le2B$: two copies of an optimal decomposition of $W_b$. Fine.
- Relation to line 13: $\sigma(b)\ge\kappa_\phi(b)$ for every $\phi$, so $\lambda_{\rm gen}\ge\kappa_{\phi,\infty}$ for every $\phi$ ([[S33120]] Fact 0); with (a), $\lambda_{\rm gen}=\kappa_{\theta_t,\infty}$ for any $t\notin\mathbb Q(i)$.

### 1.6 (c) $\sigma(b)\ge B+1$: Correct, and implied by line 13

The object's proof: with $r=B=\chi(W_b)$, the decompositions of $|0\rangle W_b$ and $|+\rangle W_b$ over the $r$ spanning states use all $r$ terms, so both are optimal; [[S0316]] (Statement: every term of every optimal decomposition is a $P$-eigenvector whenever $P\phi=\pm\phi$ and some Hermitian Pauli anticommutes with $P$) makes every $s_j$ an eigenvector of $Z_L$ and of $X_L$, impossible. Correct; the hypothesis of [[S0316]] is met ($Z_L$, $X_L$ anticommute).

Shorter proof (no [[S0316]]): take $s_1,\dots,s_r$ linearly independent (a minimal spanning set is), write $\varphi\otimes W_b=\sum_jc_j(\varphi)s_j$ with $c_j$ linear on $\mathbb C^2$; each $c_j\not\equiv0$ has a projective zero $\varphi_j$, and then $\varphi_j\otimes W_b$ is in the span of $r-1$ stabilizer states, so $r-1\ge\kappa_{\varphi_j}(b)\ge B$. (I use this device in 1.8.)

Overlap: (c) is the case of [[S33120]] (Theorem 3 of line 13, refereed Correct in `20-referee-13.md`), which gives $\kappa_\phi(b)\ge B+1$ for every non-stabilizer $\phi$, hence $\sigma(b)\ge\kappa_{\theta_2}(b)\ge B+1$. Not new; the card should cite [[S33120]] (fix F1).

### 1.7 (d) alignment, at most $6e$ products: Correct, and implied by line 13

If $k$ of the $s_j$ equal $y_0^\perp\otimes w$, apply $\langle y_0|_L$ to $y_0\otimes W_b\in V$: those $k$ vanish and the rest give at most $r-k$ stabilizer states (or $0$) spanning $W_b$, so $k\le r-B=e$. A stabilizer state of Schmidt rank $1$ across $L|R$ is $y_0\otimes w$ with $y_0$ one of the six stabilizer qubit states, and the Schmidt rank of a stabilizer state across a one-qubit cut is $1$ or $2$. Correct.

Overlap: this is the six-bra count of [[S32892]] (Description) and [[S33120]] ($N_{\rm prod}\le6e$, per bra at most $e$), which hold for any family whose span contains one $\phi\otimes W_b$ with $\phi$ non-stabilizer (line 13 Remark (4)); a span containing $U_b$ contains $\theta_2\otimes W_b$. So (d) is a special case; [[S33120]]'s mass bound $\sum2^{-\tilde d_s}\le6e$ is strictly stronger. Fix F1: cite it.

### 1.8 The rigid-decomposition claims; $\sigma(b)\ge B+2$ for $b\ge3$, $\sigma(3)=\sigma(4)=4$ (PROVED here; card S33460)

The object proves that the $t=2$ identity at $b=3$ is rigid (its span misses $|0\rangle g$: slice $0$ forces the coefficients $1,-1$ on the first two terms, then slice $1$ forces the first and third to vanish). I rechecked this. But it then says twice that 17.2 "shows rigid decompositions really are cheaper at $t=2$, $b=3$" (Section 2, Hand-back), while it only knows $\sigma(3)\in\{3,4\}$. If $\sigma(3)=3$ the claim would be false. It is true:

**Proposition 27.1.** For $b\ge3$, $\sigma(b)\ge\lceil b/2\rceil+2$. Hence $\sigma(3)=\sigma(4)=4$, $\kappa_{\theta_t}(3)=\kappa_{\theta_t}(4)=4$ for every $t\notin\mathbb Q(i)$, while $\kappa_{\theta_2}(3)=3$: at $b=3$ the rigid decomposition at $t=2$ is strictly cheaper than every pencil-spanning one.

*Proof (general $b$).* Suppose $r=B+1$ stabilizer states $s_1,\dots,s_r$ span $V\supseteq U_b$ (by (c) this is the only case to exclude).
Step 1. They are linearly independent, and no coefficient functional vanishes identically, since otherwise $B$ states would span $U_b$, against (c). So $\varphi\otimes W_b=\sum_jc_j(\varphi)s_j$ uniquely, $c_j$ linear and $\not\equiv0$.
Step 2. Let $\varphi_1$ be the projective zero of $c_1$. Then $\varphi_1\otimes W_b$ is a combination of the $B$ states $s_2,\dots,s_r$, so $\kappa_{\varphi_1}(b)\le B$, and by [[S33120]] ($\kappa_\phi(b)\ge B+1$ for non-stabilizer $\phi$) $\varphi_1$ is one of the six stabilizer qubit states. Then $\kappa_{\varphi_1}(b)=\chi(W_b)=B$, so this $B$-term decomposition is optimal.
Step 3. $P_L\otimes I$, with $P$ the Hermitian Pauli fixing $\varphi_1$, fixes $\varphi_1\otimes W_b$, and an anticommuting Pauli exists; by [[S0316]] each $s_m$ ($m\ge2$) is $\varphi_1\otimes w_m$ or $\varphi_1^\perp\otimes w_m$. Contracting with $\langle\varphi_1|$ gives a decomposition of $W_b$ by the surviving terms, so all $B$ survive: $s_m=\varphi_1\otimes w_m$ for $m\ge2$.
Step 4. Contract $\varphi_1^\perp\otimes W_b=\sum_jc_j(\varphi_1^\perp)s_j$ with $\langle\varphi_1^\perp|$: $s_2,\dots,s_r$ vanish and $W_b=c_1(\varphi_1^\perp)\langle\varphi_1^\perp|s_1$, a multiple of a stabilizer state. False for $b\ge3$. $\square$
Upper bounds $2B=4$ at $b=3,4$. Equality of $\kappa_{\theta_t}$ and $\sigma$ off $\mathbb Q(i)$ is 1.3.

*Second proof at $b=3$, independent of [[S33120]] and [[S0316]] (cross-check through S33340, S33341).* The CNOTs from $R$-qubits $1,2$ into qubit $3$ map $W_3$ to $g\otimes|1\rangle$; they act on $R$ only, and $\langle1|_3$ removes the last qubit, so $\sigma(3)=\chi_{\rm sub}(\mathbb C^2\otimes g)$ on three qubits. Suppose stabilizer $s_1,s_2,s_3$ span $V\supseteq\mathbb C^2\otimes g$.

Step 1. $\dim V=3$: otherwise $V=\mathbb C^2\otimes g$ and $s_1=\varphi\otimes g$ would be a stabilizer product with the non-stabilizer factor $g$. So $\varphi\otimes g=\sum_jc_j(\varphi)s_j$ with unique coefficients, linear in $\varphi$, and no $c_j$ vanishes identically (same reason).

Step 2. Let $\varphi_1$ be the projective zero of $c_1$. Then $\varphi_1\otimes g=c_2s_2+c_3s_3$ with both coefficients nonzero ($g$ is not a stabilizer state), so $\kappa_{\varphi_1}(3)=2$. By S33341 (checked in Section 4; $|1\rangle$ and $|0\rangle$ trivially), $\varphi_1$ is one of the six stabilizer qubit states. Let $G$ be a one-qubit Clifford with $G\varphi_1\propto|0\rangle$, $G\varphi_1^\perp\propto|1\rangle$, and slice $(G\otimes I)s_m=|0\rangle w_m+|1\rangle v_m$ ($m=2,3$).

Step 3. Slice lemma [[S0373]](4) with $\chi(g)=2$: $w_2,w_3\ne0$, $g=c_2w_2+c_3w_3$ is one of D1–D6 of S33340, $v_m\in\{0\}\cup\{\mu_mP_mw_m\}$, and $c_2v_2+c_3v_3=0$. If $v_2\ne0$ then $v_3\ne0$ and $P_3w_3\propto P_2w_2$, so $w_3$ is a Pauli image of $w_2$ up to scalar. A Pauli preserves support size, which excludes D1, D2, D4, D5, D6 (sizes $\{4,1\}$, $\{2,1\}$); in D3 the terms are $h=2|{+}{+}\rangle$, whose Pauli images are product states, and $h'$, which is entangled. So $v_2=v_3=0$: $s_2=\varphi_1\otimes w'_2$, $s_3=\varphi_1\otimes w'_3$.

Step 4. Apply $\langle\varphi_1^\perp|_L$ to $\varphi_1^\perp\otimes g=\sum_jc_j(\varphi_1^\perp)s_j$: the terms $s_2,s_3$ vanish, so $g=c_1(\varphi_1^\perp)\langle\varphi_1^\perp|s_1$ is a multiple of a stabilizer state or $0$. Contradiction. $\square$

Consequences. (i) The object's claim "rigid decompositions really are cheaper at $t=2$, $b=3$" is true, with Proposition 27.1 as the missing input (fix F2: replace "$\sigma(3)\in\{3,4\}$" by "$\sigma(3)=4$" in S33342, S33344 and the object; strengthen (c) to $B+2$ for $b\ge3$ by citing S33460; cite S33460 where the cheaper-rigid claim is made). (ii) The conjecture $\sigma(b)=2B$ of S33344 holds at $b\le4$ ($\sigma(1)=\sigma(2)=2$, $\sigma(3)=\sigma(4)=4$). The first open cells are $\sigma(5)\in\{5,6\}$, $\sigma(6)\in\{5,6\}$. (iii) With line 13's [[S33130]]: the two harmonic classes have $\kappa_\phi(3)=3<\sigma(3)$, so the exceptional set of [[S0335]] for $U_3$ contains at least the $\mathbb Q(i)$-points of those two Clifford orbits. (iv) Steps 1–2 work at any $r$: in a minimal spanning set of a space containing $U_b$, each $c_j$ vanishes at a point $\varphi_j$ with $\kappa_{\varphi_j}(b)\le\sigma(b)-1$, so every $\varphi_j$ is a $\mathbb Q(i)$-rational point carrying a rigid decomposition (1.3, 1.4); in particular $\sigma(b)\ge1+\max_j\kappa_{\varphi_j}(b)$. Zeros at the six stabilizer points give only $B+1$ (there $\kappa=B$); one zero at a non-stabilizer point with $\kappa_{\varphi_j}(b)\ge(\frac12+\varepsilon)b$ would give the S33344 bound at that $b$. So in any minimal pencil-spanning set every coefficient zero sits at a $\mathbb Q(i)$-rational point that is strictly cheaper than $\sigma(b)$ (remark, not carded).
(v) The argument is a span argument of the object's own kind (no term is charged by dimension); the extra unit comes from the rigidity of optimal decompositions at the stabilizer points ([[S0316]]), which a general zero $\varphi_j$ does not have. That is where it stops at excess $2$.

## 2 S33345 (t = 2 slope implies lambda_gen > 1/2): Correct (wording fix F3)

Direction. The only input is the upper bound of (a), $\kappa_{\theta_2}(b)\le\sigma(b)$, valid at every $t$ including $t=2\in\mathbb Q(i)$: a span containing the whole pencil contains $\theta_2\otimes W_b$. So $\kappa_{\theta_2}(b)\ge(\frac12+\varepsilon)b-C$ gives $\sigma(b)\ge(\frac12+\varepsilon)b-C$. The fact that $\kappa_{\theta_2}$ can be strictly smaller than $\sigma$ (it is at $b=3$: $3<4$, Proposition 27.1) concerns the reverse inequality $\sigma\le\kappa_{\theta_2}$, which the card does not use. The direction is right. `assumes: [S32893]` (phrased as $\lim\kappa(b)/b>\frac12$) matches the card's $\varepsilon,C$ form: by Fekete $\kappa(b)\ge\kappa_\infty b$, so the limit form gives $C=0$. `concludes: [S33344]` matches.

What it says and does not say.
- S33344 is implied by S32893; it does not imply S32893 or R1. The object says so ((O2) is needed in addition) and does not overclaim. Correct.
- "S33344 must be settled first on that route" (card Description) is loose: S33344 is a consequence of S32893, so a proof of S32893 settles it automatically; it is a necessary condition, not a prior step. Fix F3 (wording): "S33344 is necessary for the route; refuting it closes the route."
- S33342's Description sentence "[[S32892]] bounds $\gamma(3,b)$ by $\chi(\theta_2\otimes W_b)\le\sigma(b)$" can be read as $\gamma\le\sigma$. It should read: "$\gamma(3,b)\ge\kappa_{\theta_2}(b)$ ([[S32892]]) and $\kappa_{\theta_2}(b)\le\sigma(b)$". Part of fix F3.

Generalization (optional, no card needed). The same one line gives: for every qubit state $\phi$, a slope above $\frac12$ for $\kappa_\phi$ implies S33344, since $\kappa_\phi\le\sigma$. With [[S0335]] ($\sigma(b)=S(U_b)=\max_{\phi}\kappa_\phi(b)$), S33344 is equivalent to the slope of $\max_\phi\kappa_\phi$ exceeding $\frac12$, and to that of $\kappa_{\theta_t}$ for any one $t\notin\mathbb Q(i)$. So S33344 is the weakest member of the family S32893 ($\phi=\theta_2$), [[S33126]] (every $\phi$): each of them implies it. Also [[S33122]] (WM) implies S33344, through [[S33127]] at any $t\notin\mathbb Q(i)$.

## 3 S33343 (Young-symmetric spans): Correct (citation fix F4; optional sharpening by $+1$)

### 3.1 The classical input (F)

(F): for $n\ge5$ every irreducible complex representation of $S_n$ of dimension $<n-1$ is one-dimensional; for $A_n$, $n\ge6$, every irreducible of dimension $<n-1$ is trivial. True. Check by the hook length formula at small $n$: $S_5$ degrees $1,4,5,6,5,4,1$; $S_6$ degrees $1,5,9,10,5,16,10,5,9,5,1$ (here $(3,3)$ and $(2,2,2)$ also have degree $5=n-1$, which (F) allows); $S_4$ has the degree-$2$ representation $(2,2)$, which is why $n\ge5$ is needed. For $A_n$: $A_5$ has degree $3$ (excluded, $n\ge6$ required), $A_6$ has minimal nontrivial degree $5$, $A_7$ has $6$; $A_n$ is perfect for $n\ge5$, so its linear characters are trivial. General $n$: Rasala's theorem on minimal degrees (R. Rasala, J. Algebra 45 (1977)); also James–Kerber, the hook-length lower bounds. Fix F4: name the reference in the card's Description (the object only says "classical").

### 3.2 Theorem 17.4 ($\mathrm{Sym}(\Omega)$-invariant span, $|\Omega|\ge6$): Correct

- If $\dim V\le|\Omega|-2$, every irreducible constituent of $V$ has dimension $<|\Omega|-1$, so is trivial or sign by (F).
- Sign vectors vanish: for $x$ and three coordinates of $\Omega$, two values of $x$ agree; the transposition $\tau$ of those fixes $x$, so $v(x)=(P_\tau v)(x)=-v(x)$. Fine (needs only $|\Omega|\ge3$).
- So every term is a $\mathrm{Sym}(\Omega)$-invariant stabilizer state (function invariance; for $|\Omega|\ge3$ the same as ray invariance, [[S1663]] Description). [[S1664]](b) for the Young subgroup $\mathrm{Sym}(\Omega)\times$ singletons puts it in $\mathcal S_\Delta$, $\Delta=[a+b]\setminus\Omega$ (here $\Delta\supseteq L$; [[S1663]] defines $\mathcal S_\Delta$ for any $\Delta$). $\mathcal S_\Delta$ is linear, so $\psi_{a,b}\in\mathcal S_\Delta$.
- The slice $x_L=e_1$, $x_{R\setminus\Omega}=0$ gives the $\Omega$-weight function $F(w)=[w=1]$. $V_{|\Omega|}$ requires $F(w+4)=F(w)$ for $1\le w<w+4\le|\Omega|-1$; $w=1$ is admissible iff $|\Omega|\ge6$, and $F(1)=1\ne0=F(5)$. Contradiction. Correct.
- Alt version: (F) for $A_n$ at $|\Omega|\ge6$; the Alt-orbit of a string equals its Sym-orbit because its stabilizer contains a transposition. Correct.

Optional sharpening (+1). $\psi_{a,b}\in V$ is $\mathrm{Sym}(\Omega)$-invariant, so $V$ contains a trivial constituent besides the non-linear one forced above; hence $\dim V\ge|\Omega|$, and in 17.4+ $\dim V\ge1+\sum_{|B_i|\ge6}(|B_i|-1)$ (the trivial $Y$-module has $J(k)=\emptyset$ and is not counted in the object's sum). Not needed, not carded.

### 3.3 Theorem 17.4+ (Young blocks): Correct

Irreducible $Y$-modules are outer tensor products $\bigotimes_i\rho_{k,i}$ (finite direct product). If all $\rho_{k,i}$ are linear for a large block $B_i$, then $V|_{\mathrm{Sym}(B_i)}$ is a sum of trivial and sign lines, sign vanishes, and 3.2 with $\Omega=B_i$ gives the contradiction. So each large block is non-linear in some $\rho_k$, of degree $\ge|B_i|-1\ge5$ there, and $\dim\rho_k\ge\prod_{J(k)}(|B_i|-1)\ge\sum_{J(k)}(|B_i|-1)$. Summing over $k$ counts each large block at least once. $|B_i|-1\ge\frac56|B_i|$ for $|B_i|\ge6$; $\frac56\beta>\frac12$ iff $\beta>\frac35$. Correct.

### 3.4 Corollary 17.4' and the class proof of R1: Correct

- (i) In the class of decompositions whose span is invariant under $\mathrm{Sym}(\Omega)$ with $|\Omega|\ge\beta b$, $\beta>\frac12$ (or under $Y$ with large blocks covering $>\frac35b$), $|T|\ge\beta b-1$ (resp. $\ge\frac56\beta b$). This is R1 in that class, correctly stated as a class result. Calibration: the class contains no known cheap decomposition; the natural $S_b$-invariant spans (orbit spans of pairings, $\mathrm{span}\{e_i+e_j\}=\mathrm{span}\{e_i\}$) have dimension about $b$, consistent with the bound. So the class result is true but far from the optimal regime, as the object itself says.
- (ii) If $|T|\le b-2$ and $b\ge6$, some transposition moves $V$; $\pi V=\operatorname{span}(\pi T)$ is another span of $|T|$ stabilizer states containing the $S_b$-invariant $\psi_{a,b}$. With $\gamma(3,b)\le\frac56b+O(1)\le b-2$ for large $b$ ([[S0350]], [[S0319]]), optimal spans are not unique. The contrast with [[S0380]](2) (uniqueness for integral perturbations $t$ inside a span) is stated correctly: S0380 produces some targets with a unique span, not every target.
- (iii) Restates 17.4 ($|\Omega|\le|T|+1$). Correct; the hypothesis $|T|\le b-2$ is not needed.

### 3.5 Comparison with [[S0343]]: no conflict, different scope

[[S0343]] caps what symmetrizing an arbitrary decomposition over a Young subgroup with $m$ blocks can certify (block-profile rank at most $\binom{m+k-1}k$, so $m$ at $k=1$). S33343 makes no symmetrization: the $Y$-invariance of the span is a hypothesis on the decomposition, and the bound comes from the dimension of non-linear constituents. Averaging a decomposition over $Y$ produces invariant functions that are not stabilizer states, so the contradiction $\psi\in\mathcal S_\Delta$ of 3.2 is not available to S0343's certificates; S33343's class is exactly where it is. The threshold $6$ (where $V_m$ first imposes a condition) is sharp for the method: $W_3=\frac12(u_B+w_B)$ with $u_B=W_3+|111\rangle$, $w_B=W_3-|111\rangle$, both $\mathrm{Sym}(3)$-invariant stabilizer states ([[S0318]]; definitions as in fix F5 of `20-referee-13.md`), and $V_4$, $V_5$ impose nothing.

## 4 S33340, S33341 (b = 2, 3)

### 4.1 S33340 (six two-term decompositions of $g$): Correct

Independent classification by the support sizes $(|s|,|s'|)$, $g=\alpha s+\beta s'$, $\operatorname{supp}g=\{00,01,10\}$ covered by the union of the supports.
- $(1,1)$: union $\le2$ points. Impossible.
- $(1,2)$: the union must be exactly $\{00,01,10\}$, disjoint. The three lines inside it, each with the complementary point: D4, D5, D6, each unique up to scaling (entries $(1,1)$ on the line, $\mu=1$).
- $(1,4)$: the point must be $11$ (else the residual vanishes at $11$); $(1,1,1,-\alpha)$ is a stabilizer state iff $-\alpha=\pm1$: D1, D2.
- $(2,2)$: two disjoint parallel lines cover $11$ in only one line, so $11$ survives; so the lines share a point and their union is $\{00,01,10\}$. For $\{00,01\},\{00,10\}$: $\frac1\mu+\frac1\nu=1$ with $\mu,\nu\in\mu_4$, impossible (sums of two fourth roots are $0,\pm2,\pm2i,\pm1\pm i$); the pair $\{00,01\},\{01,10\}$ gives $\mu+\frac1\nu=1$, likewise. Impossible.
- $(2,4)$: the line must contain $11$ (to cancel it); the two points of $\{00,01,10\}$ off the line force $|\beta s|=1$, and at the third point $|1-w|=|w|=1$ gives $w=e^{\pm i\pi/3}$ and a phase ratio $e^{\mp i\pi/3}\notin\mu_4$. Impossible.
- $(4,4)$: with $s=(1,\alpha,\beta,\gamma)$, equal moduli of the residual force $\operatorname{Re}a=\operatorname{Re}a\alpha=\operatorname{Re}a\beta=\frac12$; I recomputed $(1,1)$ ($a=\frac12$, D3), $(1,i)$ (residual $\frac{1+i}2(1,1,-i,\mp1)$, needs last entry $\pm(-i)$) and $(i,i)$ (residual $\frac{1+i}2(1,-i,-i,\pm i)$, needs $\pm1$). The rest are conjugates and swaps.
Exactly six. The card's remark that these are the optimal decompositions of $W_3$ on its odd sector is right (parity circuit on the three $R$-qubits, as in [[S0326]](2) with $a$ omitted; [[S0326]] itself is stated for $\psi_{a,b}$, so the citation is by analogy; harmless).

### 4.2 S33341 ($\chi(\theta_t\otimes W_3)\ge3$ off $\mu_4\cup\{0\}$; the $t=2$ identity): Correct; duplicate of line 13

- Reduction to $\theta_t\otimes g$: the CNOTs from $R$-qubits $1,2$ into $3$ send $W_3$ to $g\otimes|1\rangle$. Fine.
- Slice lemma [[S0373]](4) with $\chi(g)=2$: rank $2$ needs $g=c_1u_1+c_2u_2$ (D1–D6) and $tg=\sum c_j\mu_jP_ju_j$, both $\mu_j\ne0$. I redid each case. D1, D2: the single point must be $11$, and the full-support image is $\pm$ a sign pattern times $\mu_1$ at $00,01,10$, so $t\in\mu_4$. D3: the ratio of the two images is $(\mu_2/\mu_1)(-1)^{\ell(x)+x_1x_2}$; it equals $-1$ at $11$ only if $\mu_2/\mu_1=\pm1$, and then each entry of $tg$ is $0$ or $\mu_1\cdot(\pm1)$. D4–D6: the images must cover $\{00,01,10\}$ disjointly, which fixes them, and $t=\pm\mu_1$. So $t\in\mu_4$. Correct.
- The identity: slice $0$ $h-|11\rangle=g$, slice $1$ $h+h'=2g$; the three terms $\theta_1\otimes h$, $|0\rangle|11\rangle$, $|1\rangle\otimes h'$ are stabilizer states. Its span misses $|0\rangle g$ (rechecked, 1.8). Correct.
- Overlap: the lower bound is [[S33120]] at $b=3$ (every non-stabilizer $\phi$, i.e. $t\notin\mu_4\cup\{0\}$), and the identity is [[S32892]]/[[S33130]] at $l=1$; line 13's Corollary 4(d) already states $\kappa_\phi(3)\in\{3,4\}$ and $\kappa_{\phi_2}(3)=3$. S33341 is an independent re-derivation by the slice lemma (useful as a cross-check of S33120 at $b=3$), not a new result. Fix F1: `related`/Description should cite [[S33120]], [[S33130]]; the coordinator may mark it a duplicate check.
- Not sharp generically: by Proposition 27.1, $\kappa_{\theta_t}(3)=4$ for $t\notin\mathbb Q(i)$. Fix F2 for its Description ("$\sigma(3)$ is $3$ or $4$" becomes "$\sigma(3)=4$, S33460").

## 5 Overlap and consistency with line 13; other items

| line 17 | line 13 | relation |
|---|---|---|
| S33342(c) $\sigma(b)\ge B+1$ | [[S33120]] $\kappa_\phi(b)\ge B+1$, every non-stabilizer $\phi$ | implied ($\sigma\ge\kappa_\phi$) |
| S33342(d) $\le e$ products per bra, $\le6e$ in all | [[S33120]] $N_{\rm prod}\le6e$, $\sum2^{-\tilde d_s}\le6e$ | special case; line 13 stronger |
| S33341 | [[S33120]] at $b=3$, [[S33130]] at $l=1$, Cor. 4(d) | same content, independent proof |
| S33342(b) subadditivity of $\sigma$ | Fact 0(2), subadditivity of $\kappa_\phi$ | same argument, new object |
| S33342(a), dichotomy | none | new (pencil + $\mathbb Q(i)$-rationality; generic part is [[S0335]]) |
| S33343 | none | new |
| S33344, S33345 | [[S33126]], [[S32893]], [[S33127]] | S33344 is implied by each of S32893, S33126, and by (WM) [[S33122]] via [[S33127]] |

Consistency: no conflict. Line 13 has $\kappa_\phi(3)\in\{3,4\}$ for non-stabilizer $\phi$ and $3$ at the harmonic classes; Proposition 27.1 gives $4$ at every $t\notin\mathbb Q(i)$, inside that range. Line 13 reports no construction below $2B$ for non-harmonic $\phi$ such as the $T$ state; with S33461 below, $\kappa_T(b)=\sigma(b)=\max_\phi\kappa_\phi(b)$, so the $T$ state is a worst case and the object's conjecture $\sigma(b)=2B$ is the statement that nothing beats the trivial construction for it.

Other items, briefly.
- Section 17.5 (SKETCH, explanatory) and the Obstruction's sentence "a proof of R1 therefore needs ... one statement that uses the actual value $g_2$": heuristic, correctly not labelled PROVED; the PROVED part there is the dichotomy (1.4). Fine.
- (O2) with (O1) gives S32893: $\kappa_{\theta_2}=\min(\sigma,\rho_2)\ge\sigma-o(b)$. Correct. Proposition 27.1 shows $\rho_2(3)=3<\sigma(3)=4$, so (O2) is genuinely about $o(b)$, not $0$.
- The description of a counterexample to S33344 by terms $(I\otimes C_j)(|\Phi\rangle\otimes|0^{b-1}\rangle)$: a stabilizer state of Schmidt rank $2$ across a one-qubit cut is a Bell pair up to local Cliffords, and the $L$-Clifford moves to $R$ through $|\Phi\rangle$. Correct.
- The object did not read line 13 (by design, unanchored); none of its statements contradicts line 13.

## 6 Fixes and fix cards

No Statement of S33340–S33345 is wrong; nothing is superseded. Fixes outside the Statements (Description, `related`, route file):
- F1 (S33342 Description, S33341 Description and `related`): (c) is implied by [[S33120]] ($\sigma\ge\kappa_{\theta_2}\ge B+1$), (d) is a special case of [[S33120]]'s $N_{\rm prod}\le6e$ (and of the six-bra count in [[S32892]]); S33341 restates [[S33120]] at $b=3$ and [[S33130]]/[[S32892]] at $l=1$, by an independent proof. Cite them; the coordinator may mark S33341 a duplicate check.
- F2 (S33341, S33344 Descriptions; route file Sections 2 and the (O1) bullet): replace "$\sigma(3)\in\{3,4\}$" by "$\sigma(3)=\sigma(4)=4$, and $\sigma(b)\ge\lceil b/2\rceil+2$ for $b\ge3$ (S33460)"; the claim "rigid decompositions really are cheaper at $t=2$, $b=3$" needs S33460 and should cite it.
- F3 (S33345 Description; S33342 Description, "Relation to R1"): "S33344 must be settled first" should read "S33344 is necessary for the route (implied by S32893); refuting it closes the route". "[[S32892]] bounds $\gamma(3,b)$ by $\chi(\theta_2\otimes W_b)\le\sigma(b)$" should read "$\gamma(3,b)\ge\kappa_{\theta_2}(b)$ and $\kappa_{\theta_2}(b)\le\sigma(b)$". Optionally add to S33344 `related` [[S33126]], [[S33127]], [[S33122]] (each implies S33344) and [[S33461]].
- F4 (S33343 Description): name the source of fact (F), the minimal degree $n-1$ of non-linear irreducible characters of $S_n$ ($n\ge5$) and of non-trivial ones of $A_n$ ($n\ge6$): Rasala, J. Algebra 45 (1977) (reference from memory, no web access). Optional: $\dim V\ge1+\sum_{|B_i|\ge6}(|B_i|-1)$, since the target itself spans a trivial constituent.

Cards written in `cards-27/`:
- S33460 (PROVED): $\sigma(b)\ge\lceil b/2\rceil+2$ for $b\ge3$; $\sigma(3)=\sigma(4)=4$; $\kappa_{\theta_t}(3)=\kappa_{\theta_t}(4)=4$ off $\mathbb Q(\zeta_8)$, against $\kappa_{\theta_2}(3)=3$.
- S33461 (PROVED): equality $\kappa_{\theta_t}(b)=\sigma(b)=\max_\phi\kappa_\phi(b)$ for all $t\notin\mathbb Q(i)$; in particular for the $T$ state, with $\chi(|T\rangle\otimes W_3)=\chi(|T\rangle\otimes W_4)=4$.
Ids S33462–S33479 unused.

## Hand-back

Line 27, referee of line 17 (`17-fresh-attack-R1.md`, cards S33340–S33345). No Statement is wrong.
- **S33342: Correct with fixes F1, F2, F3.** The key arithmetic step checks: the set of $\tau$ with $\theta_\tau\otimes W_b$ in a fixed stabilizer span is a point or all of $\mathbb C$, and a point is rational over the field of the span. It works over $\mathbb Q(i)$, not just $\mathbb Q(\zeta_8)$, so it covers the $T$ state (S33461). (b), the dichotomy and rigidity are correct. (c) and (d) are implied by line 13's S33120. The claim "rigid is cheaper at $t=2$, $b=3$" was unsupported in the object because it had only $\sigma(3)\in\{3,4\}$. It is true: $\sigma(3)=4$ (S33460).
- **S33345: Correct (wording F3).** The direction is right: it uses only $\kappa_{\theta_2}\le\sigma$, which holds at every $t$. That $\kappa_{\theta_2}<\sigma$ can happen ($3<4$ at $b=3$) concerns the converse, which is not used. "Settled first" should read "necessary".
- **S33343: Correct (F4: cite Rasala for (F)).** The minimal-degree fact is true for $S_n$, $n\ge5$, and $A_n$, $n\ge6$. Sign vectors vanish, the 4-periodicity of [[S1664]] fails at weights $1,5$ once a block has size $\ge6$, and the Young-block sum is right. The class proof of R1 holds (blocks of size $\ge6$ covering more than $\frac35$ of $R$). Optional $+1$. There is no conflict with [[S0343]]: that card caps symmetrization of arbitrary decompositions, while S33343 assumes invariance of the span.
- **S33340: Correct**, re-derived independently by support sizes. **S33341: Correct.** It duplicates S33120 at $b=3$ and S33130 at $l=1$ (F1), and it is not sharp at generic $t$, where the value is $4$.
- **S33344:** well posed. It is implied by S32893, by S33126 and by S33122 via S33127. It is equivalent to the slope question for the $T$ state (S33461).
- **New S33460 (PROVED):** $\sigma(b)\ge\lceil b/2\rceil+2$ for $b\ge3$, and $\sigma(3)=\sigma(4)=4$. Span argument: a coefficient zero at a stabilizer point, then [[S0316]].
- **New S33461 (PROVED):** $\chi((|0\rangle+t|1\rangle)\otimes W_b)=\sigma(b)$ for all $t\notin\mathbb Q(i)$. The $T$ state is the worst case.
- Cards: `cards-27/` S33460, S33461 (S33462–S33479 unused). No ledger edits, no code.
