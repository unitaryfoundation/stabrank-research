# Route 47: hyperplane arrangements (route 43 Question 2.5, Conj 5.2 at bounded codimension)

**Status (2026-09-27): DONE; see Hand-back.** Question 2.5 is answered in its $\lambda_{\min}$ form (Refuted: exponential ill-conditioning exists with $O(n)$ hyperplane states) and reduced in its $\kappa$ form: support-crowded arrangements of bounded-codimension pieces are the same thing as single-flat clusters on the whole cube (Prop 3.1), and their worst-phase capture is at most one point capture $\Gamma_{M2^c}(n-O(k\log n))$ (Thm 4.2). So they reduce to route 39's single-scale Nikolskii Conj 2.5; a polynomial-scale weakening (Conj 47.1 with $\epsilon<1/2$) suffices. No new core; no exponent gain unconditionally; rank certificates provably stop at the quadratic line (Prop 5.3).

Labels: **Proved** (full proof here, or a one-line reduction to a Proved/refereed lemma), **Sketch**, **Conjecture**, **Refuted**. Notation as in 37, 39, 43:
- $N=\binom nk$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $u_\sigma=N^{-1/2}\sigma\mathbf 1_\Lambda$ with $\lvert\sigma\rvert\le1$;
- $\kappa_U(W)=\sup_{0\ne f\in W}\lVert f\rVert_{1,\Lambda\setminus U}^2/\lVert f\rVert^2$, and $\max_\sigma\mathrm{cap}(W;\mathbf 1_{U^c}u_\sigma)=\kappa_U(W)/N$ (37 Prop 1.1);
- a **Clifford phase** on an $h$-flat is $e^{i\theta}i^{\ell(y)}(-1)^{q(y)}$ in affine coordinates (39 notation), with symmetric $\F_2$-form $\beta_\omega$; a **full-support state** on $\F_2^n$ is $2^{-n/2}\omega$ with $\omega$ a Clifford phase on $\F_2^n$;
- $c_V(x)=\lVert P_V\delta_x\rVert^2$ (point capture) and $\Gamma_p(h)=\sup c_V(x)$ over $\le p$ Clifford phases on an $h$-flat (39 §0). $\Gamma_p$ is non-increasing in $h$ (39 Lemma 2.2).

## 0. Verdict

1. **The $\lambda_{\min}$ form of Question 2.5 is false (Refuted, Prop 2.1, Cor 2.2).**
   - $4m$ hyperplane stabilizer states on $n=2m+1$ qubits have presented Gram $\lambda_{\min}=2^{-m}=2^{-(n-1)/2}$ exactly.
   - They are Clifford images of the double Haar chain (37 Prop 4.1): a **$\Z_4$ double prefix ladder** $\omega_j=(-i)^{x_1+\dots+x_{j-1}}i^{x_j}$, with all pieces of the same dimension.
   - So route 43's conjecture "$\lambda_{\min}\ge n^{-O(1)}$ modulo exact dependences" and its guess (iv) "exponential ill-conditioning needs a dimension ladder" are both Refuted: support dimension is not Clifford-invariant, the Gram is, and a ladder can hide in the phases.
   - It also proves route 11's Conjecture (Remark after Cor 1.5): $\mu$ independent phases on a **common** flat can have $\lambda_{\min}=2^{-\mu/2}$.
   - Re-basing closes it (Prop 2.3, Proved): $\kappa\le 12(2m+1)N^22^{-(n-1)}$.
2. **The geometry of the arrangement is invisible (Proved, Prop 3.1–3.2).** The span of $M$ hyperplane states lies in the span of $2M$ full-support states, and conversely the span of $M$ full-support states lies in the span of $2M$ hyperplane states. A piece on a flat of codimension $c$ lies in the span of $2^c$ full-support states. So "support-crowded" is an artefact of the basis. The hyperplane normals become $\pm1$ characters, which are free in every Nikolskii bound; **only the quadratic forms $\beta_j$ matter.**
3. **Coset lemma: worst-phase capture is at most one point capture (Proved, Thm 4.2).** For $M$ pieces of codimension $\le c$ (any flats, any phases), with $p=M2^c$,
$$\max_\sigma\mathrm{cap}(V;u_\sigma)\ \le\ \Gamma_p\big(n-\lceil2\log_2N\rceil-1\big).$$
   There is no factor $N$ or $D(n)^2$ (compare 04 Lemma 4.1). It extends to families that also contain **low pieces** (Thm 4.4), by choosing the cosets inside $U^c$. For approximants only a **constant** bound $\Gamma<1-\delta^2$ is needed.
4. **Consequences (Section 5).**
   - Unconditionally, such families are closed whenever the quadratic parts are "low-complexity": rank diameter $\le n-O(k\log n)$, or form span $t\lesssim n/(k\log_2n)$, with $M$ arbitrary (Cor 5.1, Proved). Warning closes only $M2^c\lesssim n/3$.
   - Conditionally: under **Conj 47.1($\epsilon$)** ($\Gamma_p(p^\epsilon)\le1/8$; implied by 39 Conj 2.5 and by 04 Conj 3.2; true at $\epsilon=1$), hyperplane-only families need $M\ge n^{1/\epsilon-o(1)}$, and families whose pieces have dimension $\le n^{1-2/k-\eta}$ **or** codimension $\le C\log n$ need $\min(n^{(1/\epsilon-C)(1-o(1))},\Omega(n^{2+k\eta}))$ terms (Thm 5.2, Proved conditionally). Superquadratic for $\epsilon<1/(2+C)$. This conditionally extends route 04's unconditional class.
   - **Rank-certificate barrier (Prop 5.3, Proved):** coset rank-ball certificates (39 Lemma 3.1) cannot prove 47.1($\epsilon$) for $\epsilon<1/2$ (random forms defeat them). Heuristically they reach $\epsilon=\tfrac12+o(1)$, i.e. hyperplane families up to $M\approx n^2/\log^2n$: the quadratic wall again.
