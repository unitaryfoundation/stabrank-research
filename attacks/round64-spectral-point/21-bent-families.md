# Line 21: bent-like families and the target TE

Round 64, wave 3, line 21. Continues `10-short-relations.md`. Date: 2026-11-26.

Pure reasoning, no computation, nothing refereed. Cards proposed: S41720–S41730. Reads `00-brief.md`, `10` (all), `03` (Sections 3.3, 4), `04` (Sections 1, 3), and the summary of `12`.

## 0. Summary

TE for all full-support families is **not proved**, and no counterexample was found. TE is proved for two new classes that contain bent-like, ill-conditioned families: the first at constant error in $\ell_2$, the second at sup error $2^{-0.44m}$, neither using $c_T$.

- **One cluster around any spread centre (Theorem 3.2, Corollary 3.3).** If every term is $s^0\ell_i$ with $s^0$ a fixed full-support function and $\ell_i$ in line 10's covered class ($\mathrm{rk}_\Delta(\ell_i)\le r$), then the span captures at most $(R\,2^r(3/4)^m\,\mathcal E_{b^0}2^{-m})^{1/2}$ of $\tau_m$ in $\ell_2$. Here $\mathcal E_b=\sum_S2^{|S|}[\text{the induced graph on }S\text{ has even degrees}]$ comes from an exact fourth-moment identity for the spectrum of $\tau_m\cdot s$ (Lemma 3.1), and $\mathcal E_b\le2^{m+2}$ for most $b$. So TE holds for $R<2^{-r-4}(4/3)^m$ around a generic centre: all terms have $\mathrm{rk}_\Delta\approx m$, and the family may be linearly dependent.
- **Covered families mixed with gap families (Theorem 4.2, Corollary 4.3).** If the bent-like part lies in the span of a well-conditioned set of $\kappa$-bent functions (true for rank-distance codes, for generic families, and for unions of clusters of radius $r$ at mutual rank distance at least $2\log_2(R2^r)+2$), and the rest is killed by product functionals, then the distance to $\tau_m$ is at least $2^{-0.44m}$, for exponentially many terms. The proof is the non-flatness idea of the brief made quantitative: Parseval over the product functionals that kill the covered part controls the coefficients of the bent part, and a flat spectrum cannot reach $|F\tau_m|=2^{0.886(m-k)-0.386k}$ at a low level $k$.

