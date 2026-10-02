# Route 39: the weak single-flat Nikolskii inequality (04 Conj 3.2, weak form)

**Status (2026-09-27): DONE; see Hand-back.** The weak form is **not** proved in general. Main new results:
- **Proved, bootstrapping (Thm 2.3):** a *constant* point-capture bound at one polylogarithmic scale self-improves to exponential decay, $c_V\le\tfrac12 2^{-d/h_0}$. That decay already suffices for the layer (Cor 2.4: polylog amplification). So the layer's whole need reduces to **Conjecture 2.5 (constant-capture base):** $N$ Clifford phases on a flat of dimension $h_0=\mathrm{polylog}(N)$ never capture more than $1-1/\mathrm{polylog}(N)$ of a point.
- **Proved, class theorems (§3–4):** coset rank-ball bound, low affine form-span ($c_V\le N2^{-\lfloor d/(t+1)\rfloor}$), cluster Gershgorin with character expansion, and a window corollary.
- **Proved, 2-adic structure (§6):** the leading 2-adic digits of a Clifford phase's multilinear coefficients are its principal minors mod 2, and "principal minors" is a group homomorphism into the units of the subset-convolution algebra. This gives an $\F_2$ reformulation of exact containment.

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**.

Notation. A *Clifford phase* on a $d$-flat $A\cong\F_2^d$ is $\omega=e^{i\theta}i^{Q}$ with $Q:\F_2^d\to\Z_4$ quadratic. $V=\mathrm{span}(\omega_1,\dots,\omega_N)\subseteq\mathbb C^{A}$, and $c_V(x)=\lVert P_V\delta_x\rVert^2=\sup_{0\ne v\in V}\lvert v(x)\rvert^2/\lVert v\rVert^2$, with the counting norm $\lVert v\rVert^2=\sum_y\lvert v(y)\rvert^2$. For a Clifford phase $\omega$, $D_h\omega(y)=\omega(y+h)\overline{\omega(y)}=c_h(-1)^{\beta_\omega(h,y)}$, where $\beta_\omega$ is a symmetric $\F_2$-bilinear form: diagonal $a_s\bmod2$ from $i^{a_sy_s}$, off-diagonal from $(-1)^{y_sy_t}$ (06 §2). $\beta_{\omega\omega'}=\beta_\omega+\beta_{\omega'}$. The **rank distance** is $\mathrm{rd}(\omega,\omega')=\mathrm{rk}(\beta_\omega-\beta_{\omega'})$, a pseudometric that vanishes iff $\omega'/\omega$ is a constant times a $\pm1$ character. $\Gamma_N(h)$ is the supremum of $c_V(x)$ over all families of $\le N$ Clifford phases on an $h$-flat and all points $x$.

**Standing facts (Proved; 06 §2).**
- A Clifford phase $r$ on $\F_2^m$ with $\mathrm{rk}\,\beta_r=\rho$ has $\lvert\mathbb E_yr(y)\chi(y)\rvert\in\{0,2^{-\rho/2}\}$ for every $\pm1$ character $\chi$.
- By Parseval, its Fourier support has exactly $2^\rho$ elements. So $r$ is a combination of $2^\rho$ characters.

---

## 0. Summary of the logic

1. **The weak form is trivial for $N\ge2^{\epsilon d/a}$** ($N^a2^{-\epsilon d}\ge1$). So only $d/6\le N\le2^{\eta d}$ is open; below $d/6$, Warning gives $2^{3N-d}$.
2. **For the layer, even less is needed.** Any bound $\gamma(d)$ with $\gamma(d)D(d)^2<1$ for $d\ge\mathrm{polylog}(N)$ gives polylog amplification (04 Lemma 4.1). By §2 this follows from a constant bound at one polylog scale.
3. **What I can prove on all families:** only reformulations (§1) and the bootstrapping reduction (§2).
4. **What I can prove on classes:** §3–4 (single rank-ball, low form-span, rank-separated clusters) and §7 (the test cases in those classes).
5. **The residual:** families dense at every rank scale, i.e. rank-metric neighbourhoods growing like $2^{r/2}$ or faster at all scales $r\le(1-\epsilon)d$ ("fractal Kerdock"). This is the round-21 CCP core again, now in its weakest possible form (Conj 2.5).

---

## 1. Exact reformulations (all Proved)

**Lemma 1.1 (dual quadrature form).** For every subspace $V\subseteq\mathbb C^A$ and $x\in A$,
$$c_V(x)=\min\Big\{\lVert a\rVert^2:\ a\in\mathbb C^A,\ \langle a,v\rangle=v(x)\ \forall v\in V\Big\}.$$
So an upper bound $c_V(x)\le\gamma$ is exactly a **quadrature rule** $a$ that reproduces evaluation at $x$ on $V$ and has $\lVert a\rVert^2\le\gamma$. Examples:
- Warning (04 Lemma 3.1): $a=\mathbf 1_Z/\lvert Z\rvert$ on the fibre $Z\ni x$ of the joint value map.
- Characters: $a=P_V\delta_x$, spread over the whole flat.

*Proof.* The feasible set is $\delta_x+V^\perp$ (conjugation conventions aside). Its minimum-norm element is $P_V\delta_x$, of norm$^2$ $c_V(x)$. $\square$

In matrix form, $c_V(x)=\phi(x)^*(\sum_y\phi(y)\phi(y)^*)^{+}\phi(x)$ with $\phi(y)=(\omega_j(y))_j$. This is the **leverage score** of row $x$ in the $2^d\times N$ design $\Phi=(\omega_j(y))$. So the weak form says: *no row of a Clifford design has leverage above $N^a2^{-\epsilon d}$*.

**Lemma 1.2 (restriction monotonicity).** For every set $S\ni x$,
$$c_V(x)\le c_{V\vert_S}(x):=\sup_{v\in V}\frac{\lvert v(x)\rvert^2}{\sum_{y\in S}\lvert v(y)\rvert^2}.$$
If $S$ is a subflat, $V\vert_S$ is spanned by $\le N$ Clifford phases on $S$ (06 §1, intrinsic coordinates).
*Proof.* Shrinking the denominator increases the ratio. If $v\vert_S=0$ then $v(x)=0$. $\square$

**Lemma 1.3 (unimodular invariance).** For every $g:A\to\mathbb C$ with $\lvert g\rvert\equiv1$, $c_{gV}=c_V$. *Proof.* Multiplication by $g$ is unitary and diagonal. $\square$