5. **Residual.** (R$^{\ast\ast}$) at bounded (even logarithmic) codimension reduces to route 39's single-scale Conj 2.5 on the full cube, and 47.1($\epsilon<1/2$) suffices. What is genuinely left in Conj 5.2 is **multi-hull** arrangements (pieces near-full in several different intermediate flats) and the middle band of dimensions (§6).
6. **Literal Conj 5.2 needs restating (Proved remark, §5.4).** The tensored $\delta_0$ gadget gives $\kappa\ge(M/2)^22^{-n}$ for hyperplane families, which beats the literal right side $M\,\mathrm{polylog}\max c^2$ once $M\gg N^2\mathrm{polylog}$. The form the program needs is $\kappa\le CM\,\mathrm{polylog}$, which the gadget does not threaten.

**Best exponent.** Unchanged (unconditional). Conditional class extended (Thm 5.2).

**Numerics.** 27-c1-compute.md contains no hyperplane runs; nothing here depends on numerics.

## 1. Two readings of Question 2.5

Route 43 Prop 2.3(b) bounds capture by $n\max c^2/\lambda_{\min}$, which is why the question was phrased with $\lambda_{\min}$. But what the program needs (37 Thm 1.3) is $\kappa$ of the **span**, which is basis-free. So there are two questions:
- **(Q$_\lambda$)** Is the presented Gram of $\mathrm{poly}(n)$ hyperplane states always $\ge2^{-o(n)}$-conditioned (modulo exact dependences)?
- **(Q$_\kappa$)** Is $\sup\kappa_\emptyset(\mathrm{span})\le CM\,\mathrm{polylog}(n)$ over all families of $M\le\mathrm{poly}(n)$ hyperplane states? Equivalently: is the worst-phase capture $\le CM\,\mathrm{polylog}/N$?

(Q$_\lambda$) implies (Q$_\kappa$) with room to spare (43 Prop 2.3(b): charges are $\le N2^{-(n-1)/2}$). Section 2 shows (Q$_\lambda$) is false; Sections 3–5 treat (Q$_\kappa$).

## 2. (Q$_\lambda$) is false: the $\Z_4$ double prefix ladder

**Proposition 2.1 (full-support states with $\lambda_{\min}=2^{-m}$). Proved.** On $\F_2^{2m}$ with coordinates $(x,y)$, $x,y\in\F_2^m$, put for $1\le j\le m$
$$\varphi_j=2^{-m}\,(-i)^{x_1+\dots+x_{j-1}}\,i^{x_j},\qquad\varphi'_j=2^{-m}\,(-i)^{y_1+\dots+y_{j-1}}\,i^{y_j}$$
(exponents are integer sums of the bits). These are $2m$ full-support stabilizer states (product states), and
$$G=\begin{pmatrix}I&ab^\ast\\ba^\ast&I\end{pmatrix},\qquad\lvert a_j\rvert=\lvert b_j\rvert=2^{-j/2},\qquad\lambda_{\min}(G)=1-\lVert a\rVert\lVert b\rVert=2^{-m}.$$

*Proof.* Write $\varphi_j=2^{-m/2}\psi_j(x)\otimes2^{-m/2}\mathbf 1(y)$, and similarly for $\varphi'_j$.
- *Orthonormality within a chain.* For $i<j$, $\bar\psi_i\psi_j$ is $1$ on coordinates $s<i$, and on coordinate $i$ it is $\overline{i^{x_i}}(-i)^{x_i}=(-1)^{x_i}$. Everything is a product over coordinates, and $(-1)^{x_i}$ averages to $0$. So $\langle\varphi_i,\varphi_j\rangle=0$.
- *Cross terms.* $\langle\varphi_i,\varphi'_j\rangle=\overline{\mathbb E_x\psi_i}\cdot\mathbb E_y\psi'_j$, a rank-one block $ab^\ast$ with $a_i=\mathbb E_x\psi_i$, $b_j=\mathbb E_y\psi'_j$. Per coordinate, $\mathbb E(-i)^{x_s}=(1-i)/2$ and $\mathbb Ei^{x_s}=(1+i)/2$, both of modulus $2^{-1/2}$. So $\lvert a_i\rvert=2^{-i/2}$.
- *Spectrum.* For $\begin{pmatrix}I&ab^\ast\\ba^\ast&I\end{pmatrix}$ the eigenvalues are $1\pm\lVert a\rVert\lVert b\rVert$ (on $(a/\lVert a\rVert,\pm b/\lVert b\rVert)$) and $1$. Here $\lVert a\rVert^2=\lVert b\rVert^2=\sum_{j\le m}2^{-j}=1-2^{-m}$. $\square$

*Mechanism.* $\{\psi_j\}$ is an orthonormal family on $\F_2^m$ that captures the uniform state $\ket+^{\otimes m}$ at $1-2^{-m}$. The same holds for $\{\psi'_j\}$ on the other register. So $\sum_j\bar a_j\varphi_j\approx\ket+^{\otimes2m}\approx\sum_j\bar b_j\varphi'_j$: two orthonormal families whose spans nearly share one vector. This is exactly 37's double Haar chain, pushed through the single-qubit Clifford $K=HS$. Indeed $K$ maps $\ket0\mapsto\ket+$, $\ket1\mapsto i\ket-$, $\ket+\mapsto\propto(1,-i)$, $\ket-\mapsto\propto(1,i)$, so every $X$- or $Z$-axis product state becomes a full-support product state. The double Haar pieces $\ket+^{\otimes(j-1)}\ket-\ket0^{\otimes(m-j)}$ become $\psi_j$ up to a global phase (take $T=0$ in 37 Prop 4.1).

**Corollary 2.2 (hyperplane version). Proved.** Put $n=2m+1$, with an extra coordinate $z$, and take the $4m$ hyperplane states
$$\tau_{j,b}=\sqrt2\,\mathbf 1_{\{z=b\}}(\varphi_j\otimes2^{-1/2}),\qquad\tau'_{j,b}=\sqrt2\,\mathbf 1_{\{z=b\}}(\varphi'_j\otimes2^{-1/2}),\qquad b\in\{0,1\}.$$
Their Gram is $G\otimes I_2$, so $\lambda_{\min}=2^{-m}=2^{-(n-1)/2}$, with $M=4m=2(n-1)$ pieces.

