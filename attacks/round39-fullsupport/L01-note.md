# L01 note: anti-concentration, regularity and gluing

Round 39, line L01. Every proof is in full here. Cards in `cards-L01/` point at the headings.

## 0. Conventions

A *phase* is $\phi=i^{a}$ on $\mathbb F_2^n$ with $a(x)=m\cdot x+2q(x)$, up to a unimodular scalar. Its symmetric form $B$ is given by S4270:
$a(x\oplus u)\equiv a(x)+a(u)-a(0)+2x^TBu\pmod 4$. A ratio of phases is a phase whose form is the sum of the forms.
All means $\mathbb E$ are uniform. $\mathrm{dens}(f)=\Pr[f\ne0]$. For a subspace $\mathcal W$ of functions on a finite set,
$$\mathcal B(\mathcal W):=\sup_{0\ne f\in\mathcal W}\frac{\|f\|_\infty^2}{\mathbb E|f|^2}.$$
For a family $\Phi$, $\mathcal B(\Phi)=\mathcal B(\mathrm{span}\,\Phi)$. Always $\mathrm{dens}(f)\ge1/\mathcal B(\mathcal W)$ for $0\ne f\in\mathcal W$, because $\mathbb E|f|^2\le\|f\|_\infty^2\mathrm{dens}(f)$.