**Lemma 1.4 (Christoffel sum and partition inequality).**
1. $\sum_{x\in A}c_V(x)=\dim V\le N$. So $\#\{x:c_V(x)\ge\gamma\}\le N/\gamma$: the weak form concerns only exceptional points.
2. For every partition $A=\bigsqcup_iS_i$ and every $x$ (not necessarily in $S_i$), put $e_i(x)=\sup_{v\in V}\lvert v(x)\rvert^2/\lVert\mathbf 1_{S_i}v\rVert^2$ (the extrapolation constant from $S_i$ to $x$; it is $+\infty$ if some $v$ vanishes on $S_i$ but not at $x$). Then
$$c_V(x)^{-1}\ \ge\ \sum_ie_i(x)^{-1}.$$

*Proof.*
1. $c_V(x)=\sum_k\lvert e_k(x)\rvert^2$ for an orthonormal basis $(e_k)$ of $V$.
2. $\lVert v\rVert^2=\sum_i\lVert\mathbf 1_{S_i}v\rVert^2\ge\lvert v(x)\rvert^2\sum_ie_i^{-1}$. $\square$

**Remark 1.5 (Fourier side).**
- $\widehat{c_V}(b):=\sum_xc_V(x)(-1)^{b\cdot x}=\mathrm{tr}(P_VZ^b)$, so $c_V(x)\le2^{-d}\sum_b\lvert\mathrm{tr}(P_VZ^b)\rvert$.
- $c_V(y)=P_V(y,y)$ lies in $\mathrm{span}\{\bar\omega_l\omega_j\}$, a span of $N^2$ Clifford phases, and $c_V\ge0$ with $\lVert c_V\rVert_1\le N$. So an $L^\infty/L^1$ Nikolskii bound $K(M)$ for nonnegative functions in spans of $M$ phases gives $c_V\le N\,K(N^2)$.
- Conversely $L^\infty/L^2$ with constant $\gamma$ gives $L^\infty/L^1$ with constant $\gamma$ (from $\lVert f\rVert_2^2\le\lVert f\rVert_\infty\lVert f\rVert_1$). So the two problems are equivalent up to $N\mapsto N^2$ and a factor $N$. I did not find an independent handle on the $L^1$ form.

---

## 2. Local-to-global squaring and bootstrapping (Proved)

**Lemma 2.1 (averaged local quadrature).** Let $\mu$ be a probability distribution on sets $S\ni x$. Put $\gamma_S=c_{V\vert_S}(x)$ and $p=\max_{y\ne x}\Pr_\mu[y\in S]$. Then
$$c_V(x)\ \le\ \big(\mathbb E_\mu\gamma_S\big)^2+p\,\mathbb E_\mu\big(\gamma_S-\gamma_S^2\big)\ \le\ \big(\mathbb E_\mu\gamma_S\big)^2+p\,\mathbb E_\mu\gamma_S .$$
*Proof.*
- Let $a_S=P_{V\vert_S}\delta_x\in\ell^2(S)$, extended by $0$. For $v\in V$, $\langle a_S,v\rangle=\langle\delta_x,P_{V\vert_S}(v\vert_S)\rangle=v(x)$. Also $a_S(x)=\lVert a_S\rVert^2=\gamma_S$.
- Put $a=\mathbb E_\mu a_S$. It still reproduces evaluation at $x$ (the constraint is linear), so $c_V(x)\le\lVert a\rVert^2$ by Lemma 1.1.
- $\lvert a(x)\rvert^2=(\mathbb E\gamma_S)^2$.
- For $y\ne x$, Cauchy–Schwarz gives $\lvert a(y)\rvert^2=\lvert\mathbb E[\mathbf 1_{y\in S}a_S(y)]\rvert^2\le\Pr[y\in S]\,\mathbb E\lvert a_S(y)\rvert^2$.
- Sum over $y\ne x$: at most $p\,\mathbb E(\lVert a_S\rVert^2-\lvert a_S(x)\rvert^2)=p\,\mathbb E(\gamma_S-\gamma_S^2)$. $\square$

The local bound enters **squared**. The loss is only the spreading term $p\,\mathbb E\gamma_S$, which is $\approx2^{h-d}\gamma$ for random $h$-flats.

**Lemma 2.2 (doubling).** $\Gamma_N$ is non-increasing in the dimension, and for $1\le h\le d$
$$\Gamma_N(d)\ \le\ \Gamma_N(h)^2+2^{h-d}\,\Gamma_N(h).$$
*Proof.*
- Monotonicity: Lemma 1.2 with $S$ any $h$-subflat through $x$.
- Doubling: Lemma 2.1 with $S=x+K$, $K$ a uniformly random $h$-dimensional linear subspace. Then $\Pr[y\in S]=(2^h-1)/(2^d-1)\le2^{h-d}$ for $y\ne x$.
- $V\vert_S$ is spanned by $\le N$ Clifford phases on an $h$-flat, so $\gamma_S\le\Gamma_N(h)$. $\square$

**Theorem 2.3 (bootstrapping).**
1. If $\Gamma_N(h_0)\le\tfrac18$ for some $h_0\ge3$, then $\Gamma_N(d)\le\tfrac12\,2^{-d/h_0}$ for every $d\ge h_0$.
2. (Base $1-\eta$.) If $\Gamma_N(h_0)\le1-\eta$ with $0<\eta\le\tfrac12$, $h_0\ge5$ and $2^{-h_0}\le\eta/4$, then $\Gamma_N(h_1)\le\tfrac18$ for some $h_1\le16\,h_0\,(2\eta)^{-3.11}$. Hence $\Gamma_N(d)\le\tfrac12 2^{-d/h_1}$ for $d\ge h_1$.

*Proof of 1.* Let $\theta_k=\Gamma_N(2^kh_0)$. Claim: $\theta_k\le\tfrac12\,4^{-2^k}$.
- $k=0$: this is the hypothesis $\tfrac18$.
- Step: Lemma 2.2 with $h=2^kh_0$ gives $\theta_{k+1}\le\theta_k\big(\theta_k+2^{-2^kh_0}\big)\le\tfrac12 4^{-2^k}\big(\tfrac12 4^{-2^k}+2^{-2^kh_0}\big)$.
- The last factor is $\le4^{-2^k}$ iff $2^{-2^kh_0}\le2^{-2^{k+1}-1}$, i.e. $2^kh_0\ge2^{k+1}+1$. This holds for $h_0\ge3$.
- For general $d$: take $2^kh_0\le d<2^{k+1}h_0$. Then $\Gamma_N(d)\le\theta_k\le\tfrac12 2^{-2^{k+1}}\le\tfrac12 2^{-d/h_0}$.