*Distinct normals (Proved, same argument).* For any hyperplanes $H_j$ (one per full-support state of Prop 2.1, arbitrary normals), the family $\{\sqrt2\mathbf 1_{H_j}\varphi_j,\sqrt2\mathbf 1_{H_j^c}\varphi_j\}$ also has $\lambda_{\min}\le2^{-m}$. The coefficient vector $(c_j/\sqrt2,c_j/\sqrt2)_j$ reproduces $\sum_jc_j\varphi_j$ with the same $\ell^2$ norm. Only complementary pairs share a normal.

**Proposition 2.3 (re-basing closes it). Proved.** For the family of Cor 2.2, $\kappa_\emptyset(\mathrm{span})\le12(2m+1)N^22^{-(n-1)}$. So the worst-phase capture is exponentially small.

*Proof.* Let $\gamma_j=\ket{+'}^{\otimes j}\otimes\ket+^{\otimes(m-j)}$ with $\ket{+'}=K\ket+$, $j=0,\dots,m$, on the $x$-register, and $\gamma'_j$ likewise on $y$. These are $K^{\otimes m}$ images of 37's $g_j$ ($T=0$). By 37 Prop 4.1(d) and Clifford invariance, the $2m+1$ vectors $\gamma_m\otimes\ket+,\dots,\gamma_1\otimes\ket+,\ \ket+\otimes\ket+,\ \ket+\otimes\gamma'_1,\dots,\ket+\otimes\gamma'_m$ have a KMS$(2^{-1/2})$ Gram with $\lambda_{\min}\ge0.1716$, and their span contains every $\varphi_j,\varphi'_j$.

Tensor with $\ket0_z$ and $\ket1_z$. This gives $2(2m+1)$ hyperplane states with Gram (KMS)$\otimes I_2$, whose span contains the family. Each has charge $c\le\lvert H\cap\Lambda\rvert2^{-(n-1)/2}\le N2^{-(n-1)/2}$. Apply 37 Prop 2.3: $\kappa\le2(2m+1)N^22^{-(n-1)}/0.1716$. $\square$

**Consequences.**
- (Q$_\lambda$) is **Refuted**, and so are route 43 §2 Question 2.5's conjecture "$\lambda_{\min}\ge n^{-O(1)}$ modulo exact dependences" and 43 next-step (iv) "exponential ill-conditioning needs a dimension ladder". All pieces here have dimension $n-1$ (or $n$ in Prop 2.1); the ladder lives in the $\Z_4$ phases.
- Route 43 Remark 2.4's single $\Z_4$ prefix ladder ($\lambda_{\min}\asymp n^{-2}$) is one half of this construction. Doubling it costs nothing and makes it exponential.
- **Route 11's Conjecture (after Cor 1.5) is Proved:** $\mu=2m$ linearly independent phases on a common flat ($\F_2^{2m}$) with $\lambda_{\min}=2^{-\mu/2}$. So 11 Lemma 1.4's $f(s)$ must be $\le2^{-s/2}$.
- Any certificate for hyperplane families must re-base (or be basis-free). The right object is $\kappa$, i.e. (Q$_\kappa$).

## 3. The arrangement is invisible: hyperplanes = full-support phases

**Lemma 3.0 (extension). Proved (standard).** Let $A$ be an affine flat of codimension $c$ in $\F_2^n$, and $s=2^{-(n-c)/2}\omega\mathbf 1_A$ a stabilizer state with Clifford phase $\omega$ on $A$. Then there is a Clifford phase $\tilde\omega$ on $\F_2^n$ with $\tilde\omega\vert_A=\omega$. Writing $A=\{\ell_t(x)=b_t,\ t\le c\}$,
$$s=2^{-(n-c)/2}\,2^{-c}\sum_{S\subseteq[c]}(-1)^{\sum_{t\in S}(\ell_t(x)+b_t)}\,\tilde\omega(x)=2^{-c/2}\sum_{S\subseteq[c]}\pm\,\phi_S,\qquad\phi_S=2^{-n/2}\tilde\omega\,(-1)^{\sum_{t\in S}\ell_t},$$
a combination of $2^c$ full-support states, all with the **same** form $\beta_{\phi_S}=\beta_{\tilde\omega}$.

*Proof.* Choose an affine retraction $\pi:\F_2^n\to A$ (a projection along a complement of $\vec A$). Then $\tilde\omega=\omega\circ\pi$ is a Clifford phase: composing $i^{\ell}(-1)^q$ with an affine map stays in the class, via $u\oplus v=u+v-2uv$, so $i^{a(u\oplus v)}=i^{au}i^{av}(-1)^{auv}$. Also $\mathbf 1_A=\prod_t\frac12(1+(-1)^{\ell_t+b_t})$. Multiplying by a $\pm1$ character adds a form with zero diagonal part mod 2 and zero off-diagonal part, so $\beta$ is unchanged (39 §0). $\square$

**Proposition 3.1 (hyperplanes and full-support states are interchangeable). Proved.** Let $\mathcal K^{\rm hyp}_n(M)$ be the supremum of $\kappa_\emptyset(\mathrm{span})$ over families of $M$ stabilizer states supported on affine hyperplanes of $\F_2^n$ (any hyperplanes, any phases). Let $\mathcal K^{\rm full}_n(p)$ be the same over $p$ full-support states. Then
$$\mathcal K^{\rm full}_n(\lfloor M/2\rfloor)\ \le\ \mathcal K^{\rm hyp}_n(M)\ \le\ \mathcal K^{\rm full}_n(2M).$$
The same holds with $\kappa_\emptyset$ replaced by $\kappa_U$ for any fixed $U$, and by point capture $c_V(x)$.

*Proof.* Right inequality: Lemma 3.0 with $c=1$ puts each hyperplane state in the span of two full-support states, so the span of the family lies in the span of $2M$ full-support states. $\kappa$ is monotone under enlarging the subspace. Left inequality: for any fixed hyperplane $H$, $2^{-n/2}\omega=\tfrac1{\sqrt2}\big(2^{-(n-1)/2}\omega\mathbf 1_H+2^{-(n-1)/2}\omega\mathbf 1_{H^c}\big)$, and both terms are hyperplane stabilizer states. $\square$