**Lemma 0.1 (Gauss facts).** Let $W$ be an $\mathbb F_2$-space and $\psi:W\to\mathbb C$ unimodular with $\psi(w+w')=\psi(w)\psi(w')\overline{\psi(0)}(-1)^{w^TCw'}$, $C$ symmetric of rank $r$. Then (a) $\hat\psi$ is supported on at most $2^r$ characters; (b) $|\mathbb E_W\psi|\le2^{-r/2}$, with equality if $r=\dim W$.

*Proof.* Scale so $\psi(0)=1$, and let $R=\ker C$. For $v\in R$: $\psi(w+v)=\psi(w)\psi(v)$, and $\psi(v)^2=1$. (a) For a character $\chi$, shifting $w$ by $v\in R$ gives $\hat\psi(\chi)=\psi(v)\bar\chi(v)\hat\psi(\chi)$, so $\hat\psi(\chi)=0$ unless $\chi|_R=\psi|_R$. There are $|W|/|R|=2^r$ such $\chi$. (b) $|\mathbb E\psi|^2=\mathbb E_v\mathbb E_w\psi(w+v)\bar\psi(w)=\mathbb E_v\psi(v)\mathbb E_w(-1)^{w^TCv}=|W|^{-1}\sum_{v\in R}\psi(v)$. This has modulus at most $|R|/|W|=2^{-r}$, and equals $2^{-r}$ if $R=0$. $\square$

**Lemma 0.2.** For symmetric $A$ on $W$ there is a phase $\theta$ on $W$ with form $A$: lift $A$ to an integer symmetric matrix and put $\theta(w)=i^{\tilde w^T\tilde A\tilde w}$. A form of rank $\rho$ restricted to a subspace of codimension $e$ has rank at least $\rho-2e$, and rank is subadditive.

*Proof.* With $\widetilde{w+w'}=\tilde w+\tilde w'-2\widetilde{w\wedge w'}$, the exponent changes by a multiple of $4$ beyond $\tilde w^T\tilde A\tilde w+\tilde w'^T\tilde A\tilde w'+2\tilde w^T\tilde A\tilde w'$. Restricting a matrix to a hyperplane deletes one row and one column after a base change, so the rank drops by at most $2$. $\square$

**Tower.** $n=2m$, $\varpi_i=(-1)^{u_i+v_i+u_iv_i}$ on block $i$, so $\varpi_i=1$ only at $u_i=v_i=0$. $\phi_S=\prod_{i\in S}\varpi_i$, $S\subseteq[m]$, $s=2^m$, $\delta_0=2^{-m}\sum_S\phi_S$.

## 1. Coset Gram bound

**Theorem 1.1 (S4450).** Let $g=\sum_{j\in J}c_j\phi_j$ with forms $B_j$. Let $W\le\mathbb F_2^n$ have codimension $e$, let $J=C_1\sqcup\dots\sqcup C_m$ be nonempty parts, and let $A_i$ be symmetric forms on $W$. Put
$$r_{ij}=\mathrm{rk}((B_j+A_i)|_W)\ (j\in C_i),\quad\Sigma_i=\sum_{j\in C_i}2^{r_{ij}},\quad r_{ii'}=\mathrm{rk}((A_i+A_{i'})|_W),\quad\varepsilon_{ii'}=\sqrt{\Sigma_i\Sigma_{i'}}\,2^{-r_{ii'}/2},$$
and $\varepsilon=\max_i\sum_{i'\ne i}\varepsilon_{ii'}$. If $\varepsilon<1$, then for all $x_0$,
$$|g(x_0)|^2\le\frac{2^e}{1-\varepsilon}\Big(\sum_i\Sigma_i\Big)\mathbb E|g|^2,$$
and if $g\ne0$ then $\mathrm{dens}(g)\ge2^{-e}(1-\varepsilon)/\sum_i\Sigma_i$.

*Proof.* Fix a coset $x_0+W$ and write $\|\cdot\|$ for the $L^2$ norm on it. Let $\theta_i$ be a phase on $W$ with form $A_i$ (Lemma 0.2). By the identity of S4270, $w\mapsto\phi_j(x_0+w)$ is a phase on $W$ with form $B_j|_W$. So $\psi_j=\phi_j(x_0+\cdot)\bar\theta_i$ satisfies Lemma 0.1 with $C=(B_j+A_i)|_W$ and has at most $2^{r_{ij}}$ characters.

Hence $f_i(w):=\sum_{j\in C_i}c_j\phi_j(x_0+w)=\sum_{\chi\in F_i}b_{i\chi}\theta_i\chi$ with $|F_i|\le\Sigma_i$, and by Parseval $\sum_\chi|b_{i\chi}|^2=\|f_i\|^2$, so $\|b_i\|_1\le\sqrt{\Sigma_i}\|f_i\|$.

For $i\ne i'$, each $\theta_i\bar\theta_{i'}\chi\bar\chi'$ has form $(A_i+A_{i'})|_W$, so Lemma 0.1(b) gives $|\langle f_i,f_{i'}\rangle|\le\|b_i\|_1\|b_{i'}\|_12^{-r_{ii'}/2}\le\varepsilon_{ii'}\|f_i\|\|f_{i'}\|$. Using $\|f_i\|\|f_{i'}\|\le\frac12(\|f_i\|^2+\|f_{i'}\|^2)$ and $\varepsilon_{ii'}=\varepsilon_{i'i}$,
$$\Big\|\sum_if_i\Big\|^2\ge(1-\varepsilon)\sum_i\|f_i\|^2.$$
For the peak, $|g(x_0)|\le\sum_i\|b_i\|_1\le\big(\sum_i\Sigma_i\big)^{1/2}\big(\sum_i\|f_i\|^2\big)^{1/2}$, so $|g(x_0)|^2\le\frac{\sum_i\Sigma_i}{1-\varepsilon}\mathbb E_{x_0+W}|g|^2$, and $\mathbb E_{x_0+W}|g|^2\le2^e\mathbb E|g|^2$.

For density, take a coset where $g\not\equiv0$. The same bound at the maximum point on that coset, with $\mathbb E_{\rm coset}|g|^2\le\|g\|_{\infty,\rm coset}^2\Pr_{\rm coset}[g\ne0]$, gives $\Pr_{\rm coset}[g\ne0]\ge(1-\varepsilon)/\sum_i\Sigma_i$. Multiply by $2^{-e}$. $\square$

**Corollary 1.2 (isotropic bound).** If $W$ is isotropic for all $B_a+B_b$, that is, all forms $B_j|_W$ agree, then taking $m=1$, $A_1=B_j|_W$ gives $\|g\|_\infty^2\le s2^e\mathbb E|g|^2$ and $\mathrm{dens}(g)\ge2^{-e}/s$.

**Checks.**
- Tower: $W=\langle(1,0)_i:i\le m\rangle$ is isotropic, $e=m$, so $\mathcal B\le2^m\cdot2^m=s^2$. For $\delta_0$: $\|\delta_0\|_\infty^2/\mathbb E\delta_0^2=2^{2m}=s^2$. Tight. The sum bound of S2524(2) and S2523 with root in the family, which is the case $W=\mathbb F_2^n$ here, gives $\sum_S4^{|S|}=5^m=s^{\log_25}$ up to the factor in S2524.
- $s=1$: $W=\mathbb F_2^n$, $A=B_1$, bound $1$. Tight.
- $s=2$, $\phi_1,\phi_2$ real with form difference of rank $\rho$, $\eta=2^{-\rho/2}$: take $m=2$, $W=\mathbb F_2^n$, $A_i=B_i$. Then $\Sigma_i=1$, $\varepsilon=\eta$, bound $2/(1-\eta)$. For $g=\phi_1-\phi_2$ with $\mathbb E\phi_1\phi_2=\eta$: $|g|\in\{0,2\}$, $\mathbb E|g|^2=2(1-\eta)$, ratio $2/(1-\eta)$. Tight.
- Zero target: the peak bound is $0\le0$, and density is claimed only for $g\ne0$.

Theorem 1.1 is the rigorous form of the scale gap. Take $W$ on which a low-rank part of the forms becomes trivial, and clusters the classes modulo that part. Then the cost is $e+\log_2\sum_i\Sigma_i$, and the requirement, with $m$ clusters, is met once $r_{ii'}\ge\log_2\Sigma_i+\log_2\Sigma_{i'}+2\log_2(2m)$ for all $i\ne i'$. Section 8 shows this stops at $\sqrt s$.

## 2. Leverage: gluing and tree families

For a function space $\mathcal W$ on a finite set with orthonormal basis $(e_i)$ (for the uniform mean), put $\ell_{\mathcal W}(x)=\sum_i|e_i(x)|^2$.

**Lemma 2.1.** $\sup_{0\ne f\in\mathcal W}|f(x)|^2/\mathbb E|f|^2=\ell_{\mathcal W}(x)$, so $\mathcal B(\mathcal W)=\max_x\ell_{\mathcal W}(x)$. Also $\ell_{\mathcal W}$ is independent of the basis, and is additive over orthogonal direct sums.

*Proof.* For $f=\sum a_ie_i$, $|f(x)|^2\le\|a\|_2^2\sum_i|e_i(x)|^2$ by Cauchy-Schwarz, with equality at $a_i=\overline{e_i(x)}$. Additivity holds because bases concatenate. $\square$

**Theorem 2.2 (gluing, S4451).** Let $X=X_1\times X_2$ be finite. Let $\mathcal W_1$ be a function space on $X_1$ containing a unimodular $\alpha$, and $\mathcal W_2$ a function space on $X_2$ containing the constants. Let $\mathcal W=\{f(x_1)+\alpha(x_1)h(x_2):f\in\mathcal W_1,h\in\mathcal W_2\}$. Then
$$\ell_{\mathcal W}(x_1,x_2)=\ell_{\mathcal W_1}(x_1)+\ell_{\mathcal W_2}(x_2)-1,\qquad\mathcal B(\mathcal W)=\mathcal B(\mathcal W_1)+\mathcal B(\mathcal W_2)-1.$$
Also $\mathcal B(\mathcal W_1\otimes\mathcal W_2)=\mathcal B(\mathcal W_1)\mathcal B(\mathcal W_2)$.

*Proof.* Let $\mathcal W_2^0$ be the mean-zero part, so $\mathcal W_2=\mathbb C\oplus\mathcal W_2^0$ and $\ell_{\mathcal W_2}=1+\ell_{\mathcal W_2^0}$. Since $\alpha\in\mathcal W_1$, $\mathcal W=\mathcal W_1\otimes1\ \oplus\ \alpha\otimes\mathcal W_2^0$. The sum is orthogonal: $\mathbb E[f\bar\alpha]\,\mathbb E[\bar h]=0$ for $h\in\mathcal W_2^0$. If $(e_i)$ and $(k_l)$ are orthonormal bases of $\mathcal W_1,\mathcal W_2^0$, then $(e_i\otimes1)\cup(\alpha\otimes k_l)$ is an orthonormal basis of $\mathcal W$, since $|\alpha|=1$. Thus $\ell_{\mathcal W}=\ell_{\mathcal W_1}(x_1)+|\alpha(x_1)|^2\ell_{\mathcal W_2^0}(x_2)$. The maximum over a product is the sum of the maxima. The tensor case uses the product basis. $\square$

For phases: if $\Phi_1$ on $\mathbb F_2^{n_1}$ contains $\alpha$ and $\Phi_2$ on $\mathbb F_2^{n_2}$ contains $1$, the glued family $\Phi_1\cup\alpha\Phi_2$ on $\mathbb F_2^{n_1+n_2}$ is a family of phases of size at most $|\Phi_1|+|\Phi_2|-1$. Peak-to-average adds across a glue and multiplies across a tensor.

**Theorem 2.3 (tree families).** Let $T$ be a rooted tree on $s$ vertices. To each edge $f$ assign a nonconstant real phase $\pi_f$ on its own block of variables, with $\eta_f=|\mathbb E\pi_f|$. Put $\phi_v=\prod_{f\in\mathrm{path}(v)}\pi_f$. Then
$$\mathcal B(\{\phi_v\})=1+\sum_f\Big(\frac{2}{1-\eta_f}-1\Big).$$
If all $\pi_f$ have rank $2$ ($\eta_f=\frac12$), then $\mathcal B=3s-2$, whatever the shape of $T$, and every nonzero combination has density at least $1/(3s-2)$.

*Proof.* $\mathrm{span}\{1,\pi\}$ is the space of functions of $\pi$, on two atoms of masses $(1\pm\eta)/2$. So $\mathcal B(\{1,\pi\})=\max(1/\text{mass})=2/(1-\eta)$. Add leaves one at a time: if $\Phi$ is the family built so far and $v$ a new leaf with parent $p$, apply Theorem 2.2 with $\mathcal W_1=\mathrm{span}\,\Phi$, $\alpha=\phi_p$, $\mathcal W_2=\mathrm{span}\{1,\pi_f\}$. Start from $\{1\}$, where $\mathcal B=1$. $\square$

**Checks.** $s=1$: $\mathcal B=1$. $s=2$: $\mathcal B=4$, the atom $\pi=-1$ of mass $\frac14$. $s=3$ on the path $\{1,\pi,\pi\pi'\}$: orthonormal basis $1$, $e(\pi)$, $\pi e(\pi')$ with $e(t)=(t-\frac12)/(\sqrt3/2)$; at $\pi=\pi'=-1$, $e^2=3$, so $\ell=1+3+3=7=3\cdot3-2$. The star $\{1,\pi,\pi'\}$ also gives $7$. The tower on one block is $s=2$, and the tensor rule gives $4^m=s^2$.

This makes Fact 5 of the brief an exact statement for trees: without cycles in the difference structure, $\mathcal B$ is linear in $s$. The tower differs from a tree only by its cycles.

## 3. Cut theorem

For a phase $\theta$ let $\mathrm{Per}(\theta)=\{y:\theta(x+y)=\theta(x)\ \forall x\}$, a subgroup, and $U(\theta)=\mathrm{Per}(\theta)^\perp$. Then $\theta$ is a function of the values $\langle u,x\rangle$, $u\in U(\theta)$. If the form of $\theta$ has rank $\rho$ then $\dim U(\theta)\le\rho+1$: by Lemma 0.1's proof, on $R=\ker C$ the scaled $\theta$ is a $\pm1$ character, and its kernel is $\mathrm{Per}(\theta)$.

**Theorem 3.1 (separator bound, S4452).** Let $g=\sum_{j\in J}c_j\phi_j$, fix a phase $\phi_*$, and put $\theta_j=\phi_j\bar\phi_*$. Let $J=\{*\}\sqcup S_1\sqcup\dots\sqcup S_p$ or $J=S_1\sqcup\dots\sqcup S_p$ (that is, $\phi_*$ may or may not occur), $U_i=\sum_{j\in S_i}U(\theta_j)$, $s_i=|S_i|$. Let $N$ be a subspace of the dual, of dimension $e$, such that the images $(U_i+N)/N$ are independent, i.e. their sum in the quotient is direct. Then
$$\|g\|_\infty^2\le2^e\Big(1+\sum_{i\le p}\big(\mathcal B_{\mathrm{DP}}(s_i+1)-1\big)\Big)\mathbb E|g|^2.$$

*Proof.* Let $W=N^\perp$, of codimension $e$, and fix a coset $x_0+W$. A functional in the dual is constant on the coset iff it lies in $N$. Choose lifts of bases of the $(U_i+N)/N$. Their union is linearly independent modulo $N$, so under the uniform measure on the coset the values of these lifts are independent uniform bits. Each $\theta_j$, $j\in S_i$, is on the coset a function of the lifts for $i$ only, since the rest of $U_i$ lies in $N$ modulo those lifts.

So the spaces $\mathcal W_i=\mathrm{span}(\{\theta_j|_{\rm coset}:j\in S_i\}\cup\{1\})$ have, after removing constants, pairwise orthogonal mean-zero parts $\mathcal W_i^0$: independent mean-zero variables are orthogonal. Then $\mathbb C\oplus\bigoplus_i\mathcal W_i^0$ is orthogonal and contains $g\bar\phi_*|_{\rm coset}$. By Lemma 2.1, $\ell\le1+\sum_i(\ell_{\mathcal W_i}-1)$ pointwise.

Each element of $\mathcal W_i$ is a combination of $s_i+1$ phases on the coset, identified with $\mathbb F_2^{n-e}$, so $\mathcal B(\mathcal W_i)\le\mathcal B_{\mathrm{DP}}(s_i+1)$ by S3421(2). Thus $|g(x_0)|^2\le(1+\sum_i(\mathcal B_{\mathrm{DP}}(s_i+1)-1))\mathbb E_{x_0+W}|g|^2$, and $\mathbb E_{x_0+W}|g|^2\le2^e\mathbb E|g|^2$. $\square$

**Corollary 3.2 (a subclass beating $\sqrt s$).** With equal parts $s_i\le\lceil s/p\rceil=:t-1$, S4391 gives
$$\log_2\frac{\|g\|_\infty^2}{\mathbb E|g|^2}\le e+\log_2(p+1)+4\sqrt{t\log_2(2t)}.$$
(In the proof of Theorem 3.1 bound $\mathcal B(\mathcal W_i)$ directly by the last clause of S4391 applied to $t$ phases, padding with zero coefficients when $s_i+1<t$; this avoids any monotonicity of $\mathcal B_{\mathrm{DP}}$. Then $1+\sum_i(\cdot-1)\le(p+1)2^{4\sqrt{t\log_2(2t)}}$.) So if $e\le s^{1/2-\varepsilon}$ and $p\ge s^{2\varepsilon}$, the exponent is $O(s^{1/2-\varepsilon}\sqrt{\log s})$. For a decomposition of $\delta_0$, where the left side is $n$, every such separator must satisfy $n\le e+\log_2(p+1)+4\sqrt{t\log_2(2t)}$.

**Checks.** $\{1,\pi,\pi'\}$ with independent blocks: $e=0$, $p=2$, $s_i=1$, $\mathcal B_{\mathrm{DP}}(2)=5$ (the recursion's minimum of $1+4\cdot1$ and $16$), bound $1+4+4=9\ge7$. $p=1$, $e=0$: the theorem reads $\mathcal B\le\mathcal B_{\mathrm{DP}}(s+1)$, consistent with S3421. Tower with base $1$: $U_i$ share blocks. Splitting on whether $1\in S$ gives $e$ of order $n$, so the theorem is weak on the tower: it needs no additive structure, the opposite of Corollary 1.2.

**Remark 3.3 (why no recursion is claimed).** One would like to recurse on the parts with $\mathcal B$ of the part in place of $\mathcal B_{\mathrm{DP}}$. The obstacle is that the part is then restricted to a coset, and $\mathcal B$ of a restricted family is not controlled by $\mathcal B$ of the family. Moreover restriction can increase cut rank: modulo $N$, $(U_1+N)\cap(U_2+N)$ may exceed $U_1\cap U_2+N$. So I state one shot only.

## 4. Product families: density exponent

**Theorem 4.1 (S4453).** Let $X=X_1\times\dots\times X_m$ be finite, and let $\Phi_i$ be a linearly independent set of functions on $X_i$. Let $\kappa\ge0$ be such that for each $i$ and each $w\ge1$, every combination of exactly $w$ elements of $\Phi_i$ with all coefficients nonzero has density at least $w^{-\kappa}$. Then every combination of exactly $s\ge1$ distinct products $\phi_1\otimes\dots\otimes\phi_m$, $\phi_i\in\Phi_i$, with all coefficients nonzero, has density at least $s^{-\kappa}$.

*Proof.* Induct on $m$; $m=1$ is the hypothesis. Write $x=(x_1,x')$ and $g=\sum_{\alpha\in A}\alpha(x_1)h_\alpha(x')$, where $A\subseteq\Phi_1$ is the set of first factors, $|A|=w$, and $h_\alpha$ is a combination of exactly $s_\alpha\ge1$ distinct products on $X_2\times\dots\times X_m$ with nonzero coefficients, $\sum_\alpha s_\alpha=s$. Products of independent sets are independent, so every $h_\alpha\ne0$. Pick $\alpha_0$ with $s_{\alpha_0}\le s/w$.

Let $x'$ have $h_{\alpha_0}(x')\ne0$. Then $x_1\mapsto g(x_1,x')$ is a combination of the elements of $A$ with $w'$ nonzero coefficients, $1\le w'\le w$, so it has density at least $w'^{-\kappa}\ge w^{-\kappa}$. Hence $\mathrm{dens}(g)\ge w^{-\kappa}\mathrm{dens}(h_{\alpha_0})\ge w^{-\kappa}(s/w)^{-\kappa}=s^{-\kappa}$, using the induction hypothesis for $h_{\alpha_0}$. $\square$

**Corollary 4.2.** Let $\varpi_1,\dots,\varpi_m$ be nonconstant phases on disjoint blocks, and $\phi_S=\prod_{i\in S}\varpi_i$. Every nonzero combination of $s$ of the $\phi_S$ has density at least $s^{-2}$, independently of $m$ and of the choice of sets $S$.

*Proof.* Take $\Phi_i=\{1,\varpi_i\}$, independent because $\varpi_i$ is nonconstant. For $w=1$ the density is $1$. For $w=2$, $a+b\varpi_i$ vanishes on at most one level set of $\varpi_i$. Every level set of a nonconstant phase has mass at most $\frac34$: if the linear part $m\ne0$ then $\varpi_i^2$ is a nonconstant character up to scalar, so the mass is at most $\frac12$; if $m=0$ then $\varpi_i=\pm(-1)^{q}$ with $q$ a nonconstant polynomial of degree at most $2$, whose level sets have mass at most $\frac34$. So the density is at least $\frac14=2^{-2}$, and $\kappa=2$ works. $\square$

**Checks.** $\delta_0=2^{-m}\sum_S\phi_S$ has $s=2^m$ and density $4^{-m}=s^{-2}$: tight. $s=1$: density $1$. $g=1+\phi_{[m]}$ has $s=2$ and density about $\frac12\ge\frac14$. Linear independence is needed: without it $h_\alpha$ could vanish.

Theorem 4.1 is a tensor stability statement: the conjecture "density $\ge s^{-\kappa}$" holds for a tensor product of independent families as soon as it holds for the factors. So a counterexample to polynomial density cannot come from tensoring small independent families. The exponent $\kappa=2$ is not known to be the worst for $\lambda_{\min}$: on $\{1,(-1)^{x_1x_2},(-1)^{x_1(1+x_2)}\}$, $\lambda_{\min}(G)=1-1/\sqrt2$, so $\log(1/\lambda_{\min})/\log s=1.11\ldots>1$, against $1$ for the tower. Its density exponent in the sense of Theorem 4.1 is still $2$, attained by $1-(-1)^{x_1x_2}$ at $w=2$, density $\frac14$.

## 5. Moved terms and private directions

Fix a phase $\phi_*$ and $y\ne0$. Put $\theta_j=\phi_j\bar\phi_*$. Term $j$ is *fixed* if $y\in\mathrm{Per}(\theta_j)$ and *moved* otherwise. Let $T$ be the set of moved terms, $\tau=|T|$. Define the Pauli-type operator
$$(Pf)(x)=\phi_*(x)\overline{\phi_*(x+y)}f(x+y),$$
a unitary with $\mathrm{supp}(Pf)=\mathrm{supp}(f)+y$. Note $\phi_*(x)\overline{\phi_*(x+y)}$ is a scalar times a character.

**Theorem 5.1 (S4454).** Let $g=\sum_jc_j\phi_j$ and $h=g-Pg$. Then $P\phi_j=\phi_j$ for fixed $j$, $h=\sum_{j\in T}c_j(\phi_j-P\phi_j)$ is a combination of at most $2\tau$ phases, and $\mathrm{dens}(g)\ge\frac12\mathrm{dens}(h)$. Consequently:

1. If $h\ne0$ then $\mathrm{dens}(g)\ge\frac12\mathcal B_{\mathrm{DP}}(2\tau)^{-1}\ge2^{-1-4\sqrt{2\tau\log_2(4\tau)}}$.
2. (Private direction.) If $\tau=1$ and the moved coefficient is nonzero, then $\mathrm{dens}(g)\ge\frac14$.
3. If $h=0$ and $H\not\ni y$ is a hyperplane, then $g\bar\phi_*$ is $y$-periodic, and $\mathrm{dens}(g)=\mathrm{dens}(g|_H)$ with $g|_H$ a combination of the restricted phases.

*Proof.* $P\phi_j(x)=\phi_*(x)\theta_j(x+y)$, which is $\phi_j(x)$ iff $\theta_j(x+y)=\theta_j(x)$ for all $x$. For $j\in T$, $P\phi_j$ is (scalar)(character)$\cdot\phi_j(x+y)$, and $\phi_j(x+y)$ is a phase, so $P\phi_j$ is a phase. Since $\mathrm{supp}(h)\subseteq\mathrm{supp}(g)\cup(\mathrm{supp}(g)+y)$, $\mathrm{dens}(h)\le2\mathrm{dens}(g)$.

(1) Apply S3421(2) and S4391 to $h$. (2) Here $h=c\,\phi(1-\zeta)$, where $\zeta=P\phi/\phi$ is a scalar times a character and $\zeta\not\equiv1$ because the term is moved. If the character is trivial, $\zeta$ is a constant other than $1$ and $\mathrm{dens}(h)=1$. Otherwise $\zeta$ takes two values with mass $\frac12$ each and at most one equals $1$, so $\mathrm{dens}(h)\ge\frac12$. (3) $h=0$ means $\phi_*\cdot(g\bar\phi_*)(\cdot+y)$ equals $g$, so $g\bar\phi_*$ is $y$-periodic. Its support is a union of cosets of $\langle y\rangle$, and $H$ is a transversal. $\square$

**Corollary 5.2 (every direction moves many terms of $\delta_0$).** Let $\delta_0=\sum_{j\le s}c_j\phi_j$ with all $c_j\ne0$. For every phase $\phi_*$ and every $y\ne0$, the number $\tau$ of moved terms satisfies $\mathcal B_{\mathrm{DP}}(2\tau)\ge2^{n-1}$, hence $\tau\log_2(4\tau)\ge(n-1)^2/32$.

*Proof.* $h=\delta_0-P\delta_0$ is supported on exactly the two points $0,y$ and is nonzero: at $0$ it equals $1$, since $P\delta_0(0)=\phi_*(0)\bar\phi_*(y)\delta_0(y)=0$. So $\mathrm{dens}(h)=2^{1-n}$, and $h$ is a combination of at most $2\tau$ phases. S3421(2) gives $\mathcal B_{\mathrm{DP}}(2\tau)\ge2^{n-1}$. S4391 gives $n-1\le4\sqrt{2\tau\log_2(4\tau)}$. $\square$

So the family of a decomposition of $\delta_0$ is a code: $y\mapsto$ (set of moved terms) has minimum weight at least about $n^2/(32\cdot2\log_2n)$ for every base, against every $y$. Any subfamily of $s-\tau$ phases with a common twisted period, in particular any cluster of that size with a nontrivial code, contradicts this unless $\tau$ is large. This is S4394's block step read as a statement on $\delta_0$, but it stays inside full-support phases: $h$ needs no flats.

**Limit, tight on the tower.** Theorem 5.1(1) is a recursion $d(s)\ge\frac12d(2\tau)$ on the least density $d$, and it gains only if $\tau<s/2$, that is, if a period is shared by more than half of the terms. The tower has none: $\tau\ge s/2$ for every $y\ne0$ and every base.

Proof of that. Let $y$ have nonzero part $y_i$ on block $i$. If $\phi_S\bar\phi_*$ and $\phi_{S'}\bar\phi_*$ both have period $y$, so does $\phi_{S\triangle S'}$. A product over disjoint blocks with period $y$ has each block factor $f$ with $f(\cdot+y_i)=\pm f$. But $\varpi_i$ takes the value $1$ once and $-1$ three times on its $4$ points, so neither sign works. Hence $i\notin S\triangle S'$, all fixed $S$ agree at $i$, and at most $s/2$ terms are fixed.

So on the tower the two-point recursion stops at the first step. The tower is split perfectly only by using both sign classes of a Pauli, which is what S4394 does at the price of flats.

## 6. Barrier: stabilizer certificates stop at order n^2

**Definition.** A *stabilizer certificate* for a family $\Phi$ of phases is a stabilizer state $\psi$ with $\psi(0)\ne0$ and $\langle\psi,\phi\rangle=0$ for all $\phi\in\Phi$. If one exists, then $\delta_0\notin\mathrm{span}\,\Phi$, since $\langle\psi,\delta_0\rangle=\overline{\psi(0)}\ne0$.

**Lemma 6.1.** Pauli elimination produces certificates. Let $P_1,\dots,P_k$ be commuting signed Paulis with $\Pi=\prod_l\frac{1-P_l}2$, $\Pi\phi=0$ for all $\phi\in\Phi$, and $\Pi\delta_0\ne0$. Then $\psi=\Pi\delta_0$ is a stabilizer certificate.

*Proof.* A nonzero Pauli projection of a stabilizer state is a multiple of a stabilizer state. $\psi(0)=\langle\delta_0,\Pi\delta_0\rangle=\|\Pi\delta_0\|^2\ne0$, and $\langle\psi,\phi\rangle=\langle\delta_0,\Pi\phi\rangle=0$. $\square$

**Lemma 6.2.** Let $P_k$ be the probability that a uniform symmetric $k\times k$ matrix over $\mathbb F_2$ is invertible. Then $P_0=1$, $P_1=\frac12$, $P_k=\frac12P_{k-1}+\frac12(1-2^{1-k})P_{k-2}$, and $P_k=\prod_{i=1}^{\lceil k/2\rceil}(1-2^{1-2i})>0.41$.

*Proof.* If $a_{11}=1$ (probability $\frac12$), the Schur complement of this pivot is a uniform symmetric matrix of size $k-1$. If $a_{11}=0$ and the first column vanishes, the matrix is singular. If $a_{11}=0$ and the first column has a first nonzero entry $a_{j1}$, the block on $\{1,j\}$ is invertible and the Schur complement is uniform of size $k-2$. This gives the recurrence. The product formula follows by induction, separately for $k=2l$ and $k=2l+1$: given $P_{2l-1}=P_{2l-2}(1-2^{1-2l})$, the recurrence gives $P_{2l}=P_{2l-1}$, and then $P_{2l+1}=\frac12P_{2l}+\frac12(1-2^{-2l})P_{2l}=(1-2^{-2l-1})P_{2l}$. Numerically the infinite product is $0.419$. $\square$

**Theorem 6.3 (S4455).** For every $n\ge1$ and every $t\ge\frac23n^2+2n+3$ there is a family of at most $t$ phases on $\mathbb F_2^n$ with no stabilizer certificate.

*Proof.* Let $\psi=\mathbf 1_A\tau$ be a stabilizer state with $\psi(0)\ne0$, so $A$ is a linear subspace, of dimension $k$. Let $\phi$ be uniform among $\mathbb Z_4$-forms $i^{m\cdot x+2q(x)}$, with $q$ having no linear part. Restriction to $A$ is a surjective homomorphism of groups of forms, so $\phi|_A$ is uniform, and so is $\bar\tau\phi|_A$ up to a scalar. Its symmetric matrix mod $2$ is a uniform symmetric $k\times k$ matrix. If it is invertible, Lemma 0.1(b) gives $|\mathbb E_A\bar\tau\phi|=2^{-k/2}\ne0$. So $\Pr[\langle\psi,\phi\rangle=0]\le1-P_k\le0.59$.

For $t$ independent uniform phases, a fixed $\psi$ is orthogonal to all with probability at most $0.59^t$. The number of stabilizer states up to scalar is $2^n\prod_{k=1}^n(2^k+1)\le2^{n^2/2+3n/2+2}$, as $\prod_k(1+2^{-k})<4$. Since $\log_2(1/0.59)>0.76$ and $0.76(\frac23n^2+2n+3)>\frac12n^2+\frac32n+2$, the union bound is below $1$. $\square$

**Reading.** A lower bound $Q(n)>t$ proved by producing, for each $t$-family, a commuting Pauli list that kills all terms but not $\delta_0$ cannot pass $t\approx\frac23n^2$, by Lemma 6.1. The theorem says nothing about $Q(n)$ itself: the bad families need not span $\delta_0$. To pass $n^2$ one must use that $\delta_0$ lies in the span, or non-stabilizer certificates. S4394's proof is not of this pure form, since its terminal step is near-orthogonality, so this is a barrier for elimination alone.

**Heuristic only.** For degree-$d$ phase certificates, $2^{\Theta(n^d)}$ candidates and orthogonality probability about $2^{-n/2}$ suggest reach of order $n^{d-1}$. Cubic certificates then give order $n^2$ again, so degree $4$ would be the first to pass it. I have no proof of any existence statement here.

## 7. Threshold example: Kerdock-type family

**Proposition 7.1 (S4456).** For every $m\ge1$ there are $s=2^m+1$ distinct phases on $\mathbb F_2^m$, linearly dependent, such that each pair is orthogonal or has form difference of full rank $m=\log_2(s-1)$, with $|\langle\phi,\phi'\rangle|=(s-1)^{-1/2}$. So near-orthogonality from pairwise rank cannot hold below rank scale $\log_2s$, against the Gershgorin scale $2\log_2s$.

*Proof.* Identify $\mathbb F_2^m$ with $\mathbb F=\mathbb F_{2^m}$. For $a\in\mathbb F$ let $S_a(x,y)=\mathrm{Tr}(axy)$. It is symmetric, additive in $a$, and nondegenerate for $a\ne0$, as the trace form is. Let $\theta_a$ be a phase with form $S_a$ (Lemma 0.2). Take $\{\theta_a:a\in\mathbb F\}$ together with $\theta_0\chi$ for one nontrivial character $\chi$. That is $2^m+1$ phases in the $2^m$-dimensional function space, hence dependent. For $a\ne b$, the form $S_a+S_b=S_{a+b}$ has rank $m$, and Lemma 0.1(b) gives modulus $2^{-m/2}$ for every ratio, including with a character. And $\theta_0\perp\theta_0\chi$. $\square$

**Remarks.** The conclusion survives there: the span is everything, so $\mathcal B=2^m=s-1$. So the threshold is a barrier for the method, not for the density statement. With all $\theta_a\chi_\alpha$ one gets $4^m$ phases of Gram rank $\sqrt{4^m}$ and overlaps $0$ or $s^{-1/4}$, the mutually unbiased bases. $m=1$: $\mathbb F=\mathbb F_2$, $S_1(x,y)=xy$, phases $1,i^x,(-1)^x$: three phases in dimension $2$, and $|\langle1,i^x\rangle|=|\frac{1+i}2|=2^{-1/2}$. Correct.

## 8. Tightness of the scale-gap method on chains

**Configuration $\mathcal C(L,q)$.** Take pairwise disjoint pairs of variables and rank-$2$ phases $\pi_k$ ($k\le L$), $\pi_{k,l}$ ($k\le L$, $l\le q$), each of the form $(-1)^{uv}$. Put $w_0=1$, $w_k=\pi_1\cdots\pi_k$, and let the family be $\{w_k\}_{0\le k\le L}\cup\{w_k\pi_{k,l}\}_{k\le L,l\le q}$. It is a tree family (Theorem 2.3): a path with $q$ leaves on each vertex but the root. Its size is $s=1+L(q+1)$. Rank distance is twice the tree distance, so the graph of pairs at rank $2$ is connected, and every even rank up to about $2L$ occurs: no rank scale has a gap.

**Theorem 8.1 (S4457).** For $\mathcal C(L,q)$, $\mathcal B=3s-2$. But every application of Theorem 1.1 to it (any $W$, any partition, any $A_i$, with $\varepsilon<1$) has $m\le2$ and cost
$$e+\log_2\sum_i\Sigma_i\ \ge\ \frac{L-3}2.$$
For $L=q$ this cost is at least $\frac12\sqrt s-2$ bits, against the truth $\log_2(3s-2)$.

*Proof.* $\mathcal B=3s-2$ is Theorem 2.3.

Suppose tree-adjacent $j\in C_i$, $j'\in C_{i'}$ with $i\ne i'$. On $W$, $A_i+A_{i'}=(A_i+B_j)+(B_j+B_{j'})+(B_{j'}+A_{i'})$, so $r_{ii'}\le r_{ij}+2+r_{i'j'}\le\log_2\Sigma_i+\log_2\Sigma_{i'}+2$, and therefore $\varepsilon_{ii'}\ge\frac12$.

Consider the graph on parts with an edge when some tree edge joins them. It is connected, since the tree is. If a part had two neighbours then $\varepsilon\ge1$. So all degrees are at most $1$, and connectivity gives $m\le2$.

Some part $C$ contains at least $s/2$ elements. Index $0$ carries one element and each index $k\ge1$ carries $q+1$, so if $C$ meets $I$ indices then $1+I(q+1)\ge\frac12(1+L(q+1))$, whence $I\ge(L-1)/2$. So $C$ has $j,j'$ with indices differing by at least $I-1\ge(L-3)/2$, and their tree distance is at least that, so $\mathrm{rk}(B_j+B_{j'})\ge L-3$. By Lemma 0.2, $\mathrm{rk}((B_j+B_{j'})|_W)\ge L-3-2e$, while by subadditivity through the centre of $C$ it is at most $2\log_2\Sigma_C$. So $e+\log_2\Sigma_C\ge(L-3)/2$. $\square$

**Reading.** This answers the question in the list. A scale-gap or regularisation argument that works by cosets and near-orthogonality between clusters needs separation above the sum of the two cluster costs. On a chain the separation of two touching clusters is at most that sum plus $2$, at every scale. So the method costs the diameter, here about $\sqrt s$, and does not beat $\sqrt s$ on the chain, although the truth is logarithmic. What does work on the chain is exact independence (Section 2), which is not a rank condition.

I have not computed what the run of S4394 gives on this family, so I claim nothing about it beyond the generic bound of S4391.

## 9. Two small density bounds free of s

**Proposition 9.1 (fourth moment, S4459).** Let $g=\sum_{j\le s}c_j\phi_j\ne0$, $s\ge2$. Suppose every quadruple $(a,b,c,d)$ with $\{a,b\}\ne\{c,d\}$ as multisets has $\mathrm{rk}(B_a+B_b+B_c+B_d)\ge4\log_2s$. Then $\mathrm{dens}(g)\ge\frac1{12}$.

*Proof.* Taking $a=c$, the hypothesis gives $\mathrm{rk}(B_b+B_d)\ge4\log_2s$ for $b\ne d$, so $|\langle\phi_b,\phi_d\rangle|\le s^{-2}$ by Lemma 0.1. Then $\mathbb E|g|^2\ge\|c\|_2^2-s^{-2}\|c\|_1^2\ge(1-s^{-1})\|c\|_2^2\ge\frac12\|c\|_2^2$. Expanding $\mathbb E|g|^4=\sum c_ac_b\bar c_c\bar c_d\mathbb E\phi_a\phi_b\bar\phi_c\bar\phi_d$: the paired terms are at most $2\|c\|_2^4$ in total, and the rest at most $\|c\|_1^4s^{-2}\le\|c\|_2^4$. So $\mathbb E|g|^4\le3\|c\|_2^4$. By Cauchy-Schwarz, $(\mathbb E|g|^2)^2\le\mathbb E|g|^4\,\mathrm{dens}(g)$. $\square$

This replaces the $1/s$ of the simple statement in the list by a constant, for Sidon-type families. It fails on the tower, whose quadruples $S\triangle T\triangle U\triangle V=\emptyset$ cancel.

**Proposition 9.2 (real degree, S4458).** Fix coordinates on $\mathbb F_2^n$ and a phase $\phi_*$. If each $\phi_j\bar\phi_*$ is, as a multilinear polynomial over $\mathbb C$ in $x\in\{0,1\}^n$, of degree at most $D$, then each nonzero combination has density at least $2^{-D}$, whatever the number of terms.

*Proof.* A combination is, after dividing by $\phi_*$, a nonzero multilinear polynomial $f$ of degree at most $D$ on the cube. Induct on $n$: write $f=x_nf_1+f_0$. If $f_1=0$, then $f=f_0$ does not depend on $x_n$ and we are done by induction on $n-1$. If $f_1\ne0$, $f_1$ has degree at most $D-1$; at each $x'$ with $f_1(x')\ne0$, at least one of $x_n=0,1$ gives $f\ne0$, so $\mathrm{dens}(f)\ge\frac12\mathrm{dens}(f_1)\ge2^{-D}$. If $D=0$ then $f$ is a nonzero constant. $\square$

Examples: phases with at most $k$ monomials have $D\le2k$, by $\phi=\prod_l(1+(i^{m_l}-1)x_l)\prod_{l<l'}(1-2x_lx_{l'})^{b_{ll'}}$ and $(1-2x_lx_{l'})$ of degree $2$. So $\mathrm{span}\{1,(-1)^{x_lx_{l'}}\}$, of dimension $1+\binom n2$, has density at least $\frac14$ everywhere. Tight on $(1-(-1)^{x_1x_2})/2$. On the tower $D=n$, and $\delta_0$ meets it.

## 10. What failed

1. **Regularisation by rank filtration.** Let $V_\rho$ be the span of forms of rank at most $\rho$ in the span of differences, $d_\rho=\dim V_\rho$. Killing $V_\rho$ costs up to $\rho d_\rho$ bits and drops other ranks by twice that. Chains of gaps $\rho_{i+1}\approx2\rho_id_{\rho_i}$ grow at least geometrically and exit the range $\rho\le n$ after few steps. If $d_{\rho_0}\ge\sqrt s/\rho_0$ at the first scale, the kill already costs $\sqrt s$. Section 8 makes this exact.
2. **Block step of S4394.** Replacing the terminal cost by $2t\mathcal B(r)$, as S2384 nearly does, does not change the exponent: $D=(2t)^{2q}$ stays. The whole recursion only needs a better bound than $2^m$ for $t$ phases on $m$ logical qubits with $m\approx\sqrt t$. That is the original question, at the balanced point.
3. **Littlewood-Offord.** It works for private directions (Theorem 5.1(2), $\mathrm{dens}\ge\frac14$) and for pairwise independent petals. It has no grip when every direction moves at least half of the terms, as in the tower, or when all forms have full rank.
4. **$\lambda_{\min}$ of the Gram matrix.** It gives only $\mathcal B\le s/\lambda_{\min}$, and it vanishes on dependent families, which occur already at four terms: $(-1)^{x_1}+(-1)^{x_2}=(-1)^{x_1x_2}+(-1)^{x_1+x_2+x_1x_2}$. So a uniform lower bound on $\lambda_{\min}$ needs linear independence and is sensitive to near-dependencies, while $\mathcal B$ and density are not. I worked with $\mathcal B=\max\ell$ instead.
5. **Recursive gluing with cut rank.** See Remark 3.3: restriction is not controlled.
