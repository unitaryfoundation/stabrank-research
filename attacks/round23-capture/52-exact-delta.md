# 52 -- exact capture of delta_0 by Clifford phases: E(h)

**Status (2026-09-28): DONE; see Hand-back.** Proved: $E(h)\ge h/2+1$ (radical splitting, sharp on the gadget), $E(3)=E(4)=4$ unconditionally, image-size lemma ($\ge2^{\lceil h/2\rceil}-1$ row types, sharp), dual ($X$-free stabilizer rank of $\lvert+\rangle^{\otimes h}$) and exterior-algebra reformulations. Superlinear: **not reached**. The route is reduced to Conjecture 6.3 (cheap radical).

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**.

Notation. A Clifford phase on $\F_2^h$ is $\omega=\kappa\, i^{Q}$, $\kappa\in\mathbb C^*$, $Q(y)=\sum_sa_sy_s+2\sum_{s<t}b_{st}y_sy_t\bmod4$; its $\F_2$-form $\beta_\omega$ has $\beta_{ss}=a_s\bmod2$, $\beta_{st}=b_{st}$ (39 §6). Ratios and products of Clifford phases are Clifford phases, with $\beta_{\omega\bar\omega'}=\beta_\omega+\beta_{\omega'}$. $E(h)$ = least $p$ with $\delta_0\in V=\mathrm{span}(\omega_1,\dots,\omega_p)$. For a phase normalised by $Q(0)=0$, write $L=Q\bmod2$ (the **low bit**, $\F_2$-degree $\le1$) and $H=\lfloor Q/2\rfloor\bmod 2$ (the **high bit**, degree $\le2$; 04 Lemma 3.1 step 3). The value $\omega(y)$ determines and is determined by $(L(y),H(y))$.

**Standing facts used (Proved).**
- (F1) *Monotonicity.* $E(k)\le E(h)$ for $k\le h$: restrict to a $k$-dim linear subspace; restrictions of Clifford phases are Clifford phases (44 §2) and $\delta_0$ restricts to $\delta_0$.
- (F2) *Degree lemma.* If $f:\F_2^h\to\F_2$ has $\deg f<h$ and $f(y)=0$ for all $y\ne0$, then $f\equiv0$. (Otherwise $f=\delta_0$, which has degree $h$.)
- (F3) *Upper bounds.* $E(h+2)\le2E(h)$ and $E(h+1)\le2E(h)$ (tensor with the 2-qubit gadget $\tfrac12(1+(-1)^{y_1+y_2+y_1y_2})$ or with $\tfrac12(1+(-1)^{y})$). Hence $E(h)\le2^{\lceil h/2\rceil}$.

---

## 1. Dual (Hadamard-frame) formulation (Proved)

**Lemma 1.1.** Let $\omega$ be a Clifford phase with form $\beta$ of rank $r$. Then $\hat\omega=H^{\otimes h}\omega$ is a stabilizer state $\propto i^{Q^\ast}\mathbf 1_{a+U}$ with $\dim U=r$, and the form of $Q^\ast$ restricted to $U$ is **nondegenerate** (symmetric, not necessarily alternating). Conversely every stabilizer state $i^{Q^\ast}\mathbf 1_{a+U}$ whose form is nondegenerate on $U$ is the Hadamard transform of a full-support Clifford phase.

*Proof.*
- A stabilizer state $s$ has full support iff its stabilizer group contains no nontrivial pure-$Z$ element $\pm Z^b$ (such an element forces $s$ onto $\{b\cdot y=\text{const}\}$; conversely if the group has no pure-$Z$ element its support is $\F_2^h$, since the support of a stabilizer state is the coset cut out by its pure-$Z$ elements). Full-support stabilizer states are exactly the Clifford phases (up to scalar).
- $H^{\otimes h}$ swaps $X$ and $Z$. So $\hat\omega$ ranges over stabilizer states with **no nontrivial pure-$X$ stabilizer** ("$X$-free").
- For $s=i^{Q^\ast}\mathbf 1_{a+U}$: $\pm X^v$ (up to phase) stabilizes $s$ iff $v\in U$ and $s(y+v)/s(y)$ is constant on $a+U$, i.e. $D_v i^{Q^\ast}=c_v(-1)^{\beta^\ast(v,\cdot)}$ is constant on $U$, i.e. $v\in\mathrm{rad}(\beta^\ast\vert_U)$. So $X$-free $\iff$ $\beta^\ast\vert_U$ nondegenerate.
- $\dim U=r$: $\lvert\hat\omega\rvert^2$ is uniform on $2^{r}$ points (39 standing facts: the Fourier support of a rank-$r$ phase has exactly $2^r$ elements). $\square$