*Proof of 2.* Write $\theta_k=1-\eta_k$ and $\epsilon_k=2^{-2^kh_0}\le2^{-h_0}\le\eta/4$.
- While $\eta_k\le\tfrac12$ (and inductively $\eta_k\ge\eta$): $\theta_{k+1}\le\theta_k^2+\epsilon_k\le1-2\eta_k+\eta_k^2+\eta_k/4\le1-\tfrac54\eta_k$, using $\eta_k^2\le\eta_k/2$.
- So $\theta_K\le\tfrac12$ for some $K\le\lceil\log_{5/4}(1/(2\eta))\rceil$.
- Then $\theta_{K+1}\le\tfrac14+2^{-5}$ and $\theta_{K+2}\le(9/32)^2+2^{-5}<\tfrac18$.
- $h_1=2^{K+2}h_0$ and $2^K\le2(2\eta)^{-\log_{5/4}2}$ with $\log_{5/4}2<3.11$. Then apply 1. $\square$

**Corollary 2.4 (what the layer gets from a base bound).** Suppose $\Gamma_N(h_0)\le\tfrac18$ with $h_0=h_0(N)\ge3$. Let $T\ge h_0$ be least with $t\ge2kh_0\log_2(t+1)$ for all $t\ge T$; then $T=O(kh_0\log(kh_0))$.
1. Every cluster of $N$ stabilizer states on one $d$-flat has $\binom nk\,\mathrm{cap}(V;D^n_k)\le(T+1)^k$.
2. A single-hull cluster of $N$ states on subflats of codimension $\le c$ (33 Prop 5.3 setting) has $\binom nk\,\mathrm{cap}\le(T'+1)^k$, where $T'$ is computed with $h_0(N2^c)$.

*Proof.*
1. By 04 Lemma 4.1, $\binom nk\mathrm{cap}\le\min(D(d),\gamma D(d)^2)$ with $\gamma=\sup_xc_V(x)$ and $D(d)\le(d+1)^k$.
   - If $d\le T$, use $D(d)\le(T+1)^k$.
   - If $d>T$, Thm 2.3 gives $\gamma D(d)^2\le\tfrac12 2^{-d/h_0}(d+1)^{2k}<1$, because $d/h_0\ge2k\log_2(d+1)$.
2. $\mathbf 1_{B_j}$ is a combination of $2^{c_j}$ characters, so $V$ lies in the span of $\le N2^c$ Clifford phases on the hull (33 Prop 5.3). Point capture is monotone in $V$. $\square$

So **$h_0=\mathrm{polylog}(N)$ gives polylog amplification**, $O_k((h_0\log h_0)^k)$ layer points per cluster. With 33 Prop 5.3 and Thm 5.4 this closes every (C1\*) configuration listed in 33 (up to the cell-count clause of 33 Conj 6.1), in the same way 04 Conj 3.2 would.

**Conjecture 2.5 (constant-capture base).** There is $C$ such that for all $N\ge2$: **$N$ Clifford phases on a flat of dimension $h\ge C\log^C(N+1)$ capture at most $\tfrac18$ of any point**, i.e. $\Gamma_N(h)\le\tfrac18$. By Thm 2.3(2), "$\le1-1/(C\log^CN)$" is an equivalent hypothesis up to changing $C$.

*Status of Conj 2.5 relative to the others.*
- **Proved:** Conj 2.5 is equivalent to the super-weak form $\Gamma_N(d)\le2^{-d/\mathrm{polylog}N}$. One direction is Thm 2.3; the other takes $d=3h_0$.
- **Proved:** Conj 2.5 is implied by the weak form (take $h_0=(a\log_2N+3)/\epsilon$) and by 04 Conj 3.2.
- **Proved:** Conj 2.5 needs $h_0(N)\ge2\log_2N$, because the tensored $\delta_0$ gadget gives $N=2^{h/2}$ with $c=1$. So "polylog" cannot be improved below $\Theta(\log N)$.
- **Dual form.** Conj 2.5 says $\lVert P_{V^\perp}\delta_x\rVert^2\ge\tfrac78$: a codimension-$N$ subspace of Clifford-orthogonal functions still sees $x$ almost fully. In the Hadamard frame (03 Prop 7.1): $N$ nondegenerate stabilizer states inside $\F_2^{h}$ cannot capture $\tfrac18$ of $\ket+^{\otimes h}$ unless $h=O(\mathrm{polylog}N)$. This is a **constant-fidelity, restricted-class robust rank lower bound $2^{h^{\Omega(1)}}$ for $\ket+^{\otimes h}$**.
- **Unconditional content.** Warning gives the base with $h_0=3N+3$. That reproduces only Warning-strength decay, so there is no unconditional gain here. The theorem is a reduction.

**Remark 2.6 (why this matters).** Thm 2.3 removes the multi-scale problem from the single-flat question entirely. Any proof strategy that works at *one* scale $h_0=\mathrm{polylog}(N)$ with *constant* loss is enough. It need not keep constants uniform across scales, and it need not produce any rate. In particular, a compactness-type or combinatorial argument that "N Clifford phases on $\gg\log N$ dimensions cannot contain a near-spike" suffices. The spreading term costs nothing, because random flats through $x$ overlap only at $x$ to first order.

---

## 3. Coset rank-ball bounds (Proved)

**Lemma 3.1 (coset rank-ball).** Let $K\le\vec A$ be a linear subspace of dimension $\kappa$, $E=x+K$, and $\Phi$ any symmetric $\F_2$-form on $K$. Then
$$c_V(x)\ \le\ 2^{-\kappa}\Big\lvert\bigcup_j\mathrm{supp}\,\widehat{\big(\bar g\,\omega_j\big)\vert_E}\Big\rvert\ \le\ 2^{-\kappa}\sum_{j=1}^N2^{\,\mathrm{rk}\left((\beta_j-\Phi)\vert_{K}\right)},$$
where $g$ is any Clifford phase on $E$ with form $\Phi$. Such a $g$ exists: $\prod_si^{\Phi_{ss}y_s}\prod_{s<t}(-1)^{\Phi_{st}y_sy_t}$ in coordinates of $K$.
*Proof.*
- Lemma 1.2 restricts to $E$, and Lemma 1.3 multiplies by $\bar g$.
- $\bar g\omega_j\vert_E$ is a Clifford phase on $E$ whose form is $(\beta_j-\Phi)\vert_K$: for $h\in K$, $D_h$ of the restriction is the restriction of $D_h$. So its Fourier support on $E\cong\F_2^\kappa$ has $2^{\mathrm{rk}}$ elements (standing facts).
- Hence $\bar gV\vert_E$ lies in the span of the union $F$ of these supports, a set of characters of $E$.
- The span of $\lvert F\rvert$ characters has point capture exactly $\lvert F\rvert2^{-\kappa}$ (orthogonal basis, each character has $\lvert\chi(x)\rvert^2/\lVert\chi\rVert^2=2^{-\kappa}$). $\square$

(This is also the translation-invariant relaxation. Adding all $K$-translates, possibly twisted by $Z^{\phi(h)}$, gives a $K$-invariant space $V_K\supseteq V$, and $c_{V_K}(x)=\lvert K\rvert^{-1}\mathrm{tr}(\mathbf 1_EP_{V_K})\le\dim(\mathbf 1_EV_K)/\lvert K\rvert$. I found this first; Lemma 3.1 is the cleaner equivalent.)

**Corollary 3.2 (single rank-ball).** If some Clifford phase $\omega_0$ has $\mathrm{rd}(\omega_j,\omega_0)\le\rho$ for all $j$, then $c_V\le N2^{\rho-d}$.
- In particular, a family of **rank-diameter $\le(1-\epsilon)d$** satisfies the weak form with $a=1$: $c_V\le N2^{-\epsilon d}$.
- Equality holds for $N$ characters ($\rho=0$).

**Corollary 3.3 (low affine form-span).** Let $t=\dim\mathrm{span}_{\F_2}\{\beta_j-\beta_1:j\le N\}$. Then
$$c_V(x)\ \le\ N\,2^{-\lfloor d/(t+1)\rfloor}.$$
More generally, $c_V\le N2^{-\kappa^*}$, where $\kappa^*$ is the largest dimension of a subspace totally isotropic for every $\beta_j-\beta_1$.
*Proof.* Build $K=\langle k_1,\dots,k_\kappa\rangle$ greedily, totally isotropic for a basis $\delta_1,\dots,\delta_t$ of the difference span.
- At step $i$, the conditions $\delta_s(k_{i'},k_i)=0$ ($i'<i$) and $\delta_s(k_i,k_i)=0$ are $ti$ **linear** conditions. The diagonal map $k\mapsto\delta(k,k)=\sum_a\delta_{aa}k_a$ is linear over $\F_2$ because the cross terms cancel.
- Their solution space $L_i$ contains $K_{i-1}$ and has dimension $\ge d-ti$. So $L_i\supsetneq K_{i-1}$ whenever $d\ge(t+1)i$.
- Then take $\Phi=\beta_1\vert_K$ in Lemma 3.1: every rank is $0$. $\square$

*Scope.*
- The linear parts ($\pm1$ characters and $\Z_4$ characters with even coefficients) are **completely free**. Only the quadratic parts are counted.
- Compare Warning ($2^{3N-d}$, paying for linear parts too) and the group bound ($\lvert\Gamma\rvert^22^{-d}$, where $\lvert\Gamma\rvert$ includes every linear part).
- For $t=O(1)$ the bound is polynomial in $N$ at rate $\epsilon=1/(t+1)$. For example: $N$ arbitrary characters times $\{1,\omega\}$ for one fixed $\omega$ gives $c\le N2^{-\lfloor d/2\rfloor}$.

**Corollary 3.4 (subflat pieces are free up to $2^c$).** Let the states be $\omega_j\mathbf 1_{B_j}$ with $B_j$ of codimension $c_j$ in the flat. Then Lemma 3.1 and Cors 3.2–3.3 hold with $N$ replaced by $\sum_j2^{c_j}$, and with the same forms $\beta_j$.
*Proof.* On $E$, $\mathbf 1_{B_j}\vert_E$ is the indicator of a subflat of codimension $\le c_j$ (or empty), a combination of $\le2^{c_j}$ characters. So the Fourier support of $\bar g\omega_j\mathbf 1_{B_j}\vert_E$ has size $\le2^{\mathrm{rk}+c_j}$. $\square$

In particular the **support geometry of a hub cell** (dependent triples, Johnson windows) enters only through $\sum2^{c_j}$. It never enters through the forms (§7).

---

## 4. Cluster Gershgorin with character expansion (Proved)

**Theorem 4.1 (rank clusters).** Partition the family into clusters $C_\alpha$ with $n_\alpha=\lvert C_\alpha\rvert$, centres $\omega_\alpha$ (any Clifford phases) and radii $\rho_\alpha\ge\max_{j\in C_\alpha}\mathrm{rd}(\omega_j,\omega_\alpha)$. Let $r_{\alpha\beta}=\mathrm{rd}(\omega_\alpha,\omega_\beta)$. If
$$\sum_{\alpha\ne\beta}n_\alpha n_\beta\,2^{\rho_\alpha+\rho_\beta-r_{\alpha\beta}}\ \le\ \tfrac14,\qquad\text{then}\qquad c_V(x)\ \le\ 2\cdot2^{-d}\sum_\alpha n_\alpha2^{\rho_\alpha}.$$
*Proof.*
- Each $\bar\omega_\alpha\omega_j$ ($j\in C_\alpha$) has Fourier support $\le2^{\rho_\alpha}$. So $V\subseteq W=\sum_\alpha\omega_\alpha\,\mathrm{span}(F_\alpha)$ with $\lvert F_\alpha\rvert\le n_\alpha2^{\rho_\alpha}$.
- The vectors $e_{\alpha\chi}=2^{-d/2}\omega_\alpha\chi$ ($\chi\in F_\alpha$) are orthonormal within each $\alpha$.
- Across clusters, $\lvert\langle e_{\alpha\chi},e_{\beta\chi'}\rangle\rvert=\lvert\mathbb E\bar\omega_\alpha\omega_\beta\chi\chi'\rvert\le2^{-r_{\alpha\beta}/2}$.
- So the Gram is $I+E$ with $\lVert E\rVert\le\lVert E\rVert_F\le(\sum_{\alpha\ne\beta}\lvert F_\alpha\rvert\lvert F_\beta\rvert2^{-r_{\alpha\beta}})^{1/2}\le\tfrac12$.
- With $b=(e_{\alpha\chi}(x))$, $\lvert b\rvert^2=2^{-d}$ entrywise, $c_W(x)=b^*(I+E)^{-1}b\le2\lVert b\rVert^2$. Finally $c_V\le c_W$. $\square$

The Frobenius form lets clusters of different radii coexist. A singleton ($\rho=0$) needs distance only $\rho_\beta+O(\log N)$ from a cluster of radius $\rho_\beta$, not $2\rho_\beta$.

**Corollary 4.2 (window criterion).** Suppose that for some $\rho\le(1-\epsilon)d$ no pairwise rank distance of the family lies in $(\rho,\ \min(d,\,2\rho+2\log_2N+2)]$. Then $c_V\le2N2^{-\epsilon d}$.
*Proof.*
- If the window reaches $d$, the rank-diameter is $\le\rho$: use Cor 3.2.
- Otherwise "$\mathrm{rd}\le\rho$" is an equivalence relation: $\mathrm{rd}(a,c)\le2\rho$, and the gap forces $\le\rho$.
- Clusters then have radius $\le\rho$ about any member, and different clusters are at distance $>2\rho+2\log_2N+2$. So the sum in Thm 4.1 is $\le N^22^{2\rho}2^{-2\rho-2\log_2N-2}=\tfrac14$. $\square$

**The residual after §3–4 (Proved description).** A family escapes Cors 3.2, 3.3 and 4.2 only if all of the following hold:
1. $N\ge d/6$ and $N\le2^{\eta d}$.
2. Its quadratic parts span $\ge1/\epsilon-1$ dimensions.
3. Its rank distances meet every window $(\rho,2\rho+2\log_2N+2]$ with $\rho\le(1-\epsilon)d$.

Since $\log_2N\le\eta d$, blocking needs only about $\log_2(1/\eta)$ distinct distance scales. So the residual is not small. Its dangerous members are those where *every* choice of clustering has a pair of clusters at distance below $\rho_\alpha+\rho_\beta+2\log N$. That means rank-metric balls grow like $2^{r/2}$ or faster at every scale (Kerdock growth at all scales). Linear-growth families (paths, creeping chains in the rank metric) are harmless: see Remark 5.3.

---

## 5. The suggested routes: what they give

**5.1 Gram / $\lambda_{\min}$ route (idea (1) of the brief). Proved as an inequality; Refuted as a general method for fixed spanning sets.**
- For linearly independent phases, $c_V(x)=b^*G^{-1}b\le\lVert b\rVert^2/\lambda_{\min}(G)=N2^{-d}/\lambda_{\min}(G)$ (normalised $s_j=2^{-d/2}\omega_j$). So $\lambda_{\min}\ge N^{1-a}2^{-(1-\epsilon)d}$ would suffice.
- But $c_V$ depends only on $V$, while $\lambda_{\min}$ depends on the spanning set. For $N>\dim V$ it is $0$. Route 13 (REPORT, "new observation") reports families of $\mu$ full-support phases on one flat, obtained by $H^{\otimes d}$ from route 40's plane chain with a nondegenerate phase, whose $\lambda_{\min}$ is exponentially small in $\mu$. They live on $O(\mu)$-dimensional supports in the Hadamard frame, so their capture is linear (03 Prop 7.1: capture $\le2^{-d}\lvert\bigcup B_j\rvert$). I did not re-derive their $\lambda_{\min}$.
- "Straightening" (choose the best-conditioned phase basis of $V$) is not refuted. But by Lemma 1.1 any such argument must control a leverage score, which is the problem itself.
- **Useful special case (Proved; standard):** Gershgorin with rank-dependent weights. If $\sum_{l\ne j}2^{-\mathrm{rd}(\omega_j,\omega_l)/2}\le\tfrac12$ for every $j$, counting only pairs with nonzero overlap, then $c_V\le2N2^{-d}$. This is 03 Prop 7.2(1) with variable radii.

**5.2 Iterated Warning fibres (idea (2)). Refuted as a route (Proved).**
- Restricting to the fibre $Z$ of a subfamily $J$ ($\lvert Z\rvert\ge2^{d-3\lvert J\rvert}$) and then applying Warning to the rest *on $Z$* gives exactly the common zero set of all $3N$ degree units. That is Warning on the whole family.
- $Z$ is not a flat, so no other tool applies on it.
- Hybrid "restrict to a flat on which the low-rank phases are constant, then Warning" pays $\mathrm{rk}+1\ge1$ per low-rank phase against Warning's $3$. It is never better by more than a factor $3$ in the exponent.

**Remark 5.3 (paths and creeping chains in the rank metric are harmless; Proved).** Take $\omega_j=i^{y_1+\dots+y_j}$ ($j\le d$), a geodesic path with $\mathrm{rd}(\omega_j,\omega_l)=\lvert j-l\rvert$.
- For $N=d$ it meets every window of Cor 4.2 with $\rho<d-1$, and its rank-diameter is $d-1$. So §3–4 do not apply.
- Its normalised Gram is $G_{jl}=\mathbb E\,i^{y_{j+1}+\dots+y_l}=((1+i)/2)^{l-j}$ for $j<l$. That is exactly Markov (KMS) with ratio of modulus $2^{-1/2}$.
- So by 28 Lemma 1.4, $\lambda_{\min}\ge(1-2^{-1/2})/(1+2^{-1/2})>0.17$ and $c_V\le6N2^{-d}$.
- In general, a family whose rank-metric balls grow sub-exponentially with rate $<2^{r/2}$ passes the weighted Gershgorin of 5.1 after removing the first $O(1)$ scales. Such families are harmless; only $\ge2^{r/2}$ growth at every scale is dangerous.

**5.4 Multi-scale Friedrichs merging (Sketch, negative).**
- Merging clusters costs a factor $2$ per level, and there are only $O(\log(1/\eta))$ levels. So the *compounding* is affordable for the weak form, unlike round 21 where constants had to be $O(1)$.
- The obstruction is instead the **cosine** between cluster spans. The only bound I have is $\cos(W_\alpha,W_\beta)\le2^{-r/2}(\lvert F_\alpha\rvert\lvert F_\beta\rvert)^{1/2}$ (Schur test on the Clifford unitary "multiply by $\bar\omega_\alpha\omega_\beta$" in the character basis). It needs $r>\rho_\alpha+\rho_\beta+O(\log N)$.
- When the Fourier supports of the two clusters are aligned with the support of $\widehat{\bar\omega_\alpha\omega_\beta}$, the two spans genuinely share directions. So this loss is real for the character-expanded spaces $W_\alpha$. Any improvement must use $V_\alpha$ (dimension $n_\alpha$), not $W_\alpha$ (dimension $n_\alpha2^{\rho_\alpha}$).

**5.5 Why the bootstrapping gives nothing unconditional (Sketch).**
- Thm 2.3 needs a base bound valid for *all* restrictions to subflats.
- Of the proved classes, only groups, Warning and low form-span (Cor 3.3) are closed under restriction, and these are already scale-free.
- Gershgorin-type classes (post-R5, rank-separated clusters) are **not** closed: restriction to an $h$-flat caps all relative ranks at $h$ and can merge clusters.

---

## 6. A 2-adic handle on exact containment

This section is about **exact** containment $\delta_x\in V$, the $\gamma=1$ endpoint of Conj 2.5. It gives an $\F_2$ shadow of the problem. Translate so that $x=0$, and normalise each phase to $\omega=i^{Q}$ with $Q(y)=Q(0)+\sum_sa_sy_s+2\sum_{s<t}b_{st}y_sy_t\bmod4$. (Every Clifford phase has this form up to a constant, which goes into the coefficient.) Then $\beta_{ss}=a_s\bmod2$ and $\beta_{st}=b_{st}$. Write $\omega(y)=\sum_S\omega_Sy^S$ for the multilinear expansion on $\{0,1\}^h$, with $\omega_S\in\Z[i]$. Let $\pi=1+i$ and $v=v_\pi$.

**Lemma 6.1 (leading 2-adic digits are principal minors; Proved).** $v(\omega_S)\ge\lvert S\rvert$, and
$$\pi^{-\lvert S\rvert}\omega_S\ \equiv\ \det\big(\beta\vert_{S\times S}\big)\pmod\pi\qquad(\det\text{ over }\F_2,\ \det\text{ of the empty matrix}=1).$$
*Proof.*
- On $\{0,1\}^h$: $\omega=i^{Q(0)}\prod_s\big(1+(i^{a_s}-1)y_s\big)\prod_{s<t}\big(1+((-1)^{b_{st}}-1)y_sy_t\big)$.
- Expand. A term picks loops $L$ and edges $E$, has coefficient $\prod_{L}(i^{a_s}-1)\prod_E(-2)$ and monomial $y^{L\cup V(E)}$ (using $y_s^2=y_s$).
- Valuations: $v(i^a-1)=1$ for $a$ odd, $2$ for $a=2$, $\infty$ for $a=0$; $v(-2)=2$. So the valuation is $\ge\lvert L\rvert+2\lvert E\rvert\ge\lvert L\cup V(E)\rvert$.
- Equality holds iff loops and edges are pairwise vertex-disjoint, every loop has $a_s$ odd, and every edge has $b_{st}=1$. That is, a monomer–dimer cover of $S$ in the graph of $\beta$ with loops at $\beta_{ss}=1$.
- Each such term is $\pi^{\lvert S\rvert}$ times a unit, and units are $\equiv1\pmod\pi$. So $\pi^{-\lvert S\rvert}\omega_S\equiv\#\{\text{covers of }S\}\pmod\pi$.
- Over $\F_2$, $\det=\mathrm{per}$. Permutations with a cycle of length $\ge3$ cancel in pairs (reverse the cycle through the least such vertex; $\beta$ is symmetric). The survivors are the involutions, i.e. the monomer–dimer covers. $\square$

**Lemma 6.2 (principal minors form a homomorphism; Proved).** Let $\mathcal A_h=\F_2[z_1,\dots,z_h]/(z_1^2,\dots,z_h^2)$, i.e. $\F_2^{2^{[h]}}$ with subset convolution, and $\mathrm{pm}(\beta)=\sum_S\det(\beta_S)z^S$. Then:
1. $\mathrm{pm}(\beta+\beta')=\mathrm{pm}(\beta)\,\mathrm{pm}(\beta')$.
2. $\mathrm{pm}$ is injective.
3. Its image $\Gamma_h\cong(\mathrm{Sym}_h(\F_2),+)$ is the group generated by the $1+z_s$ and the $1+z_sz_t$.

*Proof.*
1. $\det(\beta_S)$ is the sum over monomer–dimer covers of $S$ of the product of the part weights (Lemma 6.1). For $\beta+\beta'$ each part weight is a sum; colour each part $\beta$ or $\beta'$. The $\beta$-parts cover some $X\subseteq S$ and the $\beta'$-parts cover $S\setminus X$. So $\det((\beta+\beta')_S)=\sum_{X\subseteq S}\det(\beta_X)\det(\beta'_{S\setminus X})$.
2. $\det\beta_{\{s\}}=\beta_{ss}$ and $\det\beta_{\{s,t\}}=\beta_{ss}\beta_{tt}+\beta_{st}$.
3. $\mathrm{pm}(E_{ss})=1+z_s$ and $\mathrm{pm}(E_{st}+E_{ts})=1+z_sz_t$. $\square$

**Corollary 6.3 (exact containment gives an $\F_2$ identity; Proved).** Suppose $\delta_0\in\mathrm{span}(\omega_1,\dots,\omega_N)$ on $\F_2^h$, and $\mathrm{pm}(\beta_1),\dots,\mathrm{pm}(\beta_N)$ are $\F_2$-linearly independent. Then some $J\subseteq[N]$ has
$$\sum_{j\in J}\mathrm{pm}(\beta_j)=z_1z_2\cdots z_h\quad\text{in }\mathcal A_h .$$
*Proof.*
- The system has coefficients in $\mathbb Q(i)$, so pick a solution $c\in\mathbb Q(i)^N\subset\mathbb Q_2(i)^N$.
- Multilinear coefficients of $\delta_0=\prod(1-y_s)$ are $(-1)^{\lvert S\rvert}$. With $u_{j,S}=\pi^{-\lvert S\rvert}\omega_{j,S}$ (integral by Lemma 6.1): $\sum_j(\pi^hc_j)u_{j,S}=\pm\pi^{h-\lvert S\rvert}$ for every $S$.
- Suppose $\nu=\min_jv(\pi^hc_j)<0$. Scale by $\pi^{-\nu}$ and reduce mod $\pi$. This gives a nontrivial $\F_2$-relation $\sum_j\bar d_j\,\mathrm{pm}(\beta_j)=0$, which contradicts independence.
- So $\nu\ge0$. Reducing mod $\pi$ gives $\sum_j\overline{\pi^hc_j}\,\mathrm{pm}(\beta_j)=z^{[h]}$. $\square$

**Problem 6.4.** Let $m(h)$ be the least $\lvert J\rvert$ with $z_1\cdots z_h$ a sum of $\lvert J\rvert$ elements of $\Gamma_h$. This is the exact analogue of the original question: sparsity of a spike in a "Clifford group basis", now in a nilpotent $\F_2$-algebra.
- **Proved:** $m(h)$ is even, since every element of $\Gamma_h$ has constant term $1$.
- **Proved:** $m(h)\le2^{\lceil h/2\rceil}$. Use $z_1z_2=1+(1+z_1z_2)$ and $z_1=1+(1+z_1)$ and multiply out. This is the $\delta_0$ gadget.
- **Proved:** $m(1)=m(2)=2$ and $m(3)=m(4)=4$. For $h\ge3$, $m=2$ would need $1+z^{[h]}\in\Gamma_h$. But all its minors of size $1,2$ vanish, which forces $\beta=0$.
- **Sketch** (hand computation for $h=6$, alternating $\beta$ only): with $\lvert J\rvert=4$ one needs alternating $A,B$ with $A\wedge B=0$ in $\Lambda^4$ and $A^{(2)}\wedge B+A\wedge B^{(2)}\ne0$ in $\Lambda^6$. In the two cases I checked ($A$ of rank $4$ and rank $6$ in standard form), $A\wedge B=0$ forces $B$ into a span that kills the top degree.

**Conjecture 6.5.** $m(h)=2^{\lceil h/2\rceil}$. Via Cor 6.3 this would give the sharp exact bound $N\ge2^{h/2}$ (04 Conj 3.2 at $\gamma=1$) for pm-independent families.

*Limits (Sketch).*
- The independence hypothesis fails as soon as two phases share a quadratic part (e.g. characters, which all have $\mathrm{pm}=1$). The general case needs the $\pi$-adic saturation of the lattice spanned by the $u_{j,\cdot}$, which involves higher digits.
- The method is inherently exact, so it says nothing about capture $<1$, which is what Conj 2.5 needs.
- Still, Lemmas 6.1–6.2 are a new structural fact: modulo $\pi$, Clifford phases are *exponentials* $\mathrm{pm}(\beta)=$ "$\exp\beta$" in the divided-power algebra, and exact containment is an $\F_2$ Waring-type problem for the top monomial.

---

## 7. Test cases requested by route 33

**7.1 The dependent-triple hub cell (33 Example 1.1, hub $A=\F_2^m$, arbitrary phases).** The cell carries $s_0=\omega_0$ on $A$ and $s_j=\omega_j\mathbf 1_{H_j}$ ($j\le p=3q$), with $H_j$ hyperplanes $\{\ell_j=0\}$ for the dependent-triple forms. By Cor 3.4 it behaves as a family of $N'=1+2p$ phases with forms $\beta_0,\beta_1,\dots,\beta_p$ (each $\beta_j$ used twice). The support geometry contributes only the factor $2$. **Proved:**
- *Equal quadratic parts* (all $\omega_j/\omega_0$ are constants times characters on $H_j$): $t=0$ in Cor 3.3, so $c_V\le(1+2p)2^{-m}$, linear. This extends 33 Prop 1.3 (equal phases) to arbitrary linear parts.
- *Quadratic parts with affine span of dimension $t$*: $c_V\le(1+2p)2^{-\lfloor m/(t+1)\rfloor}$. By Lemma 4.1 of 04, the cell's layer charge is $O_k\big((t\log p+t\,k\log m)^k\big)$, i.e. polylog for $t=\mathrm{polylog}$.
- *Quadratic parts in one rank-ball of radius $\rho$*: $c_V\le(1+2p)2^{\rho-m}$.
- *Generic parts* (pairwise relative rank $\ge2\log_2(2p+1)+4$ on each pairwise intersection): weighted Gershgorin (5.1) gives $c_V\le2(1+2p)2^{-(m-1)}$. For uniformly random phases this holds with overwhelming probability once $m\ge C\log p$.

**Open:** adversarial phases, e.g. the $\omega_j$ forming a Kerdock-growth family at every rank scale. Nothing in the hub geometry prevents this: the forms $\beta_j$ are unconstrained. So in the regime $p\approx m$ the hub cell is as hard as a general family of $\approx3m$ phases on $m$ dimensions (Sketch: no reduction in either direction is proved).

**7.2 The Johnson ball (28 §2 / 33 §5: hub $\F_2^U$, $\lvert U\rvert=h$, states on the coordinate hyperplanes $\{y_s=0\}$).** Identical conclusions with $N'=2h$ and $m=h$.
- Equal phases give $c\le2h2^{-h}$. This is consistent with 33's $\lambda_{\min}=\tfrac12$.
- Low form-span gives $2h2^{-\lfloor h/(t+1)\rfloor}$.
- Adversarial phases are open.
- One structural remark (Proved): the $h$ points $\mathbf 1-e_s$ are each private to one piece, so $\sum_s\lvert c_s\rvert^2\le2^{h-1}\lVert v\rVert^2$ for $v=\sum c_s\tau_s$. The resulting bound $c\le h$ is vacuous. Private *points* are useless: private mass is exponentially small here.

**Remark 7.3 (tensor stability; Proved).** $P_{V_1\otimes V_2}=P_{V_1}\otimes P_{V_2}$, so $c_{V_1\otimes V_2}(x_1,x_2)=c_{V_1}(x_1)c_{V_2}(x_2)$, with $\le N_1N_2$ phases on $d_1+d_2$ dimensions.
- The $s$-fold power of a base $(N_0,d_0,c_0)$ violates $c\le N^a2^{-\epsilon d}$ iff the base does.
- So "fractal" constructions by tensoring (tensored Kerdock sets, tensored gadgets) **cannot** create counterexamples to the weak form or to Conj 2.5. A counterexample must be a single non-product base with $c_0>N_0^a2^{-\epsilon d_0}$ for arbitrarily large $a$, or with $c_0\ge\tfrac18$ at $d_0\gg\mathrm{polylog}N_0$.
- The only exact-spike gadget I know has $N_0=2^{d_0/2}$. A hypothetical gadget with $N_0=2^{o(d_0)}$ would refute everything, including 04 Conj 3.2. Cor 6.3 / Conj 6.5 rule it out conditionally in the pm-independent case.

---

## Hand-back

**Target not reached.** I did not prove the weak form $c_V\le N^a2^{-\epsilon d}$ for arbitrary Clifford phases. What I proved reshapes what is needed.

**Main results.**
1. **Proved: Lemma 2.1 (averaged local quadrature) and Thm 2.3 (bootstrapping).**
   - $c_V(x)\le(\mathbb E\gamma_S)^2+p\,\mathbb E\gamma_S$ over any distribution of sets $S\ni x$. The local bound enters squared.
   - Hence $\Gamma_N(d)\le\Gamma_N(h)^2+2^{h-d}\Gamma_N(h)$.
   - Hence one constant bound $\Gamma_N(h_0)\le\tfrac18$ (or even $\le1-\eta$, at cost $h_1=O(h_0\eta^{-3.11})$) gives $\Gamma_N(d)\le\tfrac12 2^{-d/h_0}$ for all $d$.
2. **Proved: Cor 2.4.** That decay already gives the layer what 04 Thm 4.2 / 33 Prop 5.3 need: every single-flat or single-hull cluster costs $O_k((h_0\log h_0)^k)$ layer points. So **(C1\*) and the single-flat residue close under Conjecture 2.5**: $N$ Clifford phases on a flat of dimension $\mathrm{polylog}(N)$ never capture $\ge\tfrac18$ of a point. This is a one-scale, constant-loss statement, formally weaker than 04 Conj 3.2, 03 Conj 7.3 and the weak form, and **equivalent** to the super-weak form $2^{-d/\mathrm{polylog}N}$. It is necessarily $\ge2\log_2N$ (gadget).
3. **Proved: reformulations (§1).** Leverage-score / quadrature duality, restriction monotonicity, Christoffel sum $\sum_xc_V=\dim V$, partition inequality, and $c_V\in\mathrm{span}\{\bar\omega_l\omega_j\}$.
4. **Proved: class theorems (§3–4).** All have exponent $a=1$.
   - Coset rank-ball lemma.
   - Rank-diameter $\le(1-\epsilon)d$ gives $N2^{-\epsilon d}$.
   - **Low affine form-span** $t$ gives $N2^{-\lfloor d/(t+1)\rfloor}$, with linear parts completely free.
   - Subflat supports cost only $2^{c}$ (Cor 3.4).
   - **Cluster Gershgorin** (Thm 4.1, Frobenius form, mixed radii) and the window criterion (Cor 4.2).
   - Rank-metric paths and creeping chains are harmless (Remark 5.3, via the Markov lemma).
5. **Proved: 2-adic structure (§6).**
   - The leading $\pi$-adic digits of a Clifford phase's multilinear coefficients are its principal minors mod 2 (Lemma 6.1).
   - $\beta\mapsto\mathrm{pm}(\beta)$ is an injective homomorphism into the units of the subset-convolution algebra (Lemma 6.2).
   - Exact containment of $\delta_0$ by pm-independent phases forces the top monomial to be a sum of $\lvert J\rvert$ group elements (Cor 6.3).
   - $m(h)\le2^{\lceil h/2\rceil}$, $m(3)=m(4)=4$. **Conjecture 6.5:** $m(h)=2^{\lceil h/2\rceil}$.
6. **Refuted as routes (Proved):** iterated Warning fibres (= Warning); the fixed-spanning-set Gram route ($\lambda_{\min}$ is not a function of $V$). Multi-scale Friedrichs fails on cosines of character-expanded spans, not on compounding (Sketch).
7. **Proved: test cases (§7).** The dependent-triple hub and the Johnson ball are linear for equal quadratic parts, $2^{-m/(t+1)}$ for form-span $t$, and linear for generic phases. Adversarial phases are open, and the hub geometry gives no leverage beyond a factor $2$. **Tensor stability (Remark 7.3):** tensoring cannot manufacture counterexamples.

**Best exponent.** Unconditionally on all families: none new beyond Warning ($2^{3N-d}$). On the classes of item 4: $a=1$ with $\epsilon=1$ (Gershgorin/window), $\epsilon$ from the diameter, or $\epsilon=1/(t+1)$. For the layer: polylog amplification on those classes, and on all single-flat clusters under Conj 2.5.

**Next steps.**
1. **Attack Conj 2.5 directly.** It is a single-scale, constant-threshold robust-rank statement: in the Hadamard frame, $N$ nondegenerate stabilizer states in $\F_2^h$ cannot capture $\tfrac18$ of $\ket+^{\otimes h}$ unless $h=O(\mathrm{polylog}N)$.
   - Lemma 2.1 allows *any* distribution of sets $S\ni x$, including non-flats (e.g. Warning fibres of subfamilies intersected with random flats). This freedom has not been exploited.
2. **The decisive test family:** "Kerdock growth at every rank scale" (rank-metric balls of size $\ge2^{r/2}$ for all $r\le(1-\epsilon)d$), not a tensor product. Construct one and compute its point capture, or show none exists with $N\le2^{\eta d}$.
3. **Exact case:** compute $m(5),m(6)$ (Problem 6.4) and work out the $\pi$-adic saturation to drop pm-independence in Cor 6.3.
4. **Referee:** Lemma 2.1, Thm 2.3, Lemma 3.1, Cor 3.3, Thm 4.1, Lemmas 6.1–6.2, Cor 6.3.

**Needs from other routes.**
- **Numerics (routes 01/27):**
  - $\Gamma_N(h)$ for small $h$ (maximise $\lVert P_V\delta_0\rVert^2$ over $N$ Clifford phases, $h\le8$). The question is whether any family with $N<2^{h/2-1}$ captures $\ge\tfrac18$. That directly estimates $h_0(N)$ in Conj 2.5.
  - Exhaustive $m(5)$ over $\mathrm{Sym}_5(\F_2)$ ($2^{15}$ elements) and $m(6)$ over $\mathrm{Sym}_6(\F_2)$ ($2^{21}$ elements) by meet-in-the-middle for $\lvert J\rvert\le6$.
- **Route 33 / cell-count work:** the first clause of 33 Conj 6.1 is still needed. This route only supplies the second clause, conditionally on Conj 2.5.