Supporting facts: the exact Gauss-sum lemma (spectrum of a full-support function is $0$ or $2^{(m+\kappa_y)/2}$; line 10's survival bound is an equality); two-term "collision" relations, which exist for fewer than $m/3$ bent functions in a common frame (Chevalley–Warning) and for a covered family plus one function.

**Barriers.** (i) Every nonzero functional is non-orthogonal to at least half of the full-support functions, so a generic family of size $R$ has no relation made of fewer than $R/8m$ product functionals: for generic bent-like terms the certificate must be dense, a coefficient bound and not a kill (Proposition 5.1). (ii) Restriction to subcubes or block subcubes cannot bring a generic term into line 10's class: its diagonal-free rank stays above $d-O(\sqrt{m\log m})$ under every restriction (Proposition 5.3). (iii) The exact bound on small subcubes and type counting never apply at the same dimension.

**Main obstruction.** Two mechanisms work and they do not combine. Exact kills by (twisted) product functionals handle one centre with any conditioning. Coefficient control handles many centres but needs a well-conditioned hull, hence gaps between scales. For two covered clusters $U_1+s^0U_2$ around bent-separated centres, with no junta structure, neither applies. Captures would add if the two spans were nearly orthogonal (Proposition 6.1), and this is Question AN: an operator-norm bound $\|P_{U_1}\,s^0\,P_{U_2}\|\le2^{-cm}$. I can prove it in rank one and with a trace bound that loses a factor $\eta\eta'2^m$, which is fatal because product-functional survival is never below $(3/4)^m>2^{-m/2}$.

## 1. Setting: the $\mathbb Z_4^m$ transform, levels, Gauss sums

Notation of line 10: $\langle\lambda,f\rangle=\sum_x\lambda_xf(x)$ (bilinear), $W=\mathrm{span}(s_1,\dots,s_R)$, $D_y=\mathrm{diag}(y)$, $Q_b(x)=\sum_{j<k}b_{jk}x_jx_k$. Constants: $C=2\cos\frac\pi8=2^{0.886}$, $S=2\sin\frac\pi8=2^{-0.386}$, $t=S/C=\tan\frac\pi8=\sqrt2-1$.

**The transform.** For $\beta\in\mathbb Z_4^m$ let $\lambda_\beta(x)=i^{-\beta\cdot x}$ and $Ff(\beta)=\langle\lambda_\beta,f\rangle$. Up to a unit, $\lambda_\beta=\bigotimes_j\psi_{\beta_j+2}$ in the notation of line 10, so $\{\lambda_\beta\}$ are the $4^m$ product functionals of type $X/Y$, and $\beta$ uniform is the distribution $\mathcal D_0$. For any function $f$ put $\sigma_0(f)=\Pr_\beta[Ff(\beta)\ne0]$.

- (F1, Parseval) $\sum_{\beta\in\mathbb Z_4^m}|Ff(\beta)|^2=4^m\|f\|_2^2$. *Proof.* $\sum_\beta i^{-\beta\cdot(x-x')}=4^m[x=x']$, because $x-x'\in\{-1,0,1\}^m$ vanishes mod 4 only if it is $0$. $\square$
- (F2, levels) $F\tau_m(\beta)=\prod_j(1+\zeta i^{-\beta_j})$ and $|1+\zeta i^{-\beta_j}|=C$ for $\beta_j\in\{0,1\}$, $=S$ for $\beta_j\in\{2,3\}$. So $|F\tau_m(\beta)|=\Theta_k:=C^{m-k}S^k$, where $k=k(\beta)=\#\{j:\beta_j\in\{2,3\}\}$ is the *level* of $\beta$. A fraction $2^{-m}\binom mk$ of all $\beta$ has level $k$. For $k<k'$: $\Theta_k-\Theta_{k'}=\Theta_k(1-t^{k'-k})\ge(1-t)S^m$.
- (F3) $\|\lambda_\beta\|_1=2^m$, and $\|f\|_\infty\le\max_\beta|Ff(\beta)|\le2^m\|f\|_\infty$.
- (F4, frames) A *frame* is a coset $\mathcal F=\beta_0+2\mathbb F_2^m$. $e\mapsto Ff(\beta_0+2e)$ is the Walsh transform of $f\lambda_{\beta_0}$, so $\sum_{\beta\in\mathcal F}|Ff(\beta)|^2=2^m\|f\|_2^2$.

**Data of a full-support function.** $s=i^q$, $q(x)=c+a\cdot x+2Q_b(x)$. Put $M_s=b+D_{a\bmod2}$ (a symmetric matrix over $\mathbb F_2$; it determines $s$ up to a sign character and a unit). For $\beta\in\mathbb Z_4^m$ let $y=(a-\beta)\bmod2$, $K_y=\ker(b+D_y)$, $\kappa_y=\dim K_y$, and for $h\in\{0,1\}^m$
$$\ell_\beta(h)=(a-\beta)\cdot h+2Q_b(h)\in\mathbb Z_4,\qquad\text{so that }s\,\lambda_\beta=i^{c+\ell_\beta}.$$
With $\oplus$ the addition of $\mathbb F_2^m$:
$$\ell_\beta(x\oplus h)\equiv\ell_\beta(x)+\ell_\beta(h)+2\,x^T(b+D_y)h\pmod4.\tag{1}$$
*Proof of (1).* For $h_j=1$ the integer $x_j$ changes by $1-2x_j$, so the linear part changes by $(a-\beta)\cdot h-2\sum_j(a_j-\beta_j)h_jx_j\equiv(a-\beta)\cdot h+2x^TD_yh$. And $Q_b(x\oplus h)\equiv Q_b(x)+Q_b(h)+x^Tbh\pmod2$ since $b$ is symmetric with zero diagonal. $\square$

**Lemma 1.1 (Gauss sums of full-support stabilizer functions). PROVED.**
1. On $K_y$ the function $\ell_\beta$ takes values in $\{0,2\}$ and $h\mapsto i^{\ell_\beta(h)}$ is a character $\chi_\beta$ of $K_y$.
2. $|Fs(\beta)|^2=2^{m+\kappa_y}$ if $\chi_\beta$ is trivial, and $Fs(\beta)=0$ otherwise.
3. In each frame, with $y$ its common value: exactly $2^{m-\kappa_y}$ of the $2^m$ points $\beta$ have $\chi_\beta$ trivial, and they form an affine subspace $\beta_1+2E$, $E\le\mathbb F_2^m$ of codimension $\kappa_y$.

*Proof.* (1) By (1) with $x,h\in K_y$, $\ell_\beta$ is additive on $K_y$; with $x=h$: $0=\ell_\beta(0)=2\ell_\beta(h)$. (2) $Fs(\beta)=i^c\Sigma$ with $\Sigma=\sum_xi^{\ell_\beta(x)}$, and by (1)
$$|\Sigma|^2=\sum_{x,h}i^{\ell_\beta(x\oplus h)-\ell_\beta(x)}=\sum_hi^{\ell_\beta(h)}\sum_x(-1)^{x^T(b+D_y)h}=2^m\sum_{h\in K_y}\chi_\beta(h).$$
(3) $\ell_{\beta+2\epsilon}(h)=\ell_\beta(h)+2\epsilon\cdot h$, so $\chi_{\beta+2\epsilon}=\chi_\beta\cdot(-1)^{\epsilon\cdot h}$; the $\epsilon$ for which this is trivial on $K_y$ form a coset of $K_y^\perp$. $\square$

**Corollary 1.2. PROVED.**
- (a) $\sigma_0(s)=\mathbb E_y\,2^{-\kappa_y}$ exactly ($y$ uniform). This is the equality that line 10 expected in the first inequality of its Lemma 2.3.
- (b) Call $s$ *$\kappa$-bent* if $\mathrm{rk}_\Delta(s)\ge m-\kappa$, that is $\kappa_y\le\kappa$ for all $y$. Then $|Fs(\beta)|\le2^{(m+\kappa)/2}$ for every $\beta$: the spectrum is flat up to $2^{\kappa/2}$.
- (c) No $s$ is $0$-bent, and every $s$ has a frame with $\kappa_y=0$: for every $b$ (and $m\ge1$) the number of $y$ with $b+D_y$ singular is odd, and so is the number with $b+D_y$ nonsingular.
- (d) For full-support $s,s'$ define the *rank distance* $d(s,s')=\mathrm{rank}(M_s+M_{s'})$ (a metric). Then $|\langle\bar s,s'\rangle|\in\{0,\,2^{m-d(s,s')/2}\}$.

*Proof.* (a), (b) from Lemma 1.1. (c) Expanding every column of $b+D_y$ as a column of $b$ plus $y_je_j$ gives $\det(b+D_y)=\sum_{S\subseteq[m]}\det(b[S^c])\prod_{j\in S}y_j$ over $\mathbb F_2$, with coefficient $1$ at $S=[m]$. Since $\sum_y\prod_{j\in S}y_j=2^{m-|S|}$ is odd only for $S=[m]$, the function $y\mapsto\det(b+D_y)$ equals $1$ an odd number of times, and $2^m$ is even. (d) $\bar ss'$ is a full-support stabilizer function with data $(a'-a,\,b+b')$; apply Lemma 1.1 at $\beta=0$, where $b+b'+D_{(a'-a)\bmod2}=M_s+M_{s'}$. $\square$

**Lemma 1.2a (survival is never below $(3/4)^m$). PROVED.** For every full-support stabilizer function $s$ on $\mathbb F_2^m$: $\sigma_0(s)\ge(3/4)^m$, with equality for $b=0$. So the union bound of line 10 over $\mathcal D_0$ can never handle more than $(4/3)^m$ full-support terms, and every sum $\eta$ of survival numbers in this note is at least $(3/4)^m>2^{-m/2}$.

*Proof.* Induction on $m$ through Corollary 1.2(a). Fix $y'=(y_1,\dots,y_{m-1})$, let $M'$ be the principal submatrix of $b+D_y$ on the first $m-1$ indices (it does not depend on $y_m$) and $\rho=\mathrm{rank}\,M'$. A symmetric matrix of rank $\rho$ has a nonsingular principal $\rho\times\rho$ submatrix (if the rows in $I$ form a basis of the row space, the columns in $I$ form a basis of the column space, and then $M'[I,I]$ is nonsingular); call it $N$. The principal submatrix of $b+D_y$ on $I\cup\{m\}$ has determinant $\det N\cdot(y_m+b_{mm}'')$ with $b''_{mm}=v^TN^{-1}v$ independent of $y_m$, so it is nonsingular for exactly one value of $y_m$. For that value $\mathrm{corank}(b+D_y)\le m-\rho-1=\mathrm{corank}\,M'$, and for the other $\mathrm{corank}(b+D_y)\le\mathrm{corank}\,M'+1$. Hence $\mathbb E_{y_m}2^{-\kappa_y}\ge\frac34\,2^{-\mathrm{corank}M'}$, and $M'=b'+D_{y'}$ for the restriction $b'$ of $b$. For $b=0$, $\kappa_y=m-|y|$ and $\mathbb E_y2^{-(m-|y|)}=(3/4)^m$. $\square$

**Lemma 1.3 (junta form; hull of a ball). PROVED.** Let $s,s^0$ be full-support stabilizer functions with $d(s,s^0)=\rho$. Then $s=s^0\cdot(-1)^{u\cdot x}\,G(\Pi x)$ for some $u\in\mathbb F_2^m$, a linear map $\Pi:\mathbb F_2^m\to\mathbb F_2^\rho$ and a function $G$ on $\mathbb F_2^\rho$. Consequently $s$ lies in the span of $2^\rho$ functions $s^0\cdot(-1)^{w\cdot x}$, which are pairwise orthogonal and have the same matrix $M_{s^0}$ and the same $\mathrm{rk}_\Delta$ as $s^0$.

*Proof.* $\sigma=s\overline{s^0}=i^{c+\ell_0}$ is a full-support function with $M_\sigma=M_s+M_{s^0}$ (Corollary 1.2(d)). Let $K=\ker M_\sigma$. By (1) and Lemma 1.1(1) at $\beta=0$: $\sigma(x\oplus h)=\chi(h)\sigma(x)$ for $h\in K$, with $\chi$ a $\pm1$ character of $K$. Extend $\chi$ to $(-1)^{u\cdot x}$. Then $\sigma(x)(-1)^{u\cdot x}$ is invariant under translation by $K$, hence a function of the class of $x$ in $\mathbb F_2^m/K\cong\mathbb F_2^\rho$, and such functions are spanned by the $2^\rho$ sign characters $(-1)^{v\cdot x}$, $v\in K^\perp$. $\square$

**Lemma 1.4 (frame duality). PROVED.** Let $\beta_0\in\mathbb Z_4^m$, $y=(a-\beta_0)\bmod2$, and suppose $M=b+D_y$ is nonsingular, $N=M^{-1}$. Then for all $e\in\mathbb F_2^m$
$$Fs(\beta_0+2e)=Fs(\beta_0)\cdot i^{-\tilde q(e)},\qquad\tilde q(e):=\ell_{\beta_0}(Ne),$$
and $\tilde q(e\oplus d)\equiv\tilde q(e)+\tilde q(d)+2e^TNd\pmod4$, $\tilde q(e)\equiv(Ny)\cdot e\pmod2$. If $M$ is singular, $e\mapsto Fs(\beta_0+2e)$ is supported on an affine subspace of codimension $\kappa_y$.

*Proof.* Substitute $x\to x\oplus h$ with $h=Ne$ in $\Sigma(e)=\sum_xi^{\ell_{\beta_0}(x)}(-1)^{e\cdot x}$ and use (1): $\Sigma(e)=i^{\ell_{\beta_0}(h)}(-1)^{e\cdot h}\sum_xi^{\ell_{\beta_0}(x)}(-1)^{x\cdot(Mh+e)}=i^{\ell_{\beta_0}(h)}(-1)^{e\cdot h}\Sigma(0)$. From (1) with $x=h$: $2\ell_{\beta_0}(h)\equiv2h^TMh=2e\cdot h$, so $(-1)^{e\cdot h}=(-1)^{\ell_{\beta_0}(h)}$ and $\Sigma(e)=i^{-\ell_{\beta_0}(h)}\Sigma(0)$. The rule for $\tilde q$ is (1) at the points $Ne,Nd$; mod 2, $\ell_{\beta_0}(h)\equiv y\cdot h$. The singular case is Lemma 1.1(3). $\square$

**Remark 1.5 (what bent-like means; the $H$-picture).** In the frame $\beta_0=0$, $Ff(2e)=\hat f(e)$ is the Walsh–Hadamard transform, and $\hat\tau_m(e)=(1+\zeta)^m(-i\,t)^{|e|}$. So TE is equivalent (with $B$ changed by at most $1$) to the same statement for the target $\rho_m(e)=t^{|e|}$, which is real, positive, and decreasing in the weight: the $H$-state. In a frame, low rank of $b+D_y$ is small support (Lemma 1.4), and item 2 of line 10's Theorem 3.1 is item 1 in a random frame. *Bent-like* ($\kappa$-bent with $\kappa=o(m)$) means: nearly full support in all $2^m$ frames. In such a frame every term has modulus one at every point while the target ranges from $1$ to $t^m=2^{-1.27m}$. This is the non-flatness that Sections 2 to 4 exploit. PROVED (the two transforms are Clifford; the factor between sup norms is at most $2^m$ by (F3)).

## 2. Non-flatness with one or two product functionals

**Proposition 2.1 (coefficient mass). PROVED.** Let $g=\sum_ic_is_i$ with all $s_i$ $\kappa$-bent and $\|g-\tau_m\|_\infty\le\epsilon$. Then $\|c\|_1\ge2^{-(m+\kappa)/2}(C^m-2^m\epsilon)$. For $\epsilon\le\frac12\cos^m\frac\pi8$ this is $\|c\|_1\ge\frac12\,2^{0.386m-\kappa/2}$. (For arbitrary full-support terms the same argument through overlaps gives only the extent bound $2^{0.114m}$.)

*Proof.* At a point $\beta$ of level $0$: $C^m=|F\tau_m(\beta)|\le|Fg(\beta)|+2^m\epsilon\le\|c\|_1\max_i|Fs_i(\beta)|+2^m\epsilon$, and Corollary 1.2(b). $\square$

This is what one functional gives: a lower bound on coefficients, never on $R$. A bound on $R$ needs either exact kills or control of $\|c\|$.

**Lemma 2.2 (collision principle). PROVED.** Let $\beta,\beta'\in\mathbb Z_4^m$ have different levels and suppose there is $\omega\in\mathbb C$, $|\omega|=1$, with $Fs_i(\beta)=\omega\,Fs_i(\beta')$ for all $i\le R$. Then $\lambda=\lambda_\beta-\omega\lambda_{\beta'}$ kills $W$ and
$$\|g-\tau_m\|_\infty\ \ge\ \frac{|\langle\lambda,\tau_m\rangle|}{\|\lambda\|_1}\ \ge\ \frac{(1-t)S^m}{2^{m+1}}=\frac{1-t}2\sin^m\frac\pi8\qquad(g\in W).$$

*Proof.* $|\langle\lambda,\tau_m\rangle|\ge\big||F\tau_m(\beta)|-|F\tau_m(\beta')|\big|\ge(1-t)S^m$ by (F2), $\|\lambda\|_1\le2^{m+1}$, and Lemma 1.1 of line 10. $\square$

A collision relation is a sum of two product functionals: the simplest composite relation, and unbalanced for a reason that has nothing to do with integrality (the two pairings have different moduli). It is the relation form of "the spectrum of $\tau_m$ is not flat".

**Proposition 2.3 (a covered family plus one arbitrary full-support function). PROVED.** Let $m\ge100$, let $A$ be a set of stabilizer functions with $\eta=\sum_{s\in A}\sigma_0(s)<\frac14$, and $s_1$ any full-support stabilizer function. Then every $g\in\mathrm{span}(A\cup\{s_1\})$ has $\|g-\tau_m\|_\infty\ge\frac{1-t}2\sin^m\frac\pi8$.

*Proof.* $\Lambda_A=\{\beta:Fs(\beta)=0\ \forall s\in A\}$ has at least $\frac34 4^m$ points. If $Fs_1(\beta)=0$ for some $\beta\in\Lambda_A$, then $\lambda_\beta$ kills everything and the bound is line 10's. Otherwise split $\Lambda_A$ into the classes $\Lambda^\kappa=\{\beta\in\Lambda_A:|Fs_1(\beta)|^2=2^{m+\kappa}\}$, $0\le\kappa\le m$ (Lemma 1.1). If some class contains two points of different levels, Lemma 2.2 applies with $\omega=Fs_1(\beta)/Fs_1(\beta')$. If not, each class lies in one level, so $|\Lambda^\kappa|\le2^m\binom m{\lfloor m/2\rfloor}\le4^m/\sqrt m$, and also $|\Lambda^\kappa|\le4^m2^{-\kappa}$ by (F1). With $\kappa_1=\lceil\frac12\log_2m\rceil$: $|\Lambda_A|\le\kappa_1\,4^m/\sqrt m+2\cdot4^m2^{-\kappa_1}\le4^m(\frac12\log_2m+3)/\sqrt m<\frac34 4^m$ for $m\ge100$, a contradiction. $\square$

**Proposition 2.4 (two-term relations for fewer than $m/3$ functions bent in a common frame). PROVED, using the Chevalley–Warning theorem.** Let $s_1,\dots,s_k$ be full-support stabilizer functions and $\beta_0\in\{0,1\}^m$ such that every $M_i=b_i+D_{y_i}$, $y_i=(a_i-\beta_0)\bmod2$, is nonsingular. If $3(k-1)<m$ there are $e^*\ne0$ and a unit $\omega\in\{\pm1,\pm i\}$ such that $\lambda=\lambda_{\beta_0}-\omega\lambda_{\beta_0+2e^*}$ kills all $s_i$. Hence $\|g-\tau_m\|_\infty\ge\frac{1-t}2\cos^m\frac\pi8>0.29\cdot2^{-0.114m}$ for all $g$ in their span.

*Proof.* By Lemma 1.4, $Fs_i(\beta_0+2e)=Fs_i(\beta_0)\,i^{-\tilde q_i(e)}$ with $Fs_i(\beta_0)\ne0$. It suffices to find $e^*\ne0$ with $\tilde q_i(e^*)=\tilde q_1(e^*)$ for all $i$; then $\omega=i^{\tilde q_1(e^*)}$. Let $n_i=N_iy_i$ and $E_0=\{e:(n_i+n_1)\cdot e=0,\ 2\le i\le k\}$, of dimension $n\ge m-k+1$. On $E_0$ the differences $\tilde q_i-\tilde q_1$ are even; put $P_i=(\tilde q_i-\tilde q_1)/2:E_0\to\mathbb F_2$. By Lemma 1.4, $P_i(0)=0$ and $P_i(e\oplus d)+P_i(e)+P_i(d)=e^T(N_i+N_1)d$ is bilinear, so in coordinates of $E_0$ each $P_i$ is a polynomial of degree at most $2$. The $k-1$ polynomials have total degree at most $2(k-1)<n$, so by Chevalley–Warning the number of their common zeros is even; $0$ is one, so there is another, $e^*$. The levels of $\beta_0$ and $\beta_0+2e^*$ are $0$ and $|e^*|>0$, so $|\langle\lambda,\tau_m\rangle|\ge C^m(1-t)$. $\square$

*Check $m=1$, $k=1$.* $s=(1,i)$, $\beta_0=0$, $y=1$, $M=(1)$. $Fs(0)=1+i$, $Fs(2)=1-i=Fs(0)\,i^{-1}$, so $\tilde q(1)=1=\ell_0(1)$, $\omega=i$, $\lambda=(1,1)-i(1,-1)=(1-i,1+i)$, and $\langle\lambda,s\rangle=1-i+i-1=0$. $\langle\lambda,\tau_1\rangle=1-i+\zeta(1+i)=1+(\sqrt2-1)i$, of modulus $1.08=C-S$.

Proposition 2.4 is far from TE ($R<m/3$, where Cramer already gives $R^{-R}$), and it is recorded for what it shows: for bent terms composite relations with computable pairing exist, they are sums of two product functionals of the same frame, and their supply is governed by Chevalley–Warning, that is by $R$ against $m$ and not against $2^{c'm}$. Proposition 5.1 below shows that this is not an accident: for generic bent-like families every relation is a combination of more than $R/8m$ product functionals.

## 3. One cluster: twisted product functionals and a fourth moment

Line 10 kills a family with $\lambda_\beta$. A family of the form $s^0\cdot L$, $L$ covered, is killed by the *twisted* functional $\lambda_\beta\overline{s^0}$ (pointwise product), which is a stabilizer functional. Its pairing with $\tau_m$ is $\Phi(\beta)=F(\overline{s^0}\tau_m)(\beta)$, a $T$-type sum that is not a product and may vanish. The point of this section is that its fourth moment is computable.

For a symmetric zero-diagonal $b$ let
$$\mathcal E_b=\sum_{S\subseteq[m]}2^{|S|}\,\big[\,b_S\mathbf 1_S=0\,\big],$$
where $b_S$ is the principal submatrix on $S$: the sum runs over the sets $S$ whose induced subgraph in the graph of $b$ has all degrees even.

**Lemma 3.1 (fourth moment of a $T$-type spectrum). PROVED.** Let $s$ be a full-support stabilizer function with matrix $b$ and $\Phi=F(s\,\tau_m)$. Then
$$\sum_\beta|\Phi(\beta)|^2=8^m,\qquad\sum_\beta|\Phi(\beta)|^4=8^m\,\mathcal E_b .$$
Hence $2^m\le\mathcal E_b\le3^m$, and for $0\le\theta<1$ the set $\{\beta:|\Phi(\beta)|^2\ge\theta2^m\}$ has density at least $(1-\theta)^2\,2^m/\mathcal E_b$.

*Proof.* The first identity is (F1). Put $f=s\tau_m$. By the computation in (F1),
$$\sum_\beta|\Phi(\beta)|^4=4^m\sum f(x_1)\overline{f(x_2)}f(x_3)\overline{f(x_4)}$$
over the quadruples with $x_1+x_3=x_2+x_4$ in $\mathbb Z^m$. Coordinate by coordinate this says $\{x_{1j},x_{3j}\}=\{x_{2j},x_{4j}\}$ as multisets. Let $S=\{j:x_{1j}\ne x_{3j}\}$. The quadruples are $x_1=(u,v)$, $x_3=(u,\bar v)$, $x_2=(u,w)$, $x_4=(u,\bar w)$ with $u\in\mathbb F_2^{S^c}$, $v,w\in\mathbb F_2^S$ ($\bar v=v\oplus\mathbf 1_S$). Then $\tau_m(x_1)\tau_m(x_3)=\zeta^{2|u|+|S|}=\tau_m(x_2)\tau_m(x_4)$. For $s=i^q$ and $h=\mathbf 1_S$, identity (1) at $\beta=0$ gives $q(x_1)+q(x_3)\equiv2q(x_1)+\ell_0(h)+2x_1^T(b+D_y)h$ and $2q(x_1)\equiv2c+2y\cdot x_1$, so
$$q(x_1)+q(x_3)-q(x_2)-q(x_4)\equiv2(x_1\oplus x_2)\cdot\big((b+D_y)h+y\big)=2(v\oplus w)\cdot b_S\mathbf 1_S,$$
because $x_1\oplus x_2$ is supported on $S$ and $(D_yh+y)_S=0$. Summing $(-1)^{(v\oplus w)\cdot b_S\mathbf 1_S}$ over $v,w$ gives $4^{|S|}[b_S\mathbf 1_S=0]$, and $u$ contributes $2^{m-|S|}$. So the sum is $4^m\sum_S2^{m-|S|}4^{|S|}[b_S\mathbf 1_S=0]=8^m\mathcal E_b$. The bounds on $\mathcal E_b$: Cauchy–Schwarz $(\sum|\Phi|^2)^2\le4^m\sum|\Phi|^4$, and $\sum_S2^{|S|}=3^m$. The density statement is Paley–Zygmund for $|\Phi|^2$ with mean $2^m$ and second moment $2^m\mathcal E_b$. $\square$

*Checks.* $m=1$: $\Phi=1+\zeta i^{a-\beta}$, $\sum_\beta|\Phi|^4=2(2+\sqrt2)^2+2(2-\sqrt2)^2=24=8\cdot3$, and $\mathcal E=1+2$. $m=2$, $b$ one edge, $s=(-1)^{x_1x_2}$: $\Phi(\beta)=1+\zeta i^{-\beta_1}+\zeta i^{-\beta_2}-i\cdot i^{-\beta_1-\beta_2}$. Direct evaluation at the 16 points: $|\Phi|^2=6$ at the eight points with both entries in $\{0,3\}$ or both in $\{1,2\}$ (for example $\Phi(0,0)=1-i+2\zeta$, $|\Phi|^2=(1+\sqrt2)^2+(\sqrt2-1)^2=6$; $\Phi(0,3)=2+\zeta(1+i)=2+\sqrt2\,i$), and $|\Phi|^2=2$ at the other eight (for example $\Phi(0,2)=1+i$, $\Phi(0,1)=\zeta(1-i)=\sqrt2$). No $\Phi(\beta)$ vanishes. So $\sum|\Phi|^2=64=8^2$ and $\sum|\Phi|^4=8\cdot36+8\cdot4=320=64\cdot5$; and $\mathcal E_b=1+2+2=5$ (the sets $\emptyset,\{1\},\{2\}$; the edge itself has odd degrees).

*Check $m=3$ by an independent method.* $\overline{\lambda_\beta}s$ is the graph state of $b$ with the phase gate $S^{\beta_j}$ on qubit $j$; its stabilizer group is generated by $g_v=P_v\prod_{u\sim v}Z_u$ with $P_v=X,Y,-X,-Y$ for $\beta_v=0,1,2,3$, and $|\Phi(\beta)|^2=2^m\sum_g\langle T^{\otimes m}|g|T^{\otimes m}\rangle$, where a group element contributes $\pm2^{-\mathrm{wt}/2}$ if it has no factor $Z$ and $0$ otherwise. Write $\epsilon_j=\pm1$ for the sign of $P_j$ and $\eta_j=\epsilon_j(-1)^{\beta_j}$; these are six independent uniform signs.
- Path $1{-}2{-}3$: the elements without $Z$ are $I$, $g_1g_3=P_1P_3$ and $g_1g_2g_3=(P_1Z_1)P_2(P_3Z_3)$, so $|\Phi|^2/8=1+\frac12\epsilon_1\epsilon_3\pm\frac1{2\sqrt2}$ with the two signs independent and uniform over $\beta$. Mean $1$; mean square $\frac12[(1.5)^2+(0.5)^2]+\frac18=1.375$. So $\sum|\Phi|^2=512$ and $\sum|\Phi|^4=64\cdot64\cdot1.375=5632=8^3\cdot11$. And $\mathcal E_b=1+3\cdot2+4=11$ (empty set, singletons, the non-adjacent pair $\{1,3\}$).
- Triangle: $g_jg_k$ has weight two and sign $\eta_j\eta_k$, $g_1g_2g_3=-P_1P_2P_3$, so $|\Phi|^2/8=1+\frac12(\eta_1\eta_2+\eta_1\eta_3+\eta_2\eta_3)-\frac1{2\sqrt2}\epsilon_1\epsilon_2\epsilon_3$. The middle term is $\frac32$ with probability $\frac14$ and $-\frac12$ otherwise. Mean $1$; mean square $\frac14(2.5)^2+\frac34(0.5)^2+\frac18=1.875$. So $\sum|\Phi|^4=4096\cdot1.875=7680=8^3\cdot15$. And $\mathcal E_b=1+6+8=15$ (empty set, singletons, the whole triangle).

Both agree with the lemma. (For $m=2$ the same formula gives $|\Phi|^2/4=1+\frac12\eta_1\eta_2\in\{\frac32,\frac12\}$, the values $6$ and $2$ found above.) In these examples $|\Phi|^2/2^m\ge\frac12-\frac1{2\sqrt2}>0$: no zeros.

**Facts about $\mathcal E_b$. PROVED.** (i) $b=0$: $\mathcal E=3^m$. (ii) A perfect matching: $\mathcal E=5^{m/2}=2^{1.161m}$ (per edge: $\emptyset$ and the two singletons). (iii) For uniformly random $b$: $\mathbb E\,\mathcal E_b=2^{m+1}-1$, because for $|S|=k\ge1$ the vector $b_S\mathbf 1_S$ is uniform on the even-weight vectors of $\mathbb F_2^S$, so $\Pr[b_S\mathbf 1_S=0]=2^{-(k-1)}$ and $\mathbb E\,\mathcal E_b=1+\sum_{k\ge1}\binom mk2^k2^{-(k-1)}$. So $\mathcal E_b\le2^{m+2}$ for more than half of all $b$.

**Theorem 3.2 (twisted covered families; card S41722). PROVED.** Let $s^0$ be a full-support stabilizer function with matrix $b^0$, let $s_1,\dots,s_R$ be stabilizer functions, and
$$\eta=\sum_{i\le R}\sigma_0\big(s_i\overline{s^0}\big),\qquad\delta=\sqrt{\eta\,\mathcal E_{b^0}\,2^{-m}} .$$
Then for every $g\in W$
$$\|g-\tau_m\|_2^2\ \ge\ (1-\delta)\,2^m,\qquad\text{hence}\qquad\|g-\tau_m\|_\infty\ \ge\ \sqrt{1-\delta}.$$
In words: $W$ captures at most a fraction $\delta$ of $\tau_m$, whatever the conditioning of the family. No hypothesis on $c_T$ is used, and the conclusion is at constant error, in $\ell_2$.

*Proof.* Let $\Lambda=\{\beta:F(s_i\overline{s^0})(\beta)=0\ \forall i\}$; its complement has at most $\eta4^m$ points. For $\beta\in\Lambda$ and $g\in W$, $F(\overline{s^0}g)(\beta)=0$, so $F(\overline{s^0}(\tau_m-g))(\beta)=\Phi(\beta)$ with $\Phi=F(\overline{s^0}\tau_m)$. By (F1), Cauchy–Schwarz and Lemma 3.1 (for $\overline{s^0}$, which has the matrix $b^0$):
$$4^m\|\tau_m-g\|_2^2\ \ge\ \sum_{\beta\in\Lambda}|\Phi(\beta)|^2\ \ge\ 8^m-\Big(\eta4^m\sum_\beta|\Phi(\beta)|^4\Big)^{1/2}=8^m(1-\delta).$$
Finally $\|f\|_\infty^2\ge2^{-m}\|f\|_2^2$. $\square$

**Corollary 3.3 (TE for one cluster around a spread centre; card S41723). PROVED.** Let $s^0$ be full-support with $\mathcal E_{b^0}\le2^{(1+\gamma)m}$, and let every $s_i$ be of the form $s^0\ell_i$ with $\ell_i$ a full-support stabilizer function of $\mathrm{rk}_\Delta(\ell_i)\le r$ (equivalently $\mathrm{rk}_\Delta(s_i\overline{s^0})\le r$). If
$$R<\tfrac14\,2^{-r}\,(4/3)^m\,2^{-\gamma m},$$
then $\|g-\tau_m\|_\infty\ge1/\sqrt2$ for every $g\in W$. For more than half of all $b^0$ one may take $\gamma m=2$; for the perfect matching $\gamma=0.161$.

*Proof.* $\sigma_0(\ell_i)\le2^r(3/4)^m$ by line 10, Lemma 2.3, so $\delta^2\le R\,2^r(3/4)^m2^{\gamma m}<\frac14$. $\square$

**The class is new and contains bent-like, ill-conditioned families.** $\mathrm{rk}_\Delta(s^0\ell)\ge\mathrm{rk}_\Delta(s^0)-\mathrm{rk}_\Delta(\ell)$ (subadditivity of rank applied to $b^0+D_{y+y'}=(b^0+b_\ell+D_y)+(b_\ell+D_{y'})$). There are $b^0$ with $\mathcal E_{b^0}\le2^{m+2}$ and $\mathrm{rk}_\Delta(b^0)\ge m-2\sqrt m-2$ at the same time (each property holds for more than half of all $b^0$; the second by the count (2) in the proof of Proposition 5.3 with $d=m$ and $k=\lceil2\sqrt m\rceil+1$). For such a centre and $r=\rho m$, all members of the cluster have $\mathrm{rk}_\Delta\ge(1-\rho)m-o(m)$, far outside line 10's range $0.415m$, and the cluster may contain, for instance, all $s^0\cdot f$ with $f$ a full-support stabilizer function of $\log_2m$ fixed coordinates: a linearly dependent family. Explicitly, for the matching centre $s^0=(-1)^{x_1x_2+x_3x_4+\cdots}$: $\mathrm{rk}_\Delta(s^0)=m/2$, and the theorem covers $R\,2^r<\frac14 2^{0.254m}$.

**Remarks.**
1. *Union-bound form.* The same proof with one $\beta$ instead of the sum: if $\eta<\Pr_\beta[\Phi(\beta)\ne0]$, some twisted product functional $\lambda_\beta\overline{s^0}$ kills $W$ and not $\tau_m$, and then $\|g-\tau_m\|_\infty\ge|\Phi(\beta)|/2^m\ge2^{-2m}$ (Galois bound of `03`, Proposition 4.1). For $s^0=1$, $\Phi=F\tau_m$ never vanishes and this is line 10's Theorem 1.3 for $\mathcal D_0$. So the twisted family of classes contains line 10's. Lemma 3.1 bounds the probability below by $2^m/\mathcal E_{b^0}$; for $b^0=0$ that bound is $(2/3)^m$ although the truth is $1$, so Lemma 3.1 is lossy exactly for the non-flat spectra.
2. *The $\ell_2$ form at $s^0=1$.* For $\Phi=F\tau_m$, Hölder with exponent $p\to1$ in place of Cauchy–Schwarz gives capture $o(1)$ as soon as $\eta\le2^{-0.40m}$ (the $\ell_2$ mass of $F\tau_m$ sits at the levels where $\binom mk\Theta_k^2$ peaks, a set of density about $2^{-0.40m}$). Since $\eta\ge(3/4)^m=2^{-0.415m}$ always, for untwisted covered families the $\ell_2$ statement holds only for $R\,2^r<2^{0.016m}$: there the sup-norm certificate of line 10 is the right tool, and for flat twists the $\ell_2$ form is. HEURISTIC for the constant $0.40$ (computed by hand from $\frac d{dp}\frac1p\ln\frac{C^{2p}+S^{2p}}2$ at $p=1$, equal to $0.277$ nats); not used elsewhere.
3. *Can $\Phi$ vanish?* $|\Phi(\beta)|^2=2^m\sum_P\pm2^{-\mathrm{wt}(P)/2}$ over the stabilizer elements $P\in\{I,X,Y\}^{\otimes m}$ of the stabilizer state $\overline{\lambda_\beta}s^0$ (from $\langle T|X|T\rangle=\langle T|Y|T\rangle=2^{-1/2}$, $\langle T|Z|T\rangle=0$), and such a sum can cancel. For $m=2$ the only stabilizer states orthogonal to $T^{\otimes2}$ are $|01\rangle-|10\rangle$ and $|00\rangle-i|11\rangle$ (groups $\{I,-XX,-YY,-ZZ\}$ and $\{I,-XY,-YX,ZZ\}$), neither of full support, so $\Phi$ has no zeros for $m\le2$. Whether a full-support stabilizer state can be orthogonal to $T^{\otimes m}$ for larger $m$ I did not determine. OPEN, not needed: Theorem 3.2 does not require $\Phi\ne0$.
4. *Check $m=2$.* $s^0=(-1)^{x_1x_2}$, family $\{s^0,\ s^0i^{|x|}\}$. With $\lambda'=(i,-1,-i,1)$ on $(00,01,10,11)$, the relation of line 10 for $\{1,i^{|x|}\}$, the twisted functional is $\lambda=\lambda'\overline{s^0}=(i,-1,-i,-1)$. It kills $s^0=(1,1,1,-1)$: $i-1-i+1=0$, and $s^0i^{|x|}=(1,i,i,1)$: $i-i+1-1=0$. $\langle\lambda,\tau_2\rangle=i-\zeta-i\zeta-i=-\zeta(1+i)=-\sqrt2\,i$, so $\mathrm{dist}_\infty(\tau_2,W)\ge\sqrt2/4$.

## 4. Many clusters with gaps: hulls, conditioning, and mixtures with covered families

Theorem 3.2 handles one centre and arbitrary conditioning. With many centres the exact kill is lost (a twisted functional adapted to one centre has pairings of modulus $2^{m/2}$ with every function near another, bent-separated centre). What remains available is coefficient control, when the family sits in the span of a well-conditioned set.

**Lemma 4.1 (gap families have well-conditioned hulls). PROVED.** Let $B$ be a set of full-support stabilizer functions and $\rho'>2r\ge0$ such that every pairwise rank distance $d(s,s')$ lies in $[0,r]\cup[\rho',m]$. Then there is a set $\Phi_B$ of at most $|B|\,2^r$ functions of the form $s\cdot(-1)^{w\cdot x}$, $s\in B$, with $B\subseteq\mathrm{span}(\Phi_B)$ and
$$\lambda_{\min}(\mathrm{Gram}\,\Phi_B)\ \ge\ 2^m-|\Phi_B|\,2^{m-\rho'/2}.$$
So $\lambda_{\min}\ge2^{m-1}$ when $|B|\,2^r\le2^{\rho'/2-1}$. If the members of $B$ are $\kappa$-bent, so are those of $\Phi_B$.

*Proof.* Since $\rho'>2r$, "$d\le r$" is an equivalence relation on $B$ (triangle inequality). Choose a representative $s^0_k$ in each class. By Lemma 1.3 every member of class $k$ lies in the span of at most $2^r$ functions $s^0_k(-1)^{w\cdot x}$; let $\Phi_B$ be the set of all functions needed. Two elements with the same $k$ and different $w$ are orthogonal. For different classes, $d(s^0_k(-1)^{w\cdot x},s^0_{k'}(-1)^{w'\cdot x})=d(s^0_k,s^0_{k'})\ge\rho'$ (sign characters do not change $M$), so the Gram entry has modulus at most $2^{m-\rho'/2}$ by Corollary 1.2(d). Gershgorin. Sign characters do not change $b$, hence not $\mathrm{rk}_\Delta$. $\square$

**Theorem 4.2 (covered families mixed with a well-conditioned bent-like part; card S41724). PROVED.** Let $A$ be a set of stabilizer functions with $\eta=\sum_{s\in A}\sigma_0(s)$. Let $B$ be a set of functions contained in $\mathrm{span}(\Phi_B)$, where $\Phi_B$ consists of $\widehat R$ full-support $\kappa$-bent stabilizer functions and $\lambda_{\min}(\mathrm{Gram}\,\Phi_B)\ge2^{m-1}$. Let $0\le k\le m$ be such that

- (i) $\eta<2^{-m}\binom mk$, (ii) $\eta\,\widehat R\,2^{\kappa+2}\le1$, (iii) $\widehat R<\Theta_k^2\,2^{-m-\kappa-6}$.

Then $\|g-\tau_m\|_\infty>2^{-m-1}\Theta_k$ for every $g\in\mathrm{span}(A\cup B)$. The coefficients on $A$ are arbitrary; no hypothesis on $c_T$.

*Proof.* Let $\epsilon=\|g-\tau_m\|_\infty$; we may assume $\epsilon\le1$. Write $g=g_A+g_B$, $g_B=\sum_jc_j\phi_j$ over $\Phi_B$, and $\Lambda_A=\{\beta:Fs(\beta)=0\ \forall s\in A\}$, of density at least $1-\eta$. On $\Lambda_A$, $Fg=Fg_B$. By (F1), $\sum_{\beta\in\Lambda_A}|Fg_B(\beta)|^2\le4^m\|g\|_2^2\le4\cdot8^m$. On the other hand, by (F1), Corollary 1.2(b) and (ii),
$$\sum_{\beta\in\Lambda_A}|Fg_B(\beta)|^2\ \ge\ 4^m\|g_B\|_2^2-\eta4^m\big(\|c\|_12^{(m+\kappa)/2}\big)^2\ \ge\ 4^m\|c\|_2^2\big(2^{m-1}-\eta\widehat R\,2^{m+\kappa}\big)\ \ge\ 4^m2^{m-2}\|c\|_2^2 .$$
So $\|c\|_2\le4$ and $\|c\|_1\le4\widehat R^{1/2}$. By (i), $\Lambda_A$ contains a point $\beta$ of level $k$. There
$$\Theta_k=|F\tau_m(\beta)|\le|Fg_B(\beta)|+2^m\epsilon\le4\widehat R^{1/2}2^{(m+\kappa)/2}+2^m\epsilon<\tfrac12\Theta_k+2^m\epsilon$$
by (iii). $\square$

**Corollary 4.3 (explicit cases). PROVED.**
1. *Bent-like gap families.* $A=\emptyset$, $k=0$: if $B$ is a gap family of $\kappa$-bent functions (Lemma 4.1) with $|B|\,2^r\le\min\big(2^{\rho'/2-1},\ 2^{0.77m-\kappa-6}\big)$, then $\|g-\tau_m\|_\infty>\frac12\cos^m\frac\pi8$. For $r=0$ this is a *rank-distance code*: pairwise $d\ge2\log_2|B|+2$.
2. *Mixture.* Let $4\mid m$. If $\eta\le2^{-0.19m}/(m+1)$ and $B$ has a hull as in the theorem with $\widehat R<2^{0.135m-\kappa-6}$, and $m\ge128$, then $\|g-\tau_m\|_\infty>2^{-0.44m}$. The condition on $\eta$ holds for line 10's low-phase-rank class when $|A|\,2^r\le2^{0.22m}/(m+1)$.

*Proof.* (1) $\Theta_0^2\,2^{-m}=(C^2/2)^m=(1+2^{-1/2})^m>2^{0.77m}$ and $2^{-m-1}\Theta_0=\frac12\cos^m\frac\pi8$. (2) $k=m/4$: $\binom m{m/4}\ge2^{h(1/4)m}/(m+1)$ with $h(\frac14)>0.81$; $\Theta_k^2=(C^{1.5}S^{0.5})^m=2^{1.1359m}>2^{1.135m}$ (with $\log_2C=0.88587$, $\log_2S=-0.38578$); (ii) follows from the two bounds; $2^{-m-1}\Theta_k=\frac12(C^{0.75}S^{0.25}/2)^m=2^{-1-0.43204m}>2^{-0.44m}$ for $m\ge128$. $\square$

**Remarks.**
1. *Who is in the class.* Independent uniformly random full-support functions form a rank-distance code of $3\sqrt m$-bent functions with high probability as long as $|B|\le2^{m/8}$ (two independent random symmetric matrices differ by a random one, and by the count (2) in the proof of Proposition 5.3 a random symmetric matrix has corank at least $k$ with probability at most $4\cdot2^{-k(k+1)/2}$, and $\Pr[\mathrm{rk}_\Delta\le m-k]\le4\cdot2^{2m-k(k+1)/2}$). So generic families are covered, and so is any family obtained from a generic one by replacing each member $s$ with arbitrarily many functions within rank distance $r$ of it: bent-like, ill-conditioned inside the clusters, many clusters.
2. *What the hull costs.* A cluster of radius $r$ is replaced by $2^r$ orthogonal functions per member. This is harmless for $r=o(m)$ and it is the reason for the hypothesis "all distances at most $r$ or at least $\rho'$". A family with pairwise distances at all scales (a chain $b_{i+1}=b_i+$ rank two, for instance) has no small hull that I can see.
3. *Rank distance versus $\mathrm{rk}_\Delta$.* The metric $d$ uses the true diagonal $a\bmod2$. Line 10's class is a ball in the coarser pseudo-metric $d_\Delta(s,s')=\mathrm{rk}_\Delta(s\overline{s'})$ around the constant function, and such a ball is not a $d$-cluster: $\{i^{w\cdot x}:w\in\{0,1\}^m\}$ has $d_\Delta\equiv0$ and $d=$ Hamming distance. Product functionals average over the diagonal (factor $(3/4)^m$) and handle a $d_\Delta$-ball around one centre with any conditioning. Hulls handle many $d$-clusters. Neither handles many $d_\Delta$-balls; see Section 6.
4. *Non-bent hulls.* If the hull is not $\kappa$-bent, the same proof with $\langle g,\tau_m\rangle$ in place of $Fg(\beta)$ needs $|\langle\bar\phi,\tau_m\rangle|\le C^m$ for stabilizer functions, the multiplicativity of the stabilizer fidelity of $T$ (Bravyi et al. 2019, quoted, not reproved here); the result is the usual $\widehat R\ge2^{0.228m}/O(1)$. Novelty of Theorem 4.2: the Gram argument is standard; the mixture with an exactly killed part of arbitrary coefficients and the use of flatness in place of the fidelity theorem are what I have not seen. Not checked against the literature.

## 5. Barriers

### 5.1 Sparse or few-term relations do not exist for generic bent-like families

Line 10 (Propositions 4.2, 4.3) shows that single stabilizer functionals cannot kill unrestricted families. For full-support families more is true, for arbitrary functionals.

**Proposition 5.1 (card S41725). PROVED.** Let $s$ be uniform over the full-support stabilizer functions on $\mathbb F_2^m$ ($a$ uniform in $\mathbb Z_4^m$, $b$ uniform, $c=0$).

1. For every $\lambda\in\mathbb C^{\mathbb F_2^m}$: $\mathbb E|\langle\lambda,s\rangle|^2=\|\lambda\|_2^2$ and $\mathbb E|\langle\lambda,s\rangle|^4=2\|\lambda\|_2^4-\|\lambda\|_4^4$. Hence every nonzero functional has $\Pr_s[\langle\lambda,s\rangle\ne0]\ge\frac12$.
2. Let $\mu_1,\dots,\mu_L$ be linearly independent functionals and $s_1,\dots,s_R$ independent copies of $s$. The probability that some nonzero combination $\sum_lz_l\mu_l$ ($z\in\mathbb C^L$) kills all $s_i$ is at most $R^L2^{-R}$.
3. Consequently, for $R\le2^m$, with probability at least $1-4\cdot2^{-R/2}$ the family $s_1,\dots,s_R$ has the properties: (a) no nonzero element of $W^\perp$ is a linear combination of at most $R/8m$ product functionals from $\Phi^m$ (any complex coefficients); (b) every nonzero element of $W^\perp$ is supported on more than $R/4m$ points.

*Proof.* (1) Averaging over $a$: $\mathbb E\,s(x)\overline{s(x')}=[x=x']$ as in (F1). For the fourth moment the average over $a$ leaves the quadruples of the proof of Lemma 3.1, $x_1=(u,v)$, $x_3=(u,\bar v)$, $x_2=(u,w)$, $x_4=(u,\bar w)$. The coefficient of $b_{jk}$ in $Q_b(x_1)+Q_b(x_3)+Q_b(x_2)+Q_b(x_4)$ vanishes unless $j,k\in S$, where it is $v_j+v_k+w_j+w_k$. The average over $b$ therefore keeps only $v\oplus w\in\{0,\mathbf 1_S\}$, that is $(x_2,x_4)=(x_1,x_3)$ or $(x_3,x_1)$, and on these the product $s(x_1)\overline{s(x_2)}s(x_3)\overline{s(x_4)}$ is $1$. So $\mathbb E|\langle\lambda,s\rangle|^4=\sum_{x_1,x_3}|\lambda_{x_1}|^2|\lambda_{x_3}|^2(2-[x_1=x_3])$. Cauchy–Schwarz: $\Pr[\langle\lambda,s\rangle\ne0]\ge\|\lambda\|_2^4/(2\|\lambda\|_2^4-\|\lambda\|_4^4)\ge\frac12$.

(2) Let $v_i=(\langle\mu_l,s_i\rangle)_l\in\mathbb C^L$ and $r_i$ the rank of $v_1,\dots,v_i$. A killing combination exists iff $r_R<L$. If $r_{i-1}<L$, choose $z\ne0$ with $\sum_lz_lv_{i',l}=0$ for all $i'<i$. Then $\lambda=\sum_lz_l\mu_l\ne0$, and by (1), independently of the past, $\langle\lambda,s_i\rangle=\sum_lz_lv_{i,l}\ne0$ with probability at least $\frac12$, in which case $r_i=r_{i-1}+1$. So $\Pr[r_R<L]\le\Pr[\mathrm{Bin}(R,\frac12)<L]\le R^L2^{-R}$.

(3) A nonzero element of the span of at most $L$ functionals lies in the span of a linearly independent subset. There are at most $2\cdot6^{mL}$ such subsets of $\Phi^m$ and at most $2\cdot2^{mL}$ of point masses. With $L=\lfloor R/8m\rfloor$ and $\log_2R\le m$: $2\cdot6^{mL}R^L2^{-R}\le2^{1+3.6mL-R}\le2^{1-0.55R}$, and for (b) with $L=\lfloor R/4m\rfloor$: $2\cdot2^{mL}R^L2^{-R}\le2^{1+2mL-R}\le2^{1-R/2}$. The two failure probabilities add up to at most $4\cdot2^{-R/2}$. $\square$

*Check $m=1$.* $\lambda=(1,-1)$ kills only $(1,1)$ among the four $(1,i^a)$: survival $\frac34\ge\|\lambda\|_2^4/(2\|\lambda\|_2^4-\|\lambda\|_4^4)=\frac4{8-2}=\frac23$.

**What this says.** Such families are bent-like and are rank-distance codes with high probability (Remark 1 of Section 4), so TE holds for them by Corollary 4.3. But the certificate cannot be of the kind found so far: for $R=2^{c'm}$ every dual certificate is a combination of at least $2^{c'm}/8m$ product functionals and lives on at least $2^{c'm}/4m$ points. A functional made of $L$ product terms kills at most $8mL$ generic functions (compare Proposition 2.4, where two terms kill $m/3$ functions bent in a common frame: the same order). For generic bent-like families the proof of TE is necessarily a coefficient bound, and for structured ones it is an exact kill. This is the precise form of the tension that the mixed case must resolve.

### 5.2 Restriction (idea 2 of the brief)

A *block pattern* $\iota$ consists of pairwise disjoint nonempty blocks $B_1,\dots,B_d\subseteq[m]$ of odd sizes $w_l$ and a point $z$ on the remaining coordinates; $\iota:\mathbb F_2^d\to\mathbb F_2^m$ puts $x_j=t_l$ for $j\in B_l$ and $x_j=z_j$ elsewhere. Subcubes are the patterns with all $w_l=1$. These are the restrictions to affine subspaces on which $\tau_m$ stays a product of magic factors.

**Lemma 5.2 (restriction principle). PROVED.**
1. $\tau_m\circ\iota=\zeta^{|z|}\,\chi\cdot\tau_d$ with the unit function $\chi(t)=i^{\sum_l\frac{w_l-1}2t_l}$.
2. For a full-support $s$ with data $(a,b)$, $s'=\bar\chi\cdot(s\circ\iota)$ is a full-support stabilizer function on $\mathbb F_2^d$ with matrix $b'_{ll'}=\sum_{j\in B_l,\,k\in B_{l'}}b_{jk}$ for $l\ne l'$ (independent of $a$ and $z$).
3. For $g=\sum_ic_is_i$: $\|g-\tau_m\|_\infty\ge\|g'-\tau_d\|_\infty$ with $g'=\sum_ic_i\zeta^{-|z|}s_i'$. So every statement on $d$ qubits applies to $\{s_i'\}$; for instance $\sum_i\sigma_p(s_i')<1$ implies $\|g-\tau_m\|_\infty\ge\sin^d\frac\pi8$.

*Proof.* (1) $|\iota(t)|=|z|+\sum_lw_lt_l$ and $\zeta^{w_lt_l}=\zeta^{t_l}i^{\frac{w_l-1}2t_l}$. (2) In $q(\iota(t))$ the term $2b_{jk}x_jx_k$ with $j\in B_l$, $k\in B_{l'}$, $l\ne l'$, is $2b_{jk}t_lt_{l'}$; all other terms are constant or linear in $t$ (as $t_l^2=t_l$). (3) Restriction to the image of $\iota$ and multiplication by a unit function do not increase the sup norm. $\square$

*Answer to the question of the brief.* With $R=2^{c'm}$, line 10's condition $R<2^{-r}(4/3)^d$ on the restricted family reads $r<0.415\,d-c'm$. It can hold with $d<m$: one needs a pattern with $d>2.41\,c'm$ blocks on which every block-sum matrix $b_i'$ has $\mathrm{rk}_\Delta(b_i')<0.415d-c'm$. This defines a class (block-reducible families) for which TE holds with error $\sin^d\frac\pi8$, by the lemma. It is larger than line 10's class, since $b_i'$ can have low rank when $b_i$ does not: fix a set $J$ of $m/2$ coordinates, let every $b_i$ be arbitrary on the pairs meeting $J$ and have a principal submatrix of rank at most $0.1m$ on $[m]\setminus J$, and restrict to a subcube on $[m]\setminus J$ ($d=m/2$, $c'<0.1$). The symmetries $V_h$ of $\tau_m$ ($V_hf(x)=i^{|x\wedge h|}f(x\oplus h)$) do not enlarge it: $\lambda_\beta\circ V_h$ is a unit times $\lambda_{\beta'}$ for some $\beta'$, so $\{\lambda_\beta\}$ and all survival numbers are $V$-invariant. PROVED (the last claim: $V_h$ is a tensor product of single-qubit Cliffords, each permuting $\{\psi_a\}$ up to units; directly, for $h=e_j$: $\sum_xi^{-\beta\cdot x}\,i^{x_j}f(x\oplus e_j)=i^{1-\beta_j}Ff(\beta')$ with $\beta'_j=1-\beta_j$ and $\beta'=\beta$ elsewhere, which also preserves the level).

**Proposition 5.3 (restriction cannot reach generic bent-like families; card S41726). PROVED.** Let $k_0=\lceil(2m\log_2(m+2)+6m+4)^{1/2}\rceil$. For all but a fraction $2^{-m}$ of the symmetric zero-diagonal matrices $b$, every block pattern (any $d$, any blocks, any $z$) gives $\mathrm{rk}_\Delta(b')>d-k_0$. For a full-support $s$ with such a matrix, every pattern and every $p$: $\sigma_p(s')>2^{-k_0}$. Hence a family of $R\ge2^{k_0}=2^{O(\sqrt{m\log m})}$ functions with such matrices satisfies the union-bound hypothesis of line 10 after no block restriction.

*Proof.* Count (2): let $b'$ be uniform among the symmetric zero-diagonal $d\times d$ matrices and $D$ a fixed diagonal. The number of $k$-dimensional subspaces of $\mathbb F_2^d$ is less than $4\cdot2^{k(d-k)}$. For a fixed one, $V$, the symmetric matrices $M$ with $MV=0$ number $2^{(d-k)(d-k+1)/2}$ (after a congruence, $V=\langle e_1,\dots,e_k\rangle$), so among the $2^{d(d-1)/2}$ matrices $b'+D$ at most a fraction $2^{d-kd+k(k-1)/2}$ kills $V$. Hence
$$\Pr[\mathrm{corank}(b'+D)\ge k]\le4\cdot2^{d-k(k+1)/2},\qquad\Pr[\mathrm{rk}_\Delta(b')\le d-k]\le4\cdot2^{2d-k(k+1)/2}.\tag{2}$$
(For a uniformly random symmetric matrix with free diagonal the first bound is $4\cdot2^{-k(k+1)/2}$.) For a fixed pattern and uniform $b$, the entries $b'_{ll'}$ are sums over disjoint sets of independent uniform bits, so $b'$ is uniform. There are at most $(m+2)^m$ patterns up to the choice of $z$, which does not affect $b'$. So the probability that some pattern has $\mathrm{rk}_\Delta(b')\le d-k_0$ is at most $(m+2)^m\cdot4\cdot2^{2m-k_0(k_0+1)/2}\le2^{-m}$. For the survival numbers: by Corollary 1.2(a), $\sigma_0(s')=\mathbb E_y2^{-\kappa_y}$ with $\kappa_y\le d-\mathrm{rk}_\Delta(b')<k_0$; and the type-$Z$ factors of $\mathcal D_p$ turn the pattern into another pattern with fewer blocks. $\square$

So restriction to block subcubes, followed by product functionals, proves TE at best for $R\le2^{O(\sqrt{m\log m})}$ on families of generic terms. (HEURISTIC: the true survival number of a generic term after any restriction should be a constant, since a random symmetric matrix has corank $O(1)$; then nothing is gained at all.) Restrictions to general affine subspaces can make any single $b$ isotropic, but then $\tau_m$ restricts to $\zeta^{|Lt|}$, which is not a product state, and the pairing is no longer computable. **barrier** for idea 2 on generic terms; **partial** (Lemma 5.2) on block-reducible ones.

**Idea 3 (exact bound on small subcubes).** On a subcube of dimension $q$ the restricted family has at most $2^{q(q+3)/2}$ types up to scalars. If $q\le\sqrt{2c'm}$ the types repeat, but then $R\gg2^q$ and the restricted family may span all functions on the subcube, so exactness there (Corollary 4.3 of `03`) says nothing. If $q>c'm/c_T$ the exact bound gives an unbalanced relation on the subcube, but the number of types $2^{q^2/2}$ exceeds $R$, nothing repeats, and the relation has the Cramer norm. Since $\sqrt{2c'm}<c'm/c_T$ for large $m$, there is no $q$ for which both a counting argument and the exact bound apply. This is only a comparison of exponents, not a theorem; **stalled**.

## 6. What is left: several clusters without gaps

Theorem 3.2 bounds the capture $\mathrm{cap}_V(\tau_m)=\|P_V\tau_m\|_2^2/2^m$ of one twisted covered span, with any conditioning inside it. For a sum of such spans the captures add up if the spans are at a positive angle.

**Proposition 6.1 (additivity under an angle condition). PROVED.** Let $W=\sum_{k\le K}W_k$ and suppose $\|\sum_kg_k\|_2^2\ge(1-\gamma)\sum_k\|g_k\|_2^2$ for all $g_k\in W_k$, with $\gamma<1$. Then $\mathrm{cap}_W(\tau_m)\le(1-\gamma)^{-1}\sum_k\mathrm{cap}_{W_k}(\tau_m)$. In particular, if $W_k=s^0_k\cdot\mathrm{span}(L_k)$ with $\delta_k=(\eta_k\mathcal E_{b^0_k}2^{-m})^{1/2}$ as in Theorem 3.2, $\gamma\le\frac12$ and $\sum_k\delta_k\le\frac14$, then $\|g-\tau_m\|_\infty\ge1/\sqrt2$ for all $g\in W$. The number of clusters may be exponential, since the $\delta_k$ are exponentially small.

*Proof.* Write $P_W\tau_m=\sum_kg_k$. Then $\|P_W\tau_m\|^2=\sum_k\langle\tau_m,g_k\rangle=\sum_k\langle P_{W_k}\tau_m,g_k\rangle\le(\sum_k\|P_{W_k}\tau_m\|^2)^{1/2}(\sum_k\|g_k\|^2)^{1/2}\le(\sum_k\|P_{W_k}\tau_m\|^2)^{1/2}(1-\gamma)^{-1/2}\|P_W\tau_m\|$ (Hermitian inner products). $\square$

The angle condition holds with $\gamma\le K\gamma'$ if $|\langle u,v\rangle|\le\gamma'\|u\|\|v\|$ for $u\in W_k$, $v\in W_{k'}$, $k\ne k'$. So TE for families made of covered clusters around bent-separated centres follows from:

**Question AN (angles between twisted covered spans; card S41729). OPEN.** Let $U,U'$ be spans of at most $2^{c'm}$ full-support stabilizer functions of $\mathrm{rk}_\Delta\le\rho m$, and $\sigma$ a $\kappa$-bent function, $\kappa=o(m)$. Is $\sup\{|\langle u,\sigma v\rangle|:u\in U,v\in U',\|u\|_2=\|v\|_2=1\}\le2^{-cm}$ for some $c=c(c',\rho)>0$ when $c',\rho$ are small?

What is proved about AN:

- *Rank-one case.* For a $\kappa$-bent $\phi$ and $U$ as above with $\eta=\sum_{\ell}\sigma_0(\ell)$: $\|P_U\phi\|_2^2\le\eta\,2^{\kappa}\,2^m$. PROVED: for $f\in U$, $4^m\|\phi-f\|_2^2\ge\sum_{\beta\in\Lambda}|F\phi(\beta)|^2\ge8^m-\eta4^m2^{m+\kappa}$, by (F1) and Corollary 1.2(b). So a single bent-like function is almost orthogonal to every covered span, whatever its conditioning.
- *Trace bound.* For $u\in U$, $v\in U'$: $|\langle u,\sigma v\rangle|^2\le\eta\,\eta'\,2^{m+\kappa}\|u\|^2\|v\|^2$. PROVED: $4^m\|\sigma v-f\|^2\ge4^m\|v\|^2-\sum_{\beta\notin\Lambda_U}|F(\sigma v)(\beta)|^2$ for $f\in U$, and $|F(\sigma v)(\beta)|=|\langle\lambda_\beta\sigma,v\rangle|\le\|P_{U'}\overline{\lambda_\beta\sigma}\|\,\|v\|$, to which the rank-one case applies ($\overline{\lambda_\beta\sigma}$ is $\kappa$-bent). This is **not enough**: it needs $\eta\eta'<2^{-m-\kappa}$, and $\eta,\eta'\ge(3/4)^m>2^{-m/2}$ always (Lemma 1.2a). The loss is that the $\eta4^m$ functionals $\lambda_\beta$, $\beta\notin\Lambda_U$, are counted as if they were orthogonal, while they span a space of dimension about $\eta2^m$: a trace is used where an operator norm is needed.
- *Junta clusters.* If $U$ and $U'$ consist of functions of $\Pi x$ and of $\Pi'x$ for fixed linear maps of rank at most $d$, and $M_\sigma$ has rank $\rho'$, then $|\langle u,\sigma v\rangle|\le2^{-(\rho'-4d)/2}\|u\|\|v\|$. PROVED: $\bar uv$ is constant on the cosets of $\ker\Pi\cap\ker\Pi'$, of codimension at most $2d$; on such a coset $\sigma$ is a quadratic phase whose matrix is a congruence restriction of $M_\sigma$, of rank at least $\rho'-4d$, and the Gauss sum computation of Lemma 1.1(2) bounds its sum by $2^{-(\rho'-4d)/2}$ times the size of the coset. (This case is also covered by hulls, Lemma 4.1.)

**The smallest open instance.** $W=U_1+s^0U_2$ with $s^0$ a generic bent-like function and $U_j=\mathrm{span}\{i^{w\cdot x}:w\in\mathcal W_j\}$, $\mathcal W_j\subseteq\{0,1\}^m$ arbitrary of size $2^{c'm}$ with Hamming distances at all scales. $U_1$ alone is line 10's case, $s^0U_2$ alone is Corollary 3.3, and if $\mathcal W_2$ has a Hamming-distance gap the sum is Theorem 4.2 (with $A=\{i^{w\cdot x}:w\in\mathcal W_1\}$ arbitrary and the hull of $s^0U_2$ from Lemma 4.1). The sum with $\mathcal W_2$ multi-scale is open. HEURISTIC: a general full-support family is a union of $d_\Delta$-balls at all mutual distances, so TE for all full-support families should amount to AN together with a multi-scale version in which the centres are at intermediate distances; I have no precise reduction.

**Idea 4 (a near miss from bent-like functions).** None found, and none attempted beyond the following necessary conditions, each PROVED above. A family of $R$ full-support $\kappa$-bent functions whose span comes within $2^{-m}$ of $\tau_m$ in sup norm ($m\ge2$) must
1. have coefficient mass $\|c\|_1\ge\frac122^{0.386m-\kappa/2}$ (Proposition 2.1);
2. not be a gap family with $R\,2^r\le\min(2^{\rho'/2-1},2^{0.77m-\kappa-6})$: it contains pairs at rank distance below $2\log_2R+2$, and for every $r$ in that range pairs at distances strictly between $r$ and $2\log_2R+2r+2$ (Corollary 4.3);
3. not lie in one $d_\Delta$-ball of radius $r$ around a centre with $R\,2^r\,\mathcal E_{b^0}<\frac14(8/3)^m$ (Corollary 3.3);
4. if it is a union of $K$ such balls with $\sum_k\delta_k\le\frac14$, have two cluster spans with $|\langle u,v\rangle|>\|u\|\|v\|/2K$ for some $u,v$ (Proposition 6.1), which by the rank-one case no single member can produce against the other span when the centres are bent-separated.

So a bent-like near miss needs at least two clusters, at distances without a gap, whose *spans* are far from orthogonal although every member of one is almost orthogonal to the whole span of the other. Line 10's gadget achieves the analogous thing with point masses; I see no full-support, bent-like analogue and no proof that there is none. HEURISTIC: AN looks true (generic position of two subspaces of relative dimension $\eta,\eta'$ gives cosine about $\sqrt\eta+\sqrt{\eta'}$), which is evidence for TE on bent-like families.

## Hand-back

### PROVED (complete proofs in this file; nothing refereed; no use of $c_T$ anywhere)

- Lemma 1.1, Corollary 1.2: $|Fs(\beta)|^2\in\{0,2^{m+\kappa_y}\}$; $\sigma_0(s)=\mathbb E_y2^{-\mathrm{corank}(b+D_y)}$ exactly (settles the equality left open in line 10, Lemma 2.3); $\kappa$-bent functions have spectrum at most $2^{(m+\kappa)/2}$; every $b$ has both a singular and a nonsingular diagonal; Gram entries $2^{m-d/2}$ for the rank distance $d$. Lemma 1.2a: $\sigma_0(s)\ge(3/4)^m$ for every full-support $s$.
- Lemma 1.3 (junta form, hull of a $d$-ball), Lemma 1.4 (frame duality), Remark 1.5 ($H$-picture).
- Proposition 2.1 (coefficient mass $2^{0.386m-\kappa/2}$), Lemma 2.2 (collision principle), Proposition 2.3 (covered family plus one arbitrary full-support function, $m\ge100$), Proposition 2.4 (two-term relation for $3(k-1)<m$ functions bent in a common frame; uses Chevalley–Warning).
- Lemma 3.1: $\sum_\beta|F(s\tau_m)(\beta)|^4=8^m\mathcal E_b$, $\mathcal E_b=\sum_S2^{|S|}[b_S\mathbf 1_S=0]$; $2^m\le\mathcal E_b\le3^m$; $\mathbb E_b\mathcal E_b=2^{m+1}-1$; matching $5^{m/2}$.
- **Theorem 3.2, Corollary 3.3**: a family $s^0\cdot L$ with $\eta=\sum_{\ell\in L}\sigma_0(\ell)$ captures at most $(\eta\,\mathcal E_{b^0}2^{-m})^{1/2}$ of $\tau_m$ in $\ell_2$; TE at constant error for one $d_\Delta$-cluster of radius $r$ and size $R<\frac142^{-r}(4/3)^m2^m/\mathcal E_{b^0}$, any conditioning.
- Lemma 4.1, **Theorem 4.2, Corollary 4.3**: covered family with arbitrary coefficients mixed with a family lying in the span of a well-conditioned $\kappa$-bent hull (gap families, rank-distance codes, generic families and their clusters).
- Proposition 5.1 (every nonzero functional misses at most half of the full-support functions; generic families of size $R$ have no relation made of fewer than $R/8m$ product functionals or supported on fewer than $R/4m$ points), Lemma 5.2 (restriction principle for block patterns), Proposition 5.3 (block restriction cannot reduce generic terms below survival $2^{-O(\sqrt{m\log m})}$).
- Proposition 6.1 (captures of clusters add under an angle condition) and the three partial statements on AN (rank-one, trace bound, junta clusters).

Checked by hand: $m=1$ (Lemma 3.1, Propositions 2.4, 5.1), $m=2$ (all 16 values of $\Phi$ for the edge: $\sum|\Phi|^2=64$, $\sum|\Phi|^4=320=64\cdot5$; the twisted relation for $\{s^0,s^0i^{|x|}\}$; the two stabilizer states orthogonal to $T^{\otimes2}$), $m=3$ (Lemma 3.1 for the path and the triangle through the stabilizer expansion of $|\Phi|^2$, an independent method: $5632=8^3\cdot11$ and $7680=8^3\cdot15$). Theorem 4.2, Propositions 2.3, 2.4 (beyond $m=1$), 5.1(2,3) and 5.3 are asymptotic or probabilistic statements and were not tested on small cases. A referee should recheck the constants of Corollary 4.3 and the counts in Propositions 5.1(3) and 5.3.

### OPEN

- TE for full-support families in general. Reduced here to Question AN (operator-norm near-orthogonality of twisted covered spans) plus its multi-scale version. Smallest instance: $U_1+s^0U_2$, Section 6.
- A near miss built from bent-like functions: none found; necessary conditions in Section 6.
- Whether a full-support stabilizer state can be orthogonal to $T^{\otimes m}$ (not needed).
- The constant $0.40$ in Remark 2 of Section 3 is HEURISTIC.

### Proposed cards

| id | kind | claim | uses |
|---|---|---|---|
| S41720 | lemma | For full-support $s$ and $\beta\in\mathbb Z_4^m$: $|Fs(\beta)|^2\in\{0,2^{m+\kappa_y}\}$, and $\sigma_0(s)=\mathbb E_y2^{-\mathrm{corank}(b+D_y)}$ | S41601 |
| S41721 | proposition | $3(k-1)<m$ full-support functions nonsingular in a common frame are killed by a sum of two product functionals of different levels; distance to $\tau_m$ at least $\frac{1-t}2\cos^m\frac\pi8$ | S41720, S41600 |
| S41722 | theorem | $\sum_\beta|F(s\tau_m)(\beta)|^4=8^m\mathcal E_b$; a family $\{s_i\}$ with $\eta=\sum_i\sigma_0(s_i\overline{s^0})$ captures at most $(\eta\mathcal E_{b^0}2^{-m})^{1/2}$ of $\tau_m$ | S41720 |
| S41723 | corollary | TE at constant error for $\{s^0\ell_i\}$, $\mathrm{rk}_\Delta(\ell_i)\le r$, $R<\frac142^{-r}(4/3)^m2^m/\mathcal E_{b^0}$; contains bent-like ill-conditioned families | S41722, S41601 |
| S41724 | theorem | Covered family ($\eta<2^{-m}\binom mk$) mixed with a family in the span of $\widehat R<\Theta_k^22^{-m-\kappa-6}$ $\kappa$-bent functions with $\lambda_{\min}\ge2^{m-1}$: distance to $\tau_m$ above $2^{-m-1}\Theta_k$; gap families have such hulls | S41720, S41600 |
| S41725 | proposition (barrier) | A nonzero functional is non-orthogonal to at least half of the full-support stabilizer functions; generic families of size $R$ have no relation that is a combination of at most $R/8m$ product functionals | none |
| S41726 | proposition (barrier) | For all but $2^{-m}$ of the matrices $b$, every block restriction keeps $\mathrm{rk}_\Delta(b')>d-O(\sqrt{m\log m})$; restriction plus product functionals cannot prove TE for generic terms | S41727, S41720 |
| S41727 | lemma | Block patterns: $\tau_m\circ\iota$ is a unit function times $\tau_d$, and TE-type bounds on $d$ qubits transfer to $m$ qubits | S41600 |
| S41728 | proposition | Captures of $\tau_m$ by subspaces add up to the factor $(1-\gamma)^{-1}$ under the angle condition; a $\kappa$-bent function has capture at most $\eta2^\kappa$ by a covered span | S41722 |
| S41729 | question | AN: is $\|P_U\,\sigma\,P_{U'}\|\le2^{-cm}$ for spans $U,U'$ of $2^{c'm}$ low-$\mathrm{rk}_\Delta$ functions and bent-like $\sigma$ | S41728 |
| S41730 | question | TE for $U_1+s^0U_2$ (two covered clusters, generic bent-like $s^0$); implied by S41729 | S41729, S41608 |

Ids S41731–S41739 unused. The `uses` ids S41600, S41601, S41608 are line 10's proposed cards (not yet in the ledger).

### Attempts

- 2026-11-26 `attacks/round64-spectral-point/21-bent-families.md` **partial**: twisted product functionals $\lambda_\beta\overline{s^0}$ with a fourth-moment bound on the $T$-type spectrum ($\sum|\Phi|^4=8^m\mathcal E_b$): TE at constant $\ell_2$ error for one $d_\Delta$-cluster around a centre with $\mathcal E_{b^0}\le2^{1.41m}/(R2^r)$, any conditioning; fails for two centres (no twisted functional kills both).
- 2026-11-26 `attacks/round64-spectral-point/21-bent-families.md` **partial**: non-flatness with coefficient control (Parseval over the product functionals that kill the covered part, flat spectrum of $\kappa$-bent terms, Gershgorin on a hull): TE for covered families mixed with gap families / rank-distance codes of bent-like functions; needs a well-conditioned hull, so fails for multi-scale families.
- 2026-11-26 `attacks/round64-spectral-point/21-bent-families.md` **barrier**: non-flatness with few functionals: collisions (two product functionals of different levels) exist for $R<m/3$ bent functions by Chevalley–Warning and for a covered family plus one function, but generic families of size $R$ have no relation made of fewer than $R/8m$ product functionals (every functional misses at most half of the full-support functions).
- 2026-11-26 `attacks/round64-spectral-point/21-bent-families.md` **barrier**: restriction to subcubes and block subcubes followed by product functionals: transfers TE for block-reducible families, but for all but $2^{-m}$ of the matrices $b$ every restriction keeps $\mathrm{rk}_\Delta>d-O(\sqrt{m\log m})$; general affine restrictions destroy the product form of $\tau_m$; the symmetries $V_h$ permute the product functionals.
- 2026-11-26 `attacks/round64-spectral-point/21-bent-families.md` **stalled**: exact bound on small subcubes with repeated types: types repeat only for $q\le\sqrt{2c'm}$, where the restricted family can span everything, and the exact bound bites only for $q>c'm/c_T$, where nothing repeats and relations have Cramer norm.
- 2026-11-26 `attacks/round64-spectral-point/21-bent-families.md` **reduced**: several clusters: captures add under an angle condition, so TE for unions of covered clusters around bent-separated centres reduces to operator-norm near-orthogonality of twisted covered spans (Question AN); proved in rank one, for junta clusters, and with a trace bound that loses $\eta\eta'2^m$ and is insufficient because $\eta\ge(3/4)^m$.
- 2026-11-26 `attacks/round64-spectral-point/21-bent-families.md` **stalled**: near miss from bent-like functions: not constructed; a near miss must be multi-scale, have at least two clusters with non-orthogonal spans, and coefficient mass $2^{0.386m}$.
