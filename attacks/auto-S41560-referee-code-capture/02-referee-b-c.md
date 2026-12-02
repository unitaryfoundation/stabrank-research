# Referee report on S41560, parts (b) and (c)

## Scope

Card: `ledger/cards/S41560-...-corrected.md`, parts (b) and (c) only.
Proof: `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.1, proofs of (b) (lines 106-115) and (c) (lines 117-126). Cited statements read: S4090(1), S4300(1)-(2), S4550. Parts (a) and (d) are out of scope. I formed the view below before reading `30-referee-27.md`.

Definition checked: $\kappa(k_0,\hat\Psi)$ is a maximum over the finitely many stabilizer codes of dimension $2^d$, $d\le k_0$ (joint $+1$ eigenspaces of abelian groups $H$ of signed Hermitian Paulis with $-I\notin H$, $|H|=2^{n-d}$). It is well defined, nondecreasing in $k_0$, equals $1$ for $k_0\ge n$, and $\|P_{\mathcal C}\psi\|_2^2=\max_{v\in\mathcal C,\|v\|=1}|\langle v|\psi\rangle|^2$, which is the form both proofs use.

## Checks

### (b1) Generating-function infimum bound

Reduction to $k=k_*$: $X^{\otimes n}$ is a Clifford, maps $D^n_k$ to $D^n_{n-k}$ and stabilizer codes to stabilizer codes of the same dimension; $\binom nk=\binom n{k_*}$. Correct.

Structure of a code (dimension $2^d$, $d\le k_0$). The kernel of the X-part map $X:H\to\mathbb F_2^n$ consists of the Hermitian elements $\pm Z^z$, i.e. $Z_0$, so $|H|=|Z_0|\,|U|$, $n-d=\log_2|Z_0|+u$ and $\dim A=n-\log_2|Z_0|=d+u$. Commutation of $g$ (X-part $a$) with $\pm Z^z\in Z_0$ is $a\cdot z=0$, so $U\le V(A)$. Every $v\in\mathcal C$ is supported on $A$ (a $+1$ eigenvector of $(-1)^bZ^z$ vanishes where $(-1)^{b+z\cdot x}=-1$), and for $a\in U$ the element $g_a=\sigma X^aZ^{z_a}$ gives $|v(x\oplus a)|=|v(x)|$. So $|v|$ is constant ($=w_\ell$) on each of the $2^d$ cosets $E_\ell$ of $U$ in $A$, and $2^u\sum_\ell w_\ell^2=1$. Correct.

Cauchy-Schwarz: $|\langle v|\hat D^n_k\rangle|\le\binom nk^{-1/2}\sum_\ell N_\ell w_\ell\le\binom nk^{-1/2}(\sum_\ell N_\ell^2)^{1/2}2^{-u/2}$, then $\sum_\ell N_\ell^2\le(\max_\ell N_\ell)\,|A\cap\Lambda_k|$. Correct.

Pivot bounds: S4090(1) (refereed) gives $N_\ell\le D_k(u)$ for the $u$-dimensional flat $E_\ell$ and $|A\cap\Lambda_k|\le D_k(d+u)\le D_k(k_0+u)$ ($D_k$ is nondecreasing in its argument). For $x\in(0,1]$, $D_k(m)\le\sum_{j\le k}\binom mj x^{j-k}\le x^{-k}(1+x)^m$. Multiplying gives (1.1): $2^{-u}\sum_\ell N_\ell^2\le x^{-k}y^{-k}\big(\frac{(1+x)(1+y)}2\big)^u(1+y)^{k_0}$. Correct.

Infimum: with $y\in(0,1)$ and $x=\frac{1-y}{1+y}\in(0,1)$ one has $1+x=\frac2{1+y}$, so the $u$-factor is $1$ for every $u$, and $x^{-k}y^{-k}=\big(\frac{1+y}{y(1-y)}\big)^k$. Since the bound holds for every code and every $y$, taking the max over codes and the inf over $y$ gives the first inequality of (b). Correct.

### (b2) The two simplified bounds

It suffices to show, with $r=k_0/k\ge0$ and $a=1+\sqrt2$ ($a^2=3+2\sqrt2$), that some $y\in(0,1)$ has $\frac{1+y}{y(1-y)}(1+y)^r\le er+a^2$; raising to the power $k$ and dividing by $\binom nk$ gives the middle bound.

- Choice $y=\frac1{r+a}\in(0,\sqrt2-1]$, $u_0=ay=\frac a{r+a}\in(0,1]$, $r=a(\frac1{u_0}-1)$. Then $ry=1-u_0$ and $(1+y)^r\le e^{ry}=e^{1-u_0}$. Also $\frac{1+y}{y(1-y)}=\frac{(a+u_0)/a}{(u_0/a)(a-u_0)/a}=\frac a{u_0}\cdot\frac{a+u_0}{a-u_0}$. So the left side is at most $\frac e{u_0}H(u_0)$ with $H(u)=a\frac{a+u}{a-u}e^{-u}=a(-1+\frac{2a}{a-u})e^{-u}$. Checked.
- Convexity. With $f(u)=-1+\frac{2a}{a-u}$, $H''=ae^{-u}(f''-2f'+f)$, $f'=\frac{2a}{w^2}$, $f''=\frac{4a}{w^3}$, $w=a-u$. So $f''-2f'+f=\frac{4a-4aw+2aw^2-w^3}{w^3}=\frac{q(w)}{w^3}$, matching the route. $q'(w)=-3w^2+4aw-4a$ has discriminant $16a^2-48a=16a(a-3)<0$ and negative leading coefficient, so $q'<0$ and $q$ is decreasing; on $w\in[a-1,a]=[\sqrt2,a]$, $q(w)\ge q(a)=a^3-4a^2+4a=a(a-2)^2>0$. So $H$ is strictly convex on $[0,1]$. Checked.
- Chord: $H(0)=a$; $H(1)=a\frac{a+1}{a-1}e^{-1}$ and $\frac{a+1}{a-1}=\frac{2+\sqrt2}{\sqrt2}=a$, so $H(1)=a^2/e$. Then $\frac e{u_0}H(u_0)\le\frac e{u_0}\big(a+(\frac{a^2}e-a)u_0\big)=ea(\frac1{u_0}-1)+a^2=er+a^2$. Checked.
- At $k_0=0$ the choice is $y=\sqrt2-1$ and $\frac{1+y}{y(1-y)}=\frac{\sqrt2}{(\sqrt2-1)(2-\sqrt2)}=(1+\sqrt2)^2$, so the chain is equality there and reproduces S4300(1)-(2)'s $(3+2\sqrt2)^{k_*}/\binom nk$.
- Last bound: $\binom n{k_*}\ge(n/k_*)^{k_*}$ gives $\big(\frac{ek_0/k_*+a^2}{n/k_*}\big)^{k_*}=\big(\frac{ek_0+(3+2\sqrt2)k_*}n\big)^{k_*}$. Correct.

### (b3) Large-$c$ entropy bound

- Bound (1.1) holds with $d$ (the actual code dimension) in place of $k_0$, because the pivot bound was applied to $\dim A=d+u$ before the step $d\le k_0$. Correct.
- Choice $x=y=\frac c{1-c}$. For $c\in[c^*,\frac12]$, $x\in[\sqrt2-1,1]$ (at $c^*$: $\frac{1-1/\sqrt2}{1/\sqrt2}=\sqrt2-1$), so $x\le1$ (needed for the binomial-sum bound) and $\frac{(1+x)^2}2\ge1$. This is exactly where $c\ge c^*$ enters: it lets the unknown $u$ be replaced by its maximum $n-d$ (since $u=n-d-\log_2|Z_0|\le n-d$). Below $c^*$ the base is $<1$ and the step fails, as S4300 also notes.
- Algebra: $x^{-2k}\big(\frac{(1+x)^2}2\big)^{n-d}(1+x)^d=\big[x^{-2c}\frac{(1+x)^2}2\big]^n\big(\frac2{1+x}\big)^d$. With $1+x=\frac1{1-c}$: $x^{-2c}(1+x)^2/2=c^{-2c}(1-c)^{2c-2}/2=2^{2H_2(c)-1}$ and $\frac2{1+x}=2(1-c)$. Checked.
- $2(1-c)\ge1$ for $c\le\frac12$, so $(2(1-c))^d\le(2(1-c))^{k_0}$. Correct.
- Division by $\binom n{k_*}\ge2^{H_2(c)n}/\sqrt{8nc(1-c)}$ gives $\sqrt{8nc(1-c)}\,2^{-(1-H_2(c))n}(2(1-c))^{k_0}$. This binomial inequality is the standard MacWilliams-Sloane bound (valid for $0<k_*<n$); it is used in S4300's proof but is not part of S4300's Statement (minor citation point, Issue 1). At $k_0=0$ the result coincides with S4300(2)'s $\gamma$ display for $c\ge c^*$.

### (c1) One-qubit $T$-contraction law

Code $\mathcal C$ on $\{1\}\cup R$ of dimension $2^k$, $k\le k_0$, $|H|=2^{1+n_R-k}$. Split by $H_1=H\cap(\mathcal P_1\otimes I_R)$ and the projective image $\pi_1(H)\le\mathcal P_1/\text{phases}\cong\mathbb F_2^2$, kernel $I\otimes H_R^{(I)}$. The cases are exhaustive ($H_1$ trivial or not; image of order $1,2,4$). $H_1$ has at most one non-identity element, since distinct non-identity one-qubit Paulis anticommute.

- Case 1 ($\pm P_1\otimes I\in H$, $P_1\in\{X,Y,Z\}$). Every $g\in H$ commutes with it, so its first letter is $I$ or $P_1$; multiplying by $P_1\otimes I$ shows $H=\langle P_1\otimes I\rangle\cdot(I\otimes H_R)$ with $H_R=\{Q:I\otimes Q\in H\}$, $|H_R|=2^{n_R-k}$, $-I\notin H_R$. So $\mathcal C=|\phi_1\rangle\otimes\mathcal C_R$ with $\mathcal C_R$ a stabilizer code of dimension $2^k$ (the route asserts this without the two-line argument; Issue 2). Capture $=|\langle\phi_1|T\rangle|^2\|P_{\mathcal C_R}\hat\Phi\|^2$. Over the six one-qubit stabilizer states $|\langle\phi|T\rangle|^2\in\{\frac12,\frac{1\pm1/\sqrt2}2\}$, maximum $\frac{2+\sqrt2}4=\cos^2(\pi/8)$. Correct.
- Subcase 2a (image trivial). $H=I\otimes H_R^{(I)}$ with $|H_R^{(I)}|=2^{1+n_R-k}\le2^{n_R}$, so $k\ge1$ and $\mathcal C=\mathbb C^2\otimes\mathcal C_R$, $\dim\mathcal C_R=2^{k-1}$; capture $\le\kappa(k-1,\hat\Phi)\le\kappa(k_0-1,\hat\Phi)$. Correct; impossible at $k_0=0$.
- Subcase 2b (image $\{I,P_1\}$). All elements are $I\otimes Q$ or $P_1\otimes Q$ ($Q$ signed Hermitian), so they commute with $P_1\otimes I$ and act on $|\phi_\pm\rangle\otimes R$ as $Q$, resp. $\pm Q$. The restriction maps $H\to H_\pm$ are homomorphisms; the kernel and the preimage of $-I_R$ consist of elements $\pm P_1\otimes I$ or $-I$, excluded by $H_1=\{I\}$ and $-I\notin H$. So $|H_\pm|=2^{1+n_R-k}$, $-I\notin H_\pm$, $k\ge1$, $\dim\mathcal C_\pm=2^{k-1}$. Then $P_{\mathcal C}=|\phi_+\rangle\langle\phi_+|\otimes P_{\mathcal C_+}+|\phi_-\rangle\langle\phi_-|\otimes P_{\mathcal C_-}$ and the capture is a convex combination of $\|P_{\mathcal C_\pm}\hat\Phi\|^2\le\kappa(k_0-1,\hat\Phi)$. Correct.
- Subcase 2c (image all of $\mathbb F_2^2$). Take $X\otimes Q_X$, $Z\otimes Q_Z\in H$; commutation forces $Q_XQ_Z=-Q_ZQ_X$; both commute with $H_R^{(I)}$, $|H_R^{(I)}|=|H|/4=2^{n_R-k-1}$. If $\pm Q_Z\in H_R^{(I)}$ then $\pm Z\otimes I\in H$, contradiction; so $H_+=\langle H_R^{(I)},Q_Z\rangle$ has order $2^{n_R-k}$, no $-I$, and $\dim\mathcal C_+=2^k$. Same for $\langle H_R^{(I)},\pm Q_X\rangle$. Writing $v=|0\rangle a+|1\rangle b$: $Z\otimes Q_Z$ gives $Q_Za=a$; $X\otimes Q_X$ gives $b=Q_Xa$; $H_R^{(I)}$ fixes $a$. So $v=\frac1{\sqrt2}(|0\rangle w+|1\rangle Q_Xw)$, $w\in\mathcal C_+$ unit. Then $(\langle T|\otimes I)v=\frac12(I+\omega Q_X)w=\frac{1+\omega}2\Pi_+w+\frac{1-\omega}2\Pi_-w$ with $\omega=e^{-i\pi/4}$, $\Pi_\pm=\frac{I\pm Q_X}2$ (identity checked coefficientwise). $\langle w|Q_X|w\rangle=\langle w|Q_XQ_Z|w\rangle=-\langle w|Q_ZQ_X|w\rangle=-\langle w|Q_X|w\rangle=0$, so $\|\Pi_\pm w\|^2=\frac12$, and $\Pi_\pm w$ lies in the code of $\langle H_R^{(I)},\pm Q_X\rangle$ (dimension $2^k$). Hence $|\langle v|T\otimes\hat\Phi\rangle|\le\frac{|1+\omega|+|1-\omega|}{2\sqrt2}\sqrt{\kappa(k_0,\hat\Phi)}=\frac{\cos(\pi/8)+\sin(\pi/8)}{\sqrt2}\sqrt{\kappa}=\cos(\pi/8)\sqrt\kappa$, using $\cos\theta+\sin\theta=\sqrt2\cos(\theta-\pi/4)$. Correct.

Hand test ($n_R=1$, $k=0$, $H=\langle XX,ZZ\rangle$, $v$ = Bell state): $(\langle T|\otimes I)v=\frac12(|0\rangle+\omega|1\rangle)$, so the capture is $\frac12|\langle\Phi|T^*\rangle|^2$; for $\Phi=|+\rangle$ it is $\frac12\cos^2(\pi/8)\le\cos^2(\pi/8)$, and for $\Phi=T^*$ it is $\frac12\le\cos^4(\pi/8)\approx0.729$. Consistent.

### (c2) Exact value of $\kappa(k_0, T^{\otimes n})$

Upper bound. Claim, for all $m\ge0$ and all $k_0\ge0$: $\kappa(k_0,T^{\otimes m})\le\cos^{2(m-k_0)}(\pi/8)$. For $k_0\ge m$ the right side is $\ge1$ and the claim is trivial; base $m=0$ holds. For $m\ge1$, $k_0\le m-1$: the first term is $\cos^2\cdot\cos^{2(m-1-k_0)}=\cos^{2(m-k_0)}$ and (if $k_0\ge1$) the second is $\cos^{2((m-1)-(k_0-1))}=\cos^{2(m-k_0)}$. So the induction closes. The route states the induction only for $0\le k_0\le n$, but the step at $k_0=n$ calls $\kappa(n,T^{\otimes(n-1)})$, outside that range; it is $1$, so nothing breaks, but the inductive claim should be stated for all $k_0\ge0$ (Issue 3, minor).

Lower bound. $\mathcal C=(\mathbb C^2)^{\otimes k_0}\otimes|+\rangle^{\otimes(n-k_0)}$ is the stabilizer code of $\langle X_{k_0+1},\dots,X_n\rangle$, dimension $2^{k_0}$, and $\|P_{\mathcal C}T^{\otimes n}\|^2=|\langle+|T\rangle|^{2(n-k_0)}=\big(\frac{|1+e^{i\pi/4}|^2}4\big)^{n-k_0}=\cos^{2(n-k_0)}(\pi/8)$. Correct.

Edge case $k_0=0$: the law reads $F_S(T\otimes\hat\Phi)\le\cos^2(\pi/8)F_S(\hat\Phi)$ (Subcases 2a, 2b cannot occur since they force $k\ge1$), and the formula gives $F_S(T^{\otimes n})=\cos^{2n}(\pi/8)$, the known multiplicativity value. Consistent with S4550 at $\ell=n-k_0$, which (refereed) gives the same upper bound for $T^{\otimes n}$ by a different proof. Note the contraction law against an arbitrary $\hat\Phi$ is strictly more general than S4550 and is proved here independently.

Small cases. $n=1$: $\kappa(0,T)=\cos^2(\pi/8)$, $\kappa(1,T)=1$. $n=2$, $k_0=1$: codes $\langle X_1\rangle$ give $\cos^2(\pi/8)\approx0.854$; $\langle X_1X_2\rangle$ gives $\frac12(1+\langle X\rangle^2)=\frac34$; $\langle Z_1Z_2\rangle$ gives $\frac12$; all $\le\cos^2(\pi/8)$, as predicted.

## Issues

No counterexample to any clause of (b) or (c) was found; every inequality was re-derived. The issues are presentational.

1. (minor, b) The entropy branch divides by $\binom n{k_*}\ge2^{H_2(c)n}/\sqrt{8nc(1-c)}$ and cites S4300 for it. That inequality appears in S4300's proof, not in its Statement. It is the standard bound (MacWilliams-Sloane, Ch. 10, Lemma 7, valid for $0<k_*<n$), so the step is true; the citation should name the standard lemma, or S4300's $\gamma$ display should be used directly.
2. (minor, c) Case 1 asserts $\mathcal C=|\phi_1\rangle\otimes\mathcal C_R$ with $\mathcal C_R$ a stabilizer code of dimension $2^k$ without proof. The missing step is two lines (see (c1)): every element has first letter $I$ or $P_1$, and $H_R=\{Q:I\otimes Q\in H\}$ has order $|H|/2$ and avoids $-I$. Similarly Subcase 2b asserts $|H_\pm|=|H|$ and $-I\notin H_\pm$ from "$H_1=\{I\}$" alone; the restriction-homomorphism argument in (c1) fills it.
3. (minor, c) The induction to $T^{\otimes n}$ is stated for $0\le k_0\le n$, but the step at $k_0=n$ uses $\kappa(n,T^{\otimes(n-1)})$, outside the range. Fix: state the inductive claim for all $k_0\ge0$ (for $k_0\ge m$ the bound $\cos^{2(m-k_0)}(\pi/8)\ge1$ is trivial). The conclusion is unaffected.
4. (minor, b) Notation: the proof of (b) uses $c$ both for $\log_2|Z_0|$ and for $k_*/n$, and $U$ for the X-image (clashing with (d)). No step depends on the clash.

Comparison with `30-referee-27.md` Section 2.1 (read after the above): Referee 30 also finds (b) and (c) sound and made no Statement change to (b), (c) beyond the S4550 attribution. I agree. Referee 30 did not flag Issues 1-3; they do not change the verdicts.

## Verdict

- (b): Correct. The infimum bound, the middle bound $(e\frac{k_0}{k_*}+3+2\sqrt2)^{k_*}/\binom n{k_*}$ (strict convexity of $H$ and the chord bound checked), the last bound, and the $c\ge c^*$ entropy bound (where $c\ge c^*$ is exactly what makes $\frac{(1+x)^2}2\ge1$) all hold as stated for $n\ge2$, $1\le k\le n-1$, $0\le k_0\le n$. Issues 1 and 4 are citation and notation points.
- (c): Correct. The one-qubit contraction law holds against arbitrary $\hat\Phi$ (all four cases checked, including $k_0=0$ where only Case 1 and Subcase 2c occur), and $\kappa(k_0,T^{\otimes n})=\cos^{2(n-k_0)}(\pi/8)$ holds with both directions, the lower bound attained by $(\mathbb C^2)^{\otimes k_0}\otimes|+\rangle^{\otimes(n-k_0)}$. Issues 2 and 3 are omitted routine steps.