**Proposition 3.2 (bounded codimension). Proved.** Every family of $M$ stabilizer states on flats of codimension $\le c$ (any flats, any phases) spans a subspace of the span of $p\le M2^c$ full-support states. The multiset of forms is $\{\beta_{\tilde\omega_j}\}$, each repeated $\le2^c$ times. *Proof.* Lemma 3.0. $\square$

*Reading.*
- The support-overlap matrix $\Theta_{ij}=\tfrac12$ that makes hyperplanes "support-crowded" (43 §5.1) is a property of the **basis**, not of the span. The span of the $n$ coordinate hyperplane states $\{x_i=0\}$ lies in the span of the constant and the $n$ characters $(-1)^{x_i}$: $n+1$ orthonormal atoms after re-basing, whatever the Gram of the presented basis (43 Prop 2.3(a)).
- Hyperplane normals become $\pm1$ characters. In every known Nikolskii certificate (39 Lemma 3.1, Cors 3.2–3.3) characters are **free**: only the quadratic parts $\beta_j$ are counted. So for (Q$_\kappa$), the arrangement (which hyperplanes, how they meet, the Kraft sums) is irrelevant. What matters is only how spread the forms $\beta_j$ are in rank metric.
- Conversely, *every* single-flat cluster on the whole cube is a hyperplane family (left inequality). So (Q$_\kappa$) is **no easier** than the single-flat question at $d=n$.

## 4. The coset lemma: layer capture is bounded by one point capture

**Lemma 4.1 (avoiding subspace). Proved.** Let $B\subseteq\F_2^n\setminus\{0\}$ and $2^r>\lvert B\rvert$. Then some linear subspace $K$ of codimension $r$ has $K\cap B=\emptyset$.
*Proof.* For a uniformly random $K$ of dimension $n-r$ and $v\ne0$, $\Pr[v\in K]=(2^{n-r}-1)/(2^n-1)<2^{-r}$. So $\mathbb E\lvert K\cap B\rvert<\lvert B\rvert2^{-r}<1$. $\square$

(For $B=(\Lambda_k+\Lambda_k)\setminus\{0\}$, which consists of nonzero words of weight $\le2k$, a BCH code of designed distance $2k+1$ gives $r\le k\lceil\log_2(n+1)\rceil$, better than the $r\approx2\log_2N\approx2k\log_2n$ of the lemma. Only $r=O(k\log n)$ matters below.)

**Theorem 4.2 (coset lemma). Proved.** Let $V$ be spanned by $p$ full-support states on $\F_2^n$, let $S\subseteq\F_2^n$, and let $K$ be a linear subspace of dimension $h$ with $K\cap(S+S)=\{0\}$. Then
$$\sup_{0\ne f\in V}\frac{\lVert\mathbf 1_Sf\rVert^2}{\lVert f\rVert^2}\ \le\ \Gamma_p(h),\qquad\text{hence, if }S\supseteq\Lambda,\qquad\kappa_\emptyset(V)\le N\,\Gamma_p(h).$$
With $S=\Lambda$ and Lemma 4.1: $h_0:=n-\lceil2\log_2N\rceil-1$ is admissible, and
$$\max_{\lvert\sigma\rvert\le1}\mathrm{cap}(V;u_\sigma)=\frac{\kappa_\emptyset(V)}N\ \le\ \Gamma_p(h_0).$$