**Corollary 1.2 (dual formulation).** $E(h)$ is the least number of $X$-free stabilizer states (states $i^{Q}\mathbf 1_{a+U}$ with nondegenerate form on $U$; points $\lvert a\rangle$ included, $U=0$) whose span contains $\lvert+\rangle^{\otimes h}$. In words: the *$X$-free stabilizer rank* of $\lvert+\rangle^{\otimes h}$. (The unrestricted rank is $1$; $\lvert+\rangle^{\otimes h}$ itself is the maximally non-$X$-free state.) The gadget is self-dual: $\mathbf 1_{\F_2^2}=(-1)^{y_1\vee y_2}+2\delta_{00}$.

**Corollary 1.3 (rank coverage; Proved).** If $\delta_0=\sum_{j\le p}c_j\omega_j$ then $\sum_j2^{\mathrm{rk}\beta_j}\ge2^h$; in particular $\max_j\mathrm{rk}\beta_j\ge h-\log_2p$. *Proof.* $\lvert+\rangle^{\otimes h}$ has full support, so the supports $a_j+U_j$ of the dual states cover $\F_2^h$. $\square$
(Coverage is weak: it cannot give more than $p\ge1$ when some phase has full rank. It is recorded because it is the dual face of 04's coverage arguments.)

---

## 2. Three phases never suffice: $E(3)=E(4)=4$ unconditionally (Proved)

39 proved $m(3)=m(4)=4$ only for the $\F_2$ shadow (pm-independent families); 44 §7 showed $E(3)\ge3$.

**Lemma 2.1 (constant off the origin).** For $h\ge3$, a Clifford phase that is constant on $\F_2^h\setminus\{0\}$ is constant.
*Proof.* Normalise $\omega=\kappa i^{Q}$, $Q(0)$ arbitrary. Both bits of $Q$ ($L$ of degree $\le1$, $H$ of degree $\le2$) are constant off $0$. By (F2) with $h\ge3$ they are constant everywhere. $\square$

**Theorem 2.2.** For every $h\ge3$, $E(h)\ge4$. Hence $E(3)=E(4)=4$.
*Proof.* Suppose $\delta_0=c_1\omega_1+c_2\omega_2+c_3\omega_3$. Multiply by $\bar\omega_1$ ($\bar\omega_1\delta_0\propto\delta_0$) and rescale: WLOG $\omega_1=1$, $\omega_2=a$, $\omega_3=b$ with $a(0)=b(0)=1$ and values in $\mu_4$. Put $\phi(y)=(1,a(y),b(y))$. The hypothesis says $\langle c,\phi(y)\rangle=0$ for $y\ne0$ and $\langle c,\phi(0)\rangle\ne0$ (bilinear pairing). In particular it is impossible that $\phi(0)=\phi(y)$ for some $y\neq 0$.
- *Some $c_j=0$.* If $c_3=0$ then $c_2\neq0$ (else $\delta_0$ is constant) and $a=-c_1/c_2$ off $0$; by Lemma 2.1 $a$ is constant, so $\phi(0)=\phi(y)$ in the first two coordinates, and the relation holds at $0$: contradiction. $c_2=0$ is symmetric. If $c_1=0$ then $a\bar b$ is constant off $0$, hence constant (Lemma 2.1; $a\bar b$ is a Clifford phase), so $c_2a+c_3b=(c_2\kappa+c_3)b$ vanishes off $0$, hence $c_2\kappa+c_3=0$ and it vanishes at $0$: contradiction.
- *All $c_j\neq0$.* For $y\ne0$: $\lvert c_1+c_2a(y)\rvert=\lvert c_3\rvert$. The unit circle meets the circle of radius $\lvert c_3/c_2\rvert$ about $-c_1/c_2\neq0$ in at most two points, so **$a$ takes at most two values off $0$**, and $b(y)=-(c_1+c_2a(y))/c_3$ is a function of $a(y)$ there.
  - One value: $a$ constant (Lemma 2.1), then $b$ is constant off $0$, hence constant; $\phi(0)=\phi(y)$. Contradiction.
  - Two values $u\ne u'$: choose a bit $\theta\in\{L_a,H_a\}$ separating $u,u'$ (distinct elements of $\Z_4$ differ in a bit). Off $0$, each of the four bits $L_a,H_a,L_b,H_b$ equals $\epsilon+\lambda\theta$ for constants $\epsilon,\lambda\in\F_2$ (it is a function of $a(y)\in\{u,u'\}$, i.e. of $\theta(y)$). Each $\text{bit}+\epsilon+\lambda\theta$ has degree $\le2<h$ and vanishes off $0$, so by (F2) it vanishes at $0$. Since $\theta$ takes both values off $0$, pick $y\ne0$ with $\theta(y)=\theta(0)$: all four bits agree at $y$ and $0$, so $\phi(y)=\phi(0)$. Contradiction.

So $E(h)\ge4$ for $h\ge3$; with (F1), (F3): $4\le E(3)\le E(4)\le4$. $\square$

*Remark.* The proof is the $p=3$ case of a general mechanism (§3): off $0$ the phase vector must take many values, and the few-value case collapses by the degree lemma. Warning alone gives only $E(3)\ge2$.

---

## 3. The bit map and the image-size lemma (Proved)

Normalise all phases by $Q_j(0)=0$ and let $P=(L_1,H_1,\dots,L_p,H_p):\F_2^h\to\F_2^{2p}$ be the **bit map** (every coordinate has degree $\le2$; the $L_j$ have degree $\le1$). Let $W=P(\F_2^h\setminus\{0\})$. Since $\phi(y)=(i^{Q_j(y)})_j$ is a function of $P(y)$, $\delta_0\in V$ iff there is $c$ with $\langle c,\phi\rangle$ zero on $W$ and nonzero at $P(0)=0$.

**Lemma 3.1 (degree closure).** Let $\delta_0\in V$. If $G:\F_2^{2p}\to\F_2$ vanishes on $W$ and has weighted degree $<h$ (low bits weight $1$, high bits weight $2$), then $G(0)=0$. In particular this holds for every $G$ of ordinary degree $\le\lceil h/2\rceil-1$.
*Proof.* $G\circ P$ has degree $<h$ and vanishes off $0$; apply (F2). $\square$
Chevalley–Warning is the case $G=\prod(1+\text{bits})$ of weighted degree $3(p-1)$ (after $\omega_1=1$), which shows $0\notin W$ needs $3(p-1)\ge h$. **This part of the argument does not use $\delta_0\in V$; it only uses $0\notin W$.**

**Theorem 3.2 (image size).** If $\delta_0\in V$ then the phase vector $\phi$ takes at least $2^{\lceil h/2\rceil}-1$ distinct values on $\F_2^h\setminus\{0\}$. This is sharp: the gadget family on $h=2t$ takes exactly $2^t-1$.
*Proof.* Let $k=\lceil h/2\rceil-1$ and $S=W\cup\{0\}$ ($0\notin W$ since $\delta_0\in V$). Suppose $\lvert S\rvert\le2^{k+1}-1$. The restriction map $\mathrm{RM}(k,2p)\to\F_2^S$ either hits $\delta_0\vert_S$ — giving $G$ of degree $\le k$ with $G\vert_W=0$, $G(0)=1$, contradicting Lemma 3.1 — or misses it, and then some $\mu:S\to\F_2$ annihilates the image with $\mu(0)=1$. Extended by zero, $\mu$ is a nonzero word of $\mathrm{RM}(k,2p)^\perp=\mathrm{RM}(2p-k-1,2p)$, of weight $\ge2^{k+1}>\lvert S\rvert$. Contradiction. So $\lvert W\rvert\ge2^{k+1}-1$.
Sharpness: on $h=2t$ the gadget phases are $(-1)^{\langle S,o(y)\rangle}$, $o(y)=(y_{2i-1}\vee y_{2i})_i\in\F_2^t$, so $\phi(y)$ depends only on $o(y)\ne0$. $\square$

*What it gives and what it does not.* The rows of the $2^h\times p$ design lie in a hyperplane $c^\perp$ of $\mathbb C^p$ yet take $\ge2^{h/2}$ values. A hyperplane can hold up to $4^{p-2}$ vectors of $\{1\}\times\mu_4^{p-1}$, so counting alone gives only $p\ge h/4+O(1)$. So the image lemma is a *structural* constraint (exponentially many row types), not by itself a counting bound; see §6.2 for how far the closure framework can go.

---

## 4. Radical splitting: the doubling mechanism, and $E(h)\ge h/2+1$ (Proved)

This uses tool (ii) (translation) and is the mechanism behind the gadget's doubling.

**Definition.** For a family $\mathcal F=(\omega_1,\dots,\omega_p)$ on $\F_2^h$ put $B_j=\beta_j-\beta_1$ ($j\ge2$). Call $e\ne0$ **admissible** if $B_j(e,e)=0$ for all $j$ (these are $p-1$ linear conditions, since $B(e,e)=\sum_s(B)_{ss}e_s$ over $\F_2$). Its **cost** is $r(e)=\dim\mathrm{span}_{\F_2}\{B_je:j\ge2\}\le p-1$, and $\rho(\mathcal F)=\min_e r(e)$ over admissible $e$ ($\rho=\infty$ if none).

**Lemma 4.1 (radical splitting).** If $\delta_0\in\mathrm{span}\,\mathcal F$ on $\F_2^h$ and $e$ is admissible, then
$$p\ \ge\ 2\,E\big(h-1-r(e)\big).$$
More precisely, the family splits into two disjoint subfamilies, each of which (restricted to a subspace of dimension $\ge h-1-r(e)$) spans the point mass there.

*Proof.*
- Let $M=\{m:B_j(e,m)=0\ \forall j\}$, a linear subspace of codimension $r(e)$, containing $e$ (admissibility) and $0$. Restrict everything to $M$ (F1): $\delta_0^M\in\mathrm{span}(\omega_j\vert_M)$.
- Put $r_j=\omega_j\bar\omega_1\vert_M$ (Clifford phases on $M$, form $B_j\vert_M$) and $V'=\mathrm{span}(r_j)\ni\bar\omega_1(0)\delta_0^M$.
- Translation rule: $r_j(y+e)=r_j(y)\,c_j\,(-1)^{B_j(e,y)}=c_jr_j(y)$ for $y\in M$, with $c_j$ constant. Applying twice ($2e=0$): $c_j^2=1$, so $c_j=\pm1$. Hence each $r_j$ is an eigenvector of the translation $T_e$ on $\mathbb C^M$, and $V'$ is $T_e$-invariant.
- The projections $P_\pm=\tfrac12(1\pm T_e)$ preserve $V'$ and $P_\pm V'=\mathrm{span}\{r_j:c_j=\pm1\}$. Now $P_\pm\delta_0=\tfrac12(\delta_0\pm\delta_e)\in V'$, so $\delta_0\pm\delta_e\in\mathrm{span}\{r_j:c_j=\pm1\}$.
- Restrict to a complement $K$ of $e$ in $M$ ($0\in K$, $e\notin K$, $\dim K=\dim M-1\ge h-1-r(e)$): $(\delta_0\pm\delta_e)\vert_K=\delta_0^K$. So each class $\{j:c_j=\pm1\}$ has at least $E(\dim K)$ members. With (F1) the claim follows. $\square$

*Check on the gadget.* On $h=2t$, $\beta_S=\bigoplus_{i\in S}\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $\beta_\emptyset=0$. For $e=e_1$ (admissible: zero diagonals), $B_Se_1\in\{0,e_2\}$, so $r(e_1)=1$ and the lemma gives $2^t\ge2E(2t-2)$: exactly the gadget recursion, with equality. So the lemma is sharp.

**Theorem 4.2.** $E(h)\ge2E(h-E(h))$ whenever $E(h)\le h$. Consequently
$$E(h)\ \ge\ \tfrac h2+1\qquad\text{for all }h\ge0,$$
improving Chevalley–Warning ($E(h)>\tfrac{h-1}3+1$) in the leading constant.
*Proof.* Let $p=E(h)\le h$ and take a minimal family. The $p-1$ admissibility conditions leave a space of dimension $\ge h-p+1\ge1$, so an admissible $e$ exists, with $r(e)\le p-1$. Lemma 4.1 and (F1): $p\ge2E(h-p)$.
Induction for $E(h)\ge(h+2)/2$: $E(0)=1$, $E(1)=2$. For $h\ge1$: if $p>h$ then $p\ge h+1\ge(h+2)/2$; otherwise $p\ge2E(h-p)\ge h-p+2$, i.e. $p\ge(h+2)/2$. $\square$

With the small values of §2 the recursion gives a little more: $E(h)\ge\min\{p:\ p>h\text{ or }p\ge2E(h-p)\}$ with $E(0)=1$, $E(1)=E(2)=2$, $E(3)=E(4)=4$ yields $E(5)\ge4$, $E(6)\ge4$, $E(7)\ge5$, $E(8)\ge6$, $E(9)\ge7$, $E(10)\ge8$, and asymptotically $h/2+O(1)$.

**Corollary 4.3 (iterated splitting).** If $R$ is a $\rho$-dimensional subspace that is totally isotropic for every $B_j$, and $M=\{m:B_j(R,m)=0\ \forall j\}$, then $p\ge2^\rho E(\dim M-\rho)$. (Apply Lemma 4.1 $\rho$ times inside $M$; the characters of $R$ label $2^\rho$ disjoint classes.) For form span $t=\dim\mathrm{span}\{B_j\}$ this gives $p\ge2^{s}$ with $s\approx h/(t+1)$: the exact analogue of 39 Cor 3.3. (In the iteration, choose each complement $K$ to contain the remaining basis vectors of $R$; within a class the differences are $B_j-B_{j'}$, and $R'$ stays isotropic and orthogonal to $K$.)

---

## 5. The $\F_2$ shadow (39 Problem 6.4) is an exterior-algebra Waring problem (Proved reformulations)

**5.1 $\mathcal A_h$ is the exterior algebra and $\mathrm{GL}_h$ acts.** Over $\F_2$, $\mathcal A_h=\F_2[z]/(z_s^2)=\Lambda(\F_2^h)$ (commutative since $-1=1$). Every linear substitution $z\mapsto Mz$ is an algebra endomorphism, because $(\sum_sa_sz_s)^2=\sum a_s^2z_s^2=0$ in characteristic $2$; it sends $z_1\cdots z_h\mapsto\det(M)\,z_1\cdots z_h$. It maps $1+z_s\mapsto1+\ell$ and $1+z_sz_t\mapsto1+\ell\ell'$ ($\ell,\ell'$ linear forms), which lie in $\Gamma_h$: $1+\ell=\mathrm{pm}$ of a rank-one form, and $1+\ell\ell'$ is a product of edge generators (e.g. $1+z_1z_3+z_2z_3=(1+z_1z_3)(1+z_2z_3)$). So $\Gamma_h$ is $\mathrm{GL}_h$-stable, and
$$\Gamma_h=\{(1+\lambda)\,\mathrm{Exp}(\omega):\lambda\in\Lambda^1,\ \omega\in\Lambda^2\},\qquad \mathrm{Exp}(\omega)=\sum_k\omega^{(k)}$$
(divided powers; $\omega^{(k)}$ = sum over $k$-matchings, which is what Lemma 6.1's monomer–dimer expansion is). **Problem 6.4 = write the volume form as an $\F_2$-sum of $m$ exponentials of $(1{+}2)$-forms.** In characteristic $0$ the analogous problem for $\omega^{h/2}$ is solved by $h/2+1$ scalings $\mathrm{Exp}(t\omega)$ (Vandermonde); over $\F_2$ there are no scalars, which is where any superlinear lower bound must come from.

**5.2 Pairing (dual) form.** The pairing $\langle a,b\rangle=[ab]_{\mathrm{top}}$ is nondegenerate on $\mathcal A_h$, and $\langle\mathrm{pm}(\beta),\mathrm{pm}(\gamma)\rangle=\det(\beta+\gamma)$ (Lemma 6.2 plus Lemma 6.1's top coefficient), while $\langle z^{[h]},g\rangle=1$ for every $g\in\Gamma_h$. $\Gamma_h$ spans $\mathcal A_h$ ($z^S=\prod_{s\in S}(1+(1+z_s))$). Hence:

**Proposition 5.3.** $z^{[h]}=\sum_{\beta\in B}\mathrm{pm}(\beta)$ iff for every $X\in\mathrm{Sym}_h(\F_2)$ the number of $\beta\in B$ with $\det(X+\beta)=1$ is odd; equivalently (restricting $X$ to diagonal matrices, which already separates all principal minors)
$$\sum_{\beta\in B}\det\big(\mathrm{diag}(d)+\beta\big)\ \equiv\ 1\pmod2\qquad\forall d\in\F_2^h .$$
So $m(h)$ is the least number of translates of the determinant function on $\mathrm{Sym}_h(\F_2)$ summing to the constant $1$ (convolution $1_B*\det\equiv1$). The gadget: $\det(X)+\det(X+E_{12}+E_{21})=1$ on $\mathrm{Sym}_2$.

**5.4 Why Reed–Muller duality does not bound $m(h)$ (Proved negative).** The valid $1_B$ are exactly the words $f\in C^\perp$ with $\langle f,\det\rangle=1$, where $C=\mathrm{span}\{\beta\mapsto\det\beta_X:X\subsetneq[h]\}$. A bound $m\ge2^{r+1}$ would follow from $C\supseteq\mathrm{RM}(r,n)$. But each monomial of the entries lies in exactly one $\det\beta_X$ (it is a monomer–dimer cover of a unique $X$), so e.g. $a_1b_{23}\notin C$: $C\not\supseteq\mathrm{RM}(2,n)$ for $h\ge3$. $\mathrm{GL}$-invariance adds nothing: $\det(R^\top\beta R)$ is alternating multilinear in the columns of $R$ (each monomer–dimer term uses each column once, and $R_a^\top\beta R_a=\sum_s(R_a)_s\beta_{ss}$ is linear over $\F_2$), so it is a combination of principal minors. This route yields only $C\supseteq\mathrm{RM}(1,n)$, i.e. $m(h)\ge4$ for $h\ge3$ (39's value).

---

## 6. What a superlinear bound needs

**6.1 The real sub-problem is a clean Boolean question (Proved).** For real phases $(-1)^{q_j}$ ($q_j$ $\F_2$-quadratic, $q_j(0)=0$), $\delta_0=\sum_jc_j(-1)^{q_j}$ forces $1=\sum c_j$ (evaluate at $0$) and then $\mathrm{OR}_h=1-\delta_0=2\sum_jc_jq_j$ as real functions; conversely $\mathrm{OR}_h=\sum_ja_jq_j$ gives $\delta_0=(1-\tfrac12\sum a_j)\cdot1+\sum_j\tfrac{a_j}2(-1)^{q_j}$. So, with $E_{\mathbb R}$ the real-phase version,
$$E_{\mathbb R}(h)-1\ \le\ s_2(\mathrm{OR}_h)\ \le\ E_{\mathbb R}(h),$$
where $s_2(f)$ = least number of Boolean functions of $\F_2$-degree $\le2$ whose **real** span contains $f$. For degree $1$ (parities) $s_1(\mathrm{OR}_h)=2^h-1$ (full Fourier support). The gadget gives $s_2(\mathrm{OR}_{2t})\le2^t-1$. Nothing superlinear is known for $s_2$; this is the version to hand to people outside the program. Real families are special families, so $E(h)\le E_{\mathbb R}(h)$ and a superlinear bound for $E$ implies one for $s_2(\mathrm{OR}_h)$. The converse transfer is weak: restricting to $\ker(L_2,\dots,L_p)$ (after $\omega_1=1$) gives only $E(h)\ge E_{\mathbb R}(h-E(h)+1)$, which yields at best $E(h)\ge h/2$. So the real case is a **necessary test case**, not a reduction.

**6.2 The closure framework is capped at linear (Sketch).** Lemma 3.1 plus linear algebra gives: if $\delta_0\in V$, then with $U=\mathrm{span}_{\mathbb C}\phi(\F_2^h\setminus0)\not\ni\phi(0)$ and $Z_U$ the bit-vectors of $\mu_4$-points of $U$, every $G$ vanishing on $Z_U$ with $G(0)=1$ has weighted degree $\ge h$. So $E(h)\ge\min\{p:\Delta(p)\ge h\}$ with $\Delta(p)=\max_UD(U)$. The gadget shows $\Delta(2^t)\ge2t$. But take (after normalising $\omega_1=1$, $m=p-1$) the hyperplane $U=\{w:\sum_{j\ge2}w_j=(m-2k)w_1\}$, which avoids $\phi(0)=\mathbf 1$ for $k\ge1$ and contains every $\pm1$ vector with $w_1=1$ and exactly $k$ minus signs. On the face "all low bits $0$", a separator becomes an $\F_2$-polynomial in the $m$ high bits vanishing on the weight-$k$ layer and equal to $1$ at $0$. For $k=2^s$, $m\ge2k$, such a polynomial has degree $\ge k$ (Hegedűs, "Balancing sets of vectors"; recalled, not re-derived here — the symmetric separator $1+e_k$ shows degree $k$ suffices, and the subspace argument of §3 alone gives only $\ge s+1$). So $D(U)\ge2k$ (weighted) and $\Delta(p)=\Omega(p)$. Hence **any argument that only uses "the rows lie in a hyperplane" and "bits have degree $\le2$" cannot beat $E(h)=\Omega(h)$.** A superlinear proof must use that $W$ is the *image of a quadratic map*, as §4 does through translations.

**6.3 The cheap-radical route (Conjecture, with a Proved reduction).**
**Conjecture 6.3.** There is $f(p)=o(p)$ such that every family of $p=E(h)$ Clifford phases spanning $\delta_0$ has an admissible $e$ of cost $r(e)\le f(p)$ (§4).
*Reduction (Sketch; routine induction on Lemma 4.1).* $E(h)\ge2E(h-1-f(E(h)))$. With $f(p)\le p^{1-\epsilon}$ this gives $E(h)\ge c_\epsilon h^{1/(1-\epsilon)}$ (each doubling from $2^i$ to $2^{i+1}$ costs $\le1+2^{(i+1)(1-\epsilon)}$ dimensions, and the costs sum geometrically); with $f(p)=O(\log p)$ it gives $E(h)\ge2^{\Omega(\sqrt h)}$; with $f=O(1)$ it gives $2^{\Omega(h)}$, i.e. 39 Conj 6.5 up to the constant.
*Evidence.* All known minimal families (gadget tensors, their $\mathrm{GL}_h$ images, common-phase twists) have $\rho=1$; $\rho$ is invariant under $\mathrm{GL}_h$ and under multiplying the family by a common phase. The conjecture must be about minimal families: adding $h$ random phases to a gadget family keeps $\delta_0$ in the span but makes every $r(e)\approx p$.
*Why it is plausible, and the obstacle.* For generic forms $r(e)=p-1$ for all $e$, but generic families of size $\le h$ do not span $\delta_0$ (Warning). So the conjecture is a structure-vs-randomness statement: spanning $\delta_0$ should force a common near-radical direction. I could not derive it: Warning (Lemma 3.1) forces coincidences of *values*, while $r(e)$ needs coincidences of the *linear maps* $B_j e$; I found no bridge between the two.
*A partial-splitting variant fails (Sketch).* If only $j\in J$ satisfy $B_j(e,M)=0$, the space spanned by $r_j$ and $r_j\chi_j$ ($j\notin J$) is $T_e$-invariant, but its eigenvectors $r_j(1\pm c_j\chi_j)$ are half-supported phases, each costing two full phases on $K$. The count becomes $2E(\dim K)\le p+2(p-\lvert J\rvert)$, which is no better.

---

## Hand-back

**Target not reached.** No superlinear lower bound on $E(h)$ and no $O(h)$ construction. The unconditional lower bound improves from $h/3$ to $h/2$, and the doubling mechanism of the gadget is now a lemma, which isolates what a superlinear proof must supply.

**Main results.**
1. **Proved (Thm 4.2): $E(h)\ge h/2+1$** for all $h$, via **radical splitting (Lemma 4.1)**. If $e$ is isotropic for all differences $B_j=\beta_j-\beta_1$ and $r(e)=\mathrm{rank}\{B_je\}$, then $p\ge2E(h-1-r(e))$. Always $r(e)\le p-1$, which gives $E(h)\ge2E(h-E(h))$. The lemma is sharp on the gadget ($r=1$, equality). Small values: $E(7)\ge5$, $E(8)\ge6$, $E(9)\ge7$, $E(10)\ge8$. Iterated (Cor 4.3), it recovers the exact version of 39 Cor 3.3.
2. **Proved (Thm 2.2): $E(h)\ge4$ for $h\ge3$, so $E(3)=E(4)=4$ unconditionally.** 39 had this only for pm-independent families; 44 had $E(3)\ge3$.
3. **Proved (Thm 3.2, image size).** If $\delta_0\in V$, the phase vector takes $\ge2^{\lceil h/2\rceil}-1$ distinct values off $0$. This is sharp for the gadget. The proof is degree closure plus Reed–Muller duality.
4. **Proved (§1): dual formulation.** $E(h)$ is the $X$-free stabilizer rank of $\lvert+\rangle^{\otimes h}$: the least number of stabilizer states $i^Q\mathbf 1_{a+U}$ with nondegenerate form on $U$ (points included) whose span contains $\lvert+\rangle^{\otimes h}$. A rank-$r$ phase corresponds to a support of dimension $r$.
5. **Proved (§5): the $\F_2$ shadow is an exterior-algebra Waring problem.**
   - $m(h)$ is the least number of exponentials $(1+\lambda)\mathrm{Exp}(\omega)$ in $\Lambda(\F_2^h)$ summing to the volume form. $\mathrm{GL}_h$ acts.
   - Equivalently, it is the least number of translates $\det(X+\beta)$ summing to $1$ on $\mathrm{Sym}_h(\F_2)$ (Prop 5.3).
   - **Proved negative:** Reed–Muller duality gives only $m\ge4$, because principal minors do not contain $\mathrm{RM}(2)$ and $\mathrm{GL}$ adds nothing.
6. **Proved (§6.1): the real case is exactly** $s_2(\mathrm{OR}_h)$: the least number of $\F_2$-quadratic Boolean functions whose real span contains OR. This is a clean external formulation and a necessary test case (not a reduction).
7. **Sketch (§6.2): closure plus hyperplane arguments are capped at linear.** Layer hyperplanes have separation degree $\Omega(p)$ (Hegedűs, recalled). So a superlinear proof must use that the row set is the image of a quadratic map, e.g. through translations as in §4.

**Best exponent.** $E(h)\ge h/2+1$ (linear, constant $1/2$). The capture program needs $E(h)\ge h^{1+c}$ for 47.1($\epsilon<1$), so there is **no gain for the program's exponent**.

**Next step.**
1. **Conjecture 6.3 (cheap radical):** every minimal family spanning $\delta_0$ has an admissible $e$ with $r(e)\le f(p)$.
   - $f=p^{1-\epsilon}$ would give $E(h)\ge c\,h^{1/(1-\epsilon)}$, which is superlinear, enough for 47.1 with some $\epsilon<1$.
   - $f=O(\log p)$ would give $2^{\Omega(\sqrt h)}$.
   - $f=O(1)$ would give 39 Conj 6.5 up to the constant.
   - This is the single structural statement to attack. It needs a bridge from Warning-type coincidences of *values* to coincidences of the *linear maps* $B_je$.
2. **Numerics (cheap, for a computing agent):** for every minimal spanning family found at $h=5,6$ (route 27's search), compute $\rho=\min_er(e)$. If $\rho\le2$ always, Conj 6.3 is well supported; a minimal family with $\rho\approx p$ refutes it.
   - Also compute $E(5)$ exactly. The proved range is $4\le E(5)\le8$.
3. **Referee:** Thm 2.2 (the circle-intersection step and the bit argument), Lemma 4.1 (the eigen-splitting, and that $c_j=\pm1$), Thm 3.2 (the RM dual-distance step), and Prop 5.3.

**Needs from other routes.** A search for minimal spanning families at $h\le7$ with their $\rho$ values, and whether any has $p<2^{\lceil h/2\rceil}$. A single family with $p=O(h)$ at moderate $h$ would show that the exact sub-problem cannot certify 47.1.