*Proof.*
- For $x\in S$, the coset $x+K$ is an $h$-flat through $x$. The restrictions of the $p$ phases to $x+K$ are Clifford phases on it (Lemma 3.0's composition fact), so $V\vert_{x+K}$ is spanned by $\le p$ Clifford phases on an $h$-flat. By restriction monotonicity (39 Lemma 1.2), $\lvert f(x)\rvert^2\le c_{V\vert_{x+K}}(x)\,\lVert\mathbf 1_{x+K}f\rVert^2\le\Gamma_p(h)\lVert\mathbf 1_{x+K}f\rVert^2$.
- The cosets are pairwise disjoint: $x+K=y+K$ means $x+y\in K\cap(S+S)=\{0\}$.
- Summing over $x\in S$: $\lVert\mathbf 1_Sf\rVert^2\le\Gamma_p(h)\sum_x\lVert\mathbf 1_{x+K}f\rVert^2\le\Gamma_p(h)\lVert f\rVert^2$.
- Then $\lVert f\rVert_{1,\Lambda}^2\le\lvert\Lambda\rvert\,\lVert\mathbf 1_\Lambda f\rVert^2$ by Cauchy–Schwarz. For $S=\Lambda$: $\lvert(\Lambda+\Lambda)\setminus\{0\}\rvert\le N(N-1)/2<2^{\lceil2\log_2N\rceil+1}$. Finally use 37 Prop 1.1. $\square$

**Corollary 4.3 (bounded codimension). Proved.** For every family of $M$ stabilizer states on flats of codimension $\le c$, with arbitrary phases,
$$\max_\sigma\mathrm{cap}(V;u_\sigma)\ \le\ \Gamma_{M2^c}(h_0),\qquad h_0=n-\lceil2\log_2N\rceil-1 .$$
*Proof.* Prop 3.2 and Thm 4.2. $\square$

*Comparison with 04 Lemma 4.1.* That lemma gives $N\mathrm{cap}\le\gamma D(d)^2$ with $\gamma=\sup c_V$. At $d=n$ this is $\mathrm{cap}\le\gamma D(n)^2/N\approx\gamma N$. Thm 4.2 removes the factor $\approx N$ at the price of $O(k\log n)$ dimensions. The same trick works inside any $d$-flat $A$ with $S=\Lambda\cap A$ ($r\le2\log_2D(d)+1$): $N\mathrm{cap}\le D(d)\,\Gamma_p(d-2\log_2D(d)-1)$, a factor $D(d)$ better than 04 Lemma 4.1 (Proved, same proof).

**Theorem 4.4 (mixed families: low pieces plus near-full pieces). Proved.** Let a family of $M$ stabilizer states consist of *low* pieces (dimension $\le T$) and *near-full* pieces (codimension $\le c$, with $n-c>T$), arbitrary phases. Let $U$ be the union of the low supports, so $\lvert U\rvert\le M2^T$ and $\lvert\Lambda\cap U\rvert\le MD(T)$ (04 Lemma 2.1). Put
$$h_1=n-r,\qquad 2^r>\tfrac12N^2+NM2^T,\quad\text{e.g. } r=T+\lceil\log_2(N^2M)\rceil+2 .$$
Then for every $\lvert\sigma\rvert\le1$
$$\mathrm{cap}(V;u_\sigma)\ \le\ \Big(\sqrt{MD(T)/N}+\sqrt{\Gamma_{M2^c}(h_1)}\Big)^2 .$$

*Proof.*
- Apply Lemma 4.1 to $B=\big((\Lambda+\Lambda)\cup((\Lambda\setminus U)+U)\big)\setminus\{0\}$, which has $\lvert B\rvert\le\tfrac12N^2+N\lvert U\rvert<2^r$.
- For $x\in\Lambda\setminus U$ the coset $x+K$ avoids $U$: if $x+k\in U$ with $k\in K$, then $k\in(\Lambda\setminus U)+U$, and $k\ne0$ because $x\notin U$, contradicting $K\cap B=\emptyset$. The cosets are pairwise disjoint as before.
- Let $V_{\rm hi}$ be the span of the near-full pieces and $f\in V_{\rm hi}$. As in Thm 4.2, $\lvert f(x)\rvert^2\le\Gamma_{M2^c}(h_1)\lVert\mathbf 1_{x+K}f\rVert^2$ for $x\in\Lambda\setminus U$. Since $x+K\subseteq U^c$, summing gives $\lVert\mathbf 1_{\Lambda\setminus U}f\rVert^2\le\Gamma\,\lVert\mathbf 1_{U^c}f\rVert^2$. Hence $\kappa_U(\mathbf 1_{U^c}V_{\rm hi})\le N\,\Gamma_{M2^c}(h_1)$.
- Now apply 37 Thm 1.3 (Proved, unrefereed; it only needs $U\supseteq$ low supports). $\square$

*Remark (what "closing" needs).* For a $\delta$-approximant we need $\mathrm{cap}\ge1-\delta^2$. So in Cor 4.3 and Thm 4.4 it is enough that $\Gamma_{M2^c}(h)\le\gamma_0$ for a **constant** $\gamma_0<1-\delta^2$. No decay rate is needed, and no factor $N$ has to be beaten. This is much weaker than "$\kappa\le CM\,\mathrm{polylog}$".

*Remark.* The key point is that the cosets can be chosen **inside $U^c$**. This is why 37 Prop 2.4(c)'s "spatial peel" costs nothing here, while a peel onto non-flat regions would lose the Clifford structure (Lemma 1.2 of 39 needs a flat to stay inside the class).

## 5. Consequences

### 5.1 Unconditional classes

For a family of $M$ pieces of codimension $\le c$, let $\tilde\beta_j$ be the forms of the extended phases (Lemma 3.0; the retraction may be chosen per piece to make the parameters below small).

**Corollary 5.1. Proved.** With $h_0=n-\lceil2\log_2N\rceil-1$ and $p=M2^c$:
- (a) *Warning* (40 Lemma 3.1, refereed): $\max_\sigma\mathrm{cap}\le2^{3(p-1)-h_0}$.
- (b) *Rank ball* (39 Cor 3.2): if $\mathrm{rk}(\tilde\beta_j-\Phi)\le\rho$ for all $j$ and some symmetric form $\Phi$, then $\max_\sigma\mathrm{cap}\le M2^{c+\rho-h_0}$.
- (c) *Form span* (39 Cor 3.3): if $t=\dim\mathrm{span}\{\tilde\beta_j-\tilde\beta_1\}$, then $\max_\sigma\mathrm{cap}\le M2^{c-\lfloor h_0/(t+1)\rfloor}$.

The same bounds hold for the $\Gamma$ term of Thm 4.4, with $h_1$ in place of $h_0$.

*Proof.* In the proof of Thm 4.2, bound $c_{V\vert_{x+K}}(x)$ by the cited certificate on the flat $x+K$ instead of by $\Gamma$. Restriction to $x+K$ does not increase ranks or the dimension of the difference span. The $2^c$ character multiples of one piece share its form (Lemma 3.0), so in (b) and (c) the count is $p$ but the form data are those of the $M$ pieces. $\square$

*Readings.*
- (b) closes, for all phases, every near-full family whose quadratic parts lie in a rank ball of radius $\rho\le n-c-3\log_2N-O(1)$. So **ill-conditioning surviving re-basing needs the forms to spread over essentially full rank $n-O(k\log n)$.** Examples closed by (b) or (c): 43's $\mathcal H_0,\mathcal H_1$ with any character phases ($t=0$); both prefix ladders ($\rho\le n/2$); the double ladder of §2 ($\rho\le n/2$).
- (c) closes every family with $t+1\le h_0/(c+\log_2N+1)$, i.e. $t\lesssim n/(k\log_2n)$, with **$M$ arbitrary**.
- (a) closes only $M2^c\lesssim n/3$, which is below the known linear bound.

### 5.2 How much of route 39's conjecture is needed

**Conjecture 47.1($\epsilon$) (polynomial-scale constant base).** There is $p_0$ such that $\Gamma_p(\lceil p^\epsilon\rceil)\le\tfrac18$ for all $p\ge p_0$.

*Status (Proved relations).*
- 47.1($\epsilon$) gets weaker as $\epsilon$ grows. **47.1(1) is true**: Warning gives $\Gamma_p(h)\le2^{3(p-1)-h}\le\tfrac18$ for $h\ge3p$ (up to the constant in front of $p$).
- 39 Conj 2.5 (base at $h_0=\mathrm{polylog}\,p$) implies 47.1($\epsilon$) for every $\epsilon>0$. So does 04 Conj 3.2.
- 47.1($\epsilon$) fails for $\epsilon$ below "$\log$": the tensored gadget gives $\Gamma_p(2\log_2p)=1$ (39 §2).
- By 39 Thm 2.3(1), 47.1($\epsilon$) upgrades to $\Gamma_p(h)\le\tfrac122^{-h/\lceil p^\epsilon\rceil}$ for $h\ge p^\epsilon$.

**Theorem 5.2 (what each $\epsilon$ buys; conditional). Proved from 47.1($\epsilon$).** Fix $k$, $\delta<1$, $\epsilon\in(0,1)$ and $C\ge0$.
1. *Near-full families.* Let $L_\delta=1+\log_2\frac1{1-\delta^2}$. No family of $M\le(n/(3L_\delta))^{1/\epsilon}2^{-c}$ stabilizer states on flats of codimension $\le c$ is a $\delta$-approximant of $D^n_k$ (or of any $u_\sigma$), for $n$ large. In particular, for hyperplane families ($c=1$), **$\epsilon<1/2$ gives superquadratic $M\ge n^{1/\epsilon-o(1)}$.**
2. *Mixed families.* Suppose every piece has dimension $\le T=n^{1-2/k-\eta}$ or codimension $\le C\log_2n$. Then every $\delta$-approximant in this class has
$$M\ \ge\ \min\Big(n^{(1/\epsilon-C)(1-o(1))},\ c_\delta N/D(T)\Big),\qquad N/D(T)=\Omega_k(n^{2+k\eta}).$$
   So the class needs superquadratically many terms as soon as $1/\epsilon>2+C$.

*Proof.*
1. Put $p=M2^c$, so $p^\epsilon\le n/(3L_\delta)$. For large $n$, $h_0=n-O(k\log n)\ge n/2$, hence $h_0\ge\lceil p^\epsilon\rceil$ and $h_0/\lceil p^\epsilon\rceil\ge L_\delta$ (for $p\ge p_0$; smaller $p$ are covered by monotonicity of $\Gamma_p$ in $p$ and Warning). The upgraded decay gives $\Gamma_p(h_0)\le\tfrac122^{-L_\delta}<1-\delta^2$. Then Cor 4.3 gives $\mathrm{cap}<1-\delta^2$.
2. Assume $M$ is below the first term (else done). Then $p=M2^c\le Mn^C$, and $h_1\ge n-T-O(k\log n)\ge n/2$. The bound on $M$ gives $p^\epsilon\le n^{1-o(1)}$, so $\Gamma_p(h_1)\to0$ by the upgraded decay. Thm 4.4 then gives $(\sqrt{MD(T)/N}+o(1))^2\ge1-\delta^2$, so $M\ge(1-\delta^2-o(1))N/D(T)$. Finally $N/D(T)\ge(1-o(1))(n/T)^k=n^{2+k\eta}(1-o(1))$. $\square$

(The constants in item 1 are loose; the content is $p^\epsilon\lesssim n$.)

*Readings.*
- Under 39 Conj 2.5 (every $\epsilon>0$): item 2 holds for **all** $M\le\mathrm{poly}(n)$, with codimension up to $n^{\eta'}$ for some $\eta'>0$ depending on the polylog exponent. Under 04 Conj 3.2 ($\Gamma_p(h)\le Cp^22^{-h}$): codimension up to $(n-T)/2-O(k\log n)$.
- Conditionally, this **strictly extends route 04's unconditional class** ("all pieces of dimension $\le n^{1-2/k-\epsilon}$") by allowing, in addition, pieces of near-full dimension with arbitrary phases and arbitrary arrangement. The middle band of dimensions is still excluded (§6).
- As with every class theorem, nothing transfers to $T$ (brief, route 04 caveat).

### 5.3 The rank certificate hits a quadratic wall

For hyperplane families at the program's scale $M=n^{2+\epsilon'}$ we need 47.1($\epsilon$) with $\epsilon<1/2$ (Thm 5.2.1: $p\approx2M$, $p^\epsilon\lesssim n$). The only certificate for a constant base known in the round is the coset rank-ball bound (39 Lemma 3.1): a subspace $K$ through $x$ of dimension $\kappa$ and a form $\Phi$ with
$$\sum_{j\le p}2^{-\mathrm{cork}_j}\le\tfrac18,\qquad\mathrm{cork}_j=\kappa-\mathrm{rk}\big((\beta_j-\Phi)\vert_K\big).$$

**Proposition 5.3 (rank-certificate barrier). Proved.** There is an absolute $c_0>0$ such that for $h\le c_0\sqrt p\,\log_2p$ and $p$ large, a family of $p$ Clifford phases on $\F_2^h$ with independent uniformly random forms $\beta_j$ has, with probability $1-o(1)$, **no** pair $(K,\Phi)$ satisfying the display.

*Proof.*
- If the display holds, more than $p/2$ indices have $\mathrm{cork}_j\ge s:=\log_2(4p)$: otherwise at least $p/2$ terms exceed $1/(4p)$ and the sum exceeds $1/8$.
- *Corank count.* A symmetric $\kappa\times\kappa$ matrix over $\F_2$ with corank $\ge s$ has a radical containing some $s$-dimensional $R$ (at most $4\cdot2^{s(\kappa-s)}$ choices) and induces a symmetric form on $K/R$ ($2^{(\kappa-s)(\kappa-s+1)/2}$ choices). Dividing by $2^{\kappa(\kappa+1)/2}$ gives probability $\le4\cdot2^{-s(s+1)/2}$ for a uniform matrix.
- For fixed $(K,\Phi)$, the restrictions $(\beta_j-\Phi)\vert_K$ are independent and uniform. So the probability that more than $p/2$ of them have corank $\ge s$ is $\le2^p(4\cdot2^{-s(s+1)/2})^{p/2}\le2^{2p-ps^2/4}$.
- The number of pairs (with $\Phi$ counted only through $\Phi\vert_K$) is at most $\sum_\kappa4\cdot2^{\kappa(h-\kappa)}\cdot2^{\kappa(\kappa+1)/2}\le2^{h^2/2+O(h)}$, since $\kappa(h-\kappa)+\kappa^2/2\le h^2/2$.
- The union bound is $2^{h^2/2+O(h)+2p-ps^2/4}=o(1)$ when $h\le\tfrac12s\sqrt p$ (then $h^2/2\le ps^2/8$). Since $s\ge\log_2p$, $c_0=\tfrac12$ works. $\square$

*Reading.*
- Random families are harmless for other reasons: pairwise ranks are $\approx h$, so Gershgorin gives $\Gamma\le p2^{-h}/(1-p2^{-h/2+O(1)})$. The proposition only says that **rank certificates alone** cannot establish 47.1($\epsilon$) for $\epsilon<1/2$; averaging (39 Lemma 2.1) only propagates a base, so it does not help.
- **Heuristic (Sketch):** the first moment for the existence of $(K,\Phi)$ (all $p$ coranks $\ge s$: probability $\approx2^{-ps^2/2}$ against $2^{h^2/2}$ pairs) turns positive at $h\approx\sqrt p\,\log_2p$ for generic forms. If a second-moment argument works uniformly over adversarial forms, rank certificates would prove 47.1($\tfrac12+o(1)$). That covers hyperplane families up to $M\approx n^2/\log^2n$, **just short of the quadratic line.** So the natural certificate for (Q$_\kappa$) meets the same $m^2$ barrier as the rest of the program. Beating it needs a certificate that mixes Gershgorin-type (rank-separation) and rank-ball information within one flat, as in 39 §4 (cluster Gershgorin).

### 5.4 The literal form of Conj 5.2 must be restated

**Proposition 5.4. Proved.** For every $p=2^t$ with $2t\le n$ and every $x\in\Lambda$, there is a family of $2p$ hyperplane states with $\kappa_\emptyset(\mathrm{span})\ge p^22^{-n}$.
*Proof.* The tensored gadget: $t$ disjoint coordinate pairs, each carrying $\{1,(-1)^{y_1y_2+y_1+y_2}\}$, whose span contains $\delta_0$ on the pair (27 §5b). The $2^t$ product phases, translated by $x$ (translation preserves Clifford phases), span a space $V$ containing $\delta_x^{(2t)}\otimes\mathbf 1^{(n-2t)}$, so $c_V(x)\ge2^{2t-n}$. Then $\kappa\ge\sup_{f\in V}\lvert f(x)\rvert^2/\lVert f\rVert^2=c_V(x)$ because $x\in\Lambda$. Pass to $2p$ hyperplane states by Prop 3.1. $\square$

For hyperplane states $\max_j\lVert\tau_j\rVert_{1,\Lambda}^2\le2N^22^{-n}$. So the literal right side of 43 Conj 5.2, $M\,\mathrm{polylog}\cdot\max c^2\cdot2^{o(T)}$, is $\le M\,\mathrm{polylog}\,2^{o(T)}\cdot2N^22^{-n}$. With $M=2p$, Prop 5.4 violates it once $M\ge CN^2\,\mathrm{polylog}\,2^{o(T)}$. Such $M$ are outside the program's range ($M\le n^{2+\epsilon}<N^2$ for $k\ge2$), so nothing is lost. But the conjecture should be stated in the form the program uses:

**Conjecture 5.2$'$ (restated).** For support-crowded families of $M\le n^{O(1)}$ pieces of dimension $>T$, $\kappa_U(\mathbf 1_{U^c}V_{\rm hi})\le CM\,\mathrm{polylog}(n)$, or at least worst-phase capture $<1-\delta^2$ unless $M\ge n^{2+\epsilon}$.

For pieces of codimension $\le c$ this is implied by $\Gamma_{M2^c}(h_0)\le CM\,\mathrm{polylog}/N$ (Thm 4.2), and its "at least" form by 47.1($\epsilon$) whenever $p^\epsilon\lesssim n$ at $p=M2^c$ (Thm 5.2).

## 6. What is left of (R$^{\ast\ast}$)

- **Bounded (even logarithmic) codimension is not a separate case.** Every family of near-full pieces lies in one single-flat cluster on the whole cube (Prop 3.2), and its worst-phase capture is at most one point capture at dimension $n-O(k\log n)$ (Thm 4.2), with or without low pieces (Thm 4.4). So (R$^{\ast\ast}$)'s first case **reduces to** route 39's single-scale Conj 2.5 (and contains every full-cube single-flat cluster, Prop 3.1), and in fact only its polynomial-scale weakening 47.1($\epsilon<1/2$) is needed for the program. Support-crowdedness, Kraft sums, codimension-2 intersections and Gauss factors on $H\cap H'$ play no role once one re-bases onto full-support phases.
- **Ill-conditioning is cheap and uninformative.** It occurs with $O(n)$ equal-dimension pieces (§2). Any argument through a presented Gram, a dimension ladder or pairwise Gauss factors is dead for hyperplanes.
- **The genuinely open configurations** in Conj 5.2 are:
  - (i) *multi-hull* arrangements: pieces of codimension $\le c$ inside several different flats $B_1,\dots,B_H$ of intermediate dimension. Each $V_h$ is a single-hull cluster (39 Cor 2.4(2), and Thm 4.2 inside $B_h$), but $V=\sum_hV_h$ is not an orthogonal sum. Bounding $\kappa(\sum V_h)$ needs cross-hull conditioning or a spatial split. This is round 23's drift/crowding question one level up, with hulls in place of pieces.
  - (ii) the *middle band*: pieces of dimension between $n^{1-2/k-\epsilon}$ and $n-\omega(\log n)$ that are not near-full in any small set of hulls.
- **Cheapest next tests.**
  1. Try to prove 47.1($\epsilon$) for some $\epsilon<1/2$ by mixing certificates inside one flat: split the $p$ forms into rank-clusters (39 §3–4), certify each cluster by a rank ball on a common coset subspace, and certify the clusters against each other by Gershgorin with Gauss factors $2^{-\mathrm{rd}/2}$. Prop 5.3 shows rank balls alone stop at $\epsilon=1/2$.
  2. Numerics (a successor of 27): the largest $p$ for which $\Gamma_p(h)>1/8$, for $h=8,\dots,14$, using 27's greedy/exchange `c1_c32g.py`. Its data (27 §5b: $2^h\Gamma_p(h)\le p^2$ observed for $h\le12$, $p\le32$, with equality only at the gadget) are consistent with 04 Conj 3.2, hence with 47.1($\epsilon$) for every $\epsilon$. But $h\le12$ cannot separate $\sqrt p$ from $\log p$ scaling, so a targeted search at fixed $p=h^2/4$ with $h$ as large as feasible is the useful experiment.
  3. Multi-hull with $H=2$: two hulls meeting in codimension $\ge2$, near-full pieces in each. This is the first case not reducible to one cluster.

## Hand-back

**Main results.**
1. **Refuted: (Q$_\lambda$), the $\lambda_{\min}$ form of 43 Question 2.5** (Prop 2.1, Cor 2.2, Proved). The $\Z_4$ double prefix ladder $\omega_j=(-i)^{x_1+\dots+x_{j-1}}i^{x_j}$ on two registers (the $K=HS$ image of 37's double Haar chain) gives $2m$ full-support states on $\F_2^{2m}$, or $4m$ hyperplane states on $\F_2^{2m+1}$, with $\lambda_{\min}=2^{-m}$ exactly. All pieces have the same dimension, and the hyperplane normals can be taken distinct (in complementary pairs).
   - Refutes 43's "$\lambda_{\min}\ge n^{-O(1)}$ modulo exact dependences" and 43's guess (iv) that exponential ill-conditioning needs a dimension ladder.
   - **Proves route 11's Conjecture:** $\mu$ independent phases on one common flat with $\lambda_{\min}=2^{-\mu/2}$.
   - Harmless after re-basing: $\kappa\le12(2m+1)N^22^{-(n-1)}$ (Prop 2.3, Proved).
2. **Proved: hyperplane families = full-support families** (Prop 3.1): $\mathcal K^{\rm full}(\lfloor M/2\rfloor)\le\mathcal K^{\rm hyp}(M)\le\mathcal K^{\rm full}(2M)$. Codimension-$c$ pieces lie in the span of $2^c$ full-support states with the same form (Lemma 3.0, Prop 3.2). The arrangement is invisible; normals become free characters; only the forms $\beta_j$ matter.
3. **Proved: coset lemma** (Thm 4.2, Cor 4.3). $\max_\sigma\mathrm{cap}\le\Gamma_{M2^c}(n-\lceil2\log_2N\rceil-1)$, with no factor $N$. **Mixed version** (Thm 4.4): low pieces (dimension $\le T$) plus near-full pieces give $\mathrm{cap}\le(\sqrt{MD(T)/N}+\sqrt{\Gamma_{M2^c}(n-T-O(\log(NM)))})^2$, using cosets chosen inside $U^c$. The same trick improves 04 Lemma 4.1 by a factor $D(d)$ inside any $d$-flat.
4. **Proved, unconditional classes** (Cor 5.1): near-full families with rank diameter $\le n-c-3\log_2N-O(1)$, or form span $t\lesssim n/(k\log_2n)$, have exponentially small worst-phase capture, for any $M\le\mathrm{poly}(n)$.
5. **Proved conditionally** (Thm 5.2), under the new **Conj 47.1($\epsilon$)**: $\Gamma_p(\lceil p^\epsilon\rceil)\le1/8$. It is true at $\epsilon=1$ (Warning) and implied by 39 Conj 2.5 and by 04 Conj 3.2.
   - Hyperplane-only families need $M\ge n^{1/\epsilon-o(1)}$.
   - The class "every piece of dimension $\le n^{1-2/k-\eta}$ or codimension $\le C\log n$" needs $\min(n^{(1/\epsilon-C)(1-o(1))},\Omega(n^{2+k\eta}))$ terms.
   - This is superquadratic once $\epsilon<1/(2+C)$.
6. **Proved: rank-certificate barrier** (Prop 5.3). 39 Lemma 3.1-type certificates cannot prove 47.1($\epsilon$) for $\epsilon<1/2$. Heuristically (Sketch) they reach $\epsilon=\tfrac12+o(1)$, i.e. hyperplane families up to $M\approx n^2/\log^2n$: **the quadratic wall reappears inside the single-flat Nikolskii problem.**
7. **Proved remark** (Prop 5.4): $\kappa\ge(M/2)^22^{-n}$ is attainable, so 43 Conj 5.2 in its literal form ($M\,\mathrm{polylog}\cdot\max c^2$) fails for $M\gg N^2\,\mathrm{polylog}\,2^{o(T)}$. Restate it as Conj 5.2$'$ ($\kappa_U\le CM\,\mathrm{polylog}$, or just capture $<1-\delta^2$ unless $M\ge n^{2+\epsilon}$). This is irrelevant at the program's $M$.

**Best exponent.** Unchanged unconditionally. Conditionally (47.1($\epsilon$), $\epsilon<1/(2+C)$), superquadratic on the class "dimension $\le n^{1-2/k-\eta}$ or codimension $\le C\log n$", which extends route 04's class.

**Next step.**
- Stop treating bounded-codimension arrangements as a separate residual. They are single-flat clusters on the cube, and only a **constant** point-capture bound at dimension $\approx n$ with $p\approx n^{2+\epsilon}$ phases is needed (47.1 with $\epsilon<1/2$).
- Attack 47.1($\epsilon<1/2$) with **mixed certificates**: rank-balls within rank-clusters plus Gauss-factor Gershgorin between clusters, on one coset subspace. Prop 5.3 says pure rank-balls stop at $1/2$.
- The truly open part of Conj 5.2 is (i) **multi-hull** arrangements (near-full pieces in several intermediate flats; the first test is two hulls) and (ii) the middle dimension band.

**Needs from other routes.**
- A referee for Prop 2.1 / Cor 2.2 (a short direct computation), Thm 4.2 / 4.4 (a disjoint-coset argument plus 39 Lemma 1.2 and 37 Thm 1.3), and Prop 5.3 (a first-moment count).
- Route 39: is Thm 2.3 fine with $h_0=\lceil p^\epsilon\rceil$ growing with $p$? It is stated for fixed $N$ and any $h_0\ge3$, so I believe yes.
- Numerics (successor of 27): $\max_p\{\Gamma_p(h)>1/8\}$ at $p\approx h^2/4$ for $h$ as large as feasible. This tests whether 47.1 holds at $\epsilon=1/2$ or even at $\log$ scale.
- The REPORT should record that (Q$_\lambda$) is refuted and that "ill-conditioned after every re-basing" must be read as $\kappa$ (or $\Gamma$), never as a presented $\lambda_{\min}$.
