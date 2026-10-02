# 56 — Referee report on 55-schur.md

Status: DONE (2026-09-28). No Wrong verdict on any theorem, lemma or proposition. Theorem 1.2, Cor 1.3, Lemma 2.1, Prop 4.1, Lemma 4.3, Prop 4.4, Cor 4.5, Prop 3.1 and the bookkeeping are Correct (some after wording fixes). Wrong side remarks: "RM(k,L) has $2^{L-L/k}$ weights" at $k=2$, and the "average weight $\gtrsim c^{1/2}/L$" shape bullet. Gap: "$c=2^{o(L)}$". See Hand-back.

Verdict scale: Correct / Correct after fixes / Gap / Wrong. Context read: 00-brief, REPORT (top), 49-tiling, 54-referee-49.

## 1. Priority (1): Theorem 1.2, Cor 1.3, the $R_d$ family

**Lemma 1.1 (Delsarte, linear-code form): Correct.**
- $\mathrm{dist}(x,c)=\sum_i(x_i+c_i-2c_ix_i)$ is affine in $x$, so $F_c(x)=\prod_{j\le s}(w_j-\mathrm{dist}(x,c))$ is a real polynomial of degree $\le s$. Multilinearising ($x_i^2=x_i$) keeps the degree $\le s$, so $F_c$ lies in a space of dimension $D_s(\ell)$.
- $F_c(c')=0$ for $c'\ne c$ because $\mathrm{dist}(c,c')=\mathrm{wt}(c+c')$ is a nonzero weight, and $F_c(c)=\prod_jw_j\ne0$ because every $w_j\ge1$. Triangularity gives independence.
- Linearity is used only to identify the distance set with the weight set. The argument is the usual $s$-distance bound for arbitrary codes.

**Theorem 1.2: Correct.** Checks:
- The nonzero weights are multiples of $2^e$ in $[2^e,\ell]$, so $s\le\lfloor\ell/2^e\rfloor$.
- $D_s(\ell)\le(\mathrm e\ell/s)^s$ holds for $1\le s\le\ell$. The map $s\mapsto s\ln(\mathrm e\ell/s)$ has derivative $\ln(\ell/s)\ge0$, so it is increasing on $[1,\ell]$. Replacing $\lfloor\ell/2^e\rfloor$ by $\ell/2^e$ is therefore legitimate, and $\log_2D_s(\ell)\le(\ell/2^e)(e+\log_2\mathrm e)$ with $\log_2\mathrm e=1.4427$.
- The hypothesis $2^e\le\ell/2$ is not needed for the estimate; $s\le\ell$ is enough. Nit: write $D_{\lfloor\ell/2^e\rfloor}$ in the display.
- **Projectivity and $\mathbf 1\in C$ are indeed unnecessary.** The proof sees only the weight set. Repeated coordinates and zero coordinates are allowed; $\ell$ is then the full length including repeats. This is exactly what Prop 3.1 (multiset version) uses.
- Numerical sanity check: $\ell=64$, $e=4$. Then $\log_2D_4(64)=\log_2679121\approx19.4$, the stated bound is $21.8$, and the $\mathrm{RM}(1,5)$-sum value is $12$.
- Small $e$: the bound beats the trivial $\dim C\le\ell/2$ (self-orthogonality, valid for $e\ge2$) only when $e\ge4$ ($e+1.443<2^{e-1}$). Irrelevant in the regime $L\to\infty$, but the paper version should say so.
- Translation to 49b ($e=L-1$, $\ell/2^e=2c$): $\dim C_Q\le2c(L-1+1.443)=2c(L+0.443)$. The $\mathrm{RM}(1,L)$-sum value is $c(L+1)$ (disjoint affinely independent $L$-flats). The ratio tends to $2$. **Correct.**

**Cor 1.3: Correct.**
- $\delta+1=\dim C_Q\le2c(L+0.443)$ gives $\lvert Q\rvert\ge2^L(\delta+1)/(2L+0.886)$, and $0.886<0.9$.
- $Q\supseteq\{e_1,\dots,e_n\}$ gives $\delta\ge n-1$, so $\lvert Q\rvert\ge2^Ln/(2L+1)$.
- **Tightness example: Correct.** The affine span of $e_{i_0},\dots,e_{i_L}$ is the set of odd-weight vectors supported on that block, an $L$-flat. Flats for disjoint blocks are disjoint (nonzero supports in different blocks), and a disjoint union of $L$-flats is $2^L$-divisible. So $\lvert Q\rvert=2^Ln/(L+1)$.
- **"Q4.3 as stated is Refuted when $L\gg\mathrm{polylog}(n)$": Correct**, but this is the literal-normalisation issue 54 already flagged: Q4.3 is stronger than Question 1.3 only when $\lvert Q\rvert$ is superpolynomial (here $L=\sqrt n$). Question 1.3 at $k=1$ (with $D_1(\log_2\lvert Q\rvert)\ge L+1$) is now **proved** with constant $2$ by Theorem 1.2 plus Lemma 5.1. That is the useful statement; I suggest 55 phrase the hand-back as "Question 1.3 is proved at $k=1$" rather than leading with the refutation.

**Consequence for products (49b §6.7): Correct after a fix.**
- The inequality $c\,D_3(L)\ge0.56\,\beta^3$ (asymptotic in $L_1$; e.g. only about $0.30\beta^3$ at $L_1=1$) compares $c\,D_3(L)$ with the $\beta^3$ transversal points only. It is a lower bound on the conjectured budget, not an upper bound on what the product achieves.
- To conclude "cannot beat Conj 5.5 by more than a constant" one needs an upper bound on the product side. Two easy fixes:
  - (layer count) $\lvert Q_1^3\cap\Lambda_3\rvert\le\binom{3\beta}3\le4.5\beta^3$;
  - (Schur power, which is what Conj 5.5 is about) $E_3(Q_1^3)\subseteq\sum_{a+b+c'\le3}E_a(Q_1)\otimes E_b(Q_1)\otimes E_{c'}(Q_1)$ and $h_{Q_1}(j)\le\binom{h_{Q_1}(1)}{\le j}\le(2c_1(L_1+0.45))^j$. Hence $h_Q(3)=O(c_1^3L_1^3)=O(c\,D_3(L))$, using $c_1\ge1$.
- With either fix the conclusion holds. It is correctly marked as one-way.

**$R_d$ family: Correct.**
- $\hat{\mathbf 1}_{R_d}(\xi)=1+(d-2w)+(-1)^w$ for $\lvert\xi\rvert=w$. For $w$ even this is $d+2-2w\in4\Z$; for $w$ odd it is $d-2w\equiv2-2\equiv0\pmod4$. So $R_d$ is $4$-divisible for $d\equiv2\pmod4$. It is not $8$-divisible: $w=0$ and $w=2$ give values differing by $4$.
- Affine dimension $d$, so $\dim C=d+1=4c-1$, versus $3c$ for $\mathrm{RM}(1,2)$-sums. It is within Theorem 1.2 ($2c\cdot2.443=4.89c$).
- **Useful identification (referee):** the unique affine dependency of $R_d$ is the whole set, so $C_{R_d}=\{0,\mathbf 1\}^\perp$ is the **even-weight code** of length $d+2$. So $R_d$ is just the projective incarnation of the even-weight code. This is the precise reason Liu's conjecture needs $e\ge2$: at $e=1$ the maximum is $\ell-1$, not $3\ell/4$.
- $R_6$ is 49b's 8-point set. Correct.

## 2. Priority (2): Lemma 2.1 and Cor 2.2

**Lemma 2.1: Correct.**
- On $\{0,1\}^d$, $(-1)^{p}=\prod_i(-1)^{m_i}=\prod_i(1-2m_i)=\sum_I(-2)^{\lvert I\rvert}x^{T_I}$. This includes the case where $p$ has a constant monomial ($T=\emptyset$).
- $\sum_{q\in Q}x^{T}(q)=u_Q(T)\in2^{\max(0,L-\lvert T\rvert)}\Z$ by 49b Lemma 4.1. That lemma is valid in any linear coordinates, and for integer functions.
- Valuation for $\lvert I\rvert=s\ge1$: at least $s+\max(0,L-ks)$. If $ks\ge L$ it is $\ge s\ge\lceil L/k\rceil$. If $ks<L$ it is $L-(k-1)s>L/k$, and being an integer it is $\ge\lceil L/k\rceil$ (strictly, $\ge\lfloor L/k\rfloor+1$). $I=\emptyset$ gives $\lvert Q\rvert\in2^L\Z$.
- Weights $(\lvert Q\rvert-\sum(-1)^p)/2\in2^{\lceil L/k\rceil-1}\Z$.
- It is sharp on a single flat (McEliece: $\mathrm{RM}(k,L)$ is exactly $2^{\lceil L/k\rceil-1}$-divisible).

**Cor 2.2: Correct.** $\ell/2^{e_k}=2c\,2^{L-\lceil L/k\rceil}$ and $e_k+1.443=\lceil L/k\rceil+0.443$.

**The remark "RM(k,L) has $\approx2^{L-L/k}$ distinct weights": Wrong at $k=2$ (harmless).**
- By Sloane–Berlekamp / Dickson, the weights of $\mathrm{RM}(2,L)$ are $0$, $2^L$, $2^{L-1}$ and $2^{L-1}\pm2^{L-1-h}$ for $1\le h\le\lfloor L/2\rfloor$. That is $O(L)$ distinct weights, not $2^{L/2}$.
- In fact Delsarte applied to $\mathrm{RM}(2,L)$ itself gives $\log_2D_{O(L)}(2^L)=O(L^2)$, the right order.
- So the loss is not in Delsarte's distinct-weight counting. It is in bounding the number of distinct weights by **divisibility alone**. The moral should read: "divisibility-only weight counting is the wrong tool for $k\ge2$". (For $k\ge3$ I do not know the weight count of $\mathrm{RM}(k,L)$; the claim is at best unverified there.)
- Nothing downstream depends on this.

## 3. Priority (3): exponent bookkeeping (§2 end, §4, Target 4.2)

**§2 bookkeeping ($\gamma$ form): Correct.**
- $N\lesssim h\le c\,2^{\gamma L}\,\mathrm{polylog}$, with $c\le1+s\le M+1$ and $2^L\in[2\lvert P\rvert,4\lvert P\rvert)$. So $M\gtrsim N/\lvert P\rvert^\gamma$.
- In the relevant regime $\lvert P\rvert\lesssim N^2/M$ this gives $M^{1-\gamma}\gtrsim N^{1-2\gamma}$, so $M\gtrsim n^{k(1-2\gamma)/(1-\gamma)}$.
- $k(1-2\gamma)/(1-\gamma)>2$ iff $\gamma<(k-2)/(2k-2)$. This is $1/4$ at $k=3$ and $3/8$ at $k=5$. Correct.

**§4 bookkeeping ($\alpha$ form): Correct after wording fixes.**
- From $N\lesssim h_Q(k)\le(M+1)^\alpha\,\mathrm{polylog}(\ell)$ we get $M\gtrsim N^{1/\alpha}/\mathrm{polylog}=n^{k/\alpha}/\mathrm{polylog}$. So superquadratic iff $\alpha<k/2$. Correct.
- Prop 4.1 gives $\alpha=k$, and Conj 5.5 is $\alpha=1$. Correct.
- **Wording 1.** "This does not even need the polynomial pocket regime" contradicts the hypothesis $\ell\le\mathrm{poly}(n)$, since $\ell\approx(1+s)\lvert P\rvert$. What is true: it does not need the *relevant regime* $\lvert P\rvert\lesssim N^2/M$. It works for every pocket with $\lvert P\rvert\le2^{\mathrm{polylog}(n)}$, provided the hypothesis is stated for such $\ell$.
- **Wording 2 (scope).** "$M$" here is the **number of tiles** in the disjoint-tiling instance of 43 Conj 6.5, with a pocket holding $\Theta(N)$ layer points. It is not $\chi_\delta$. A superquadratic tile bound rules out the tiling family of counterexamples to 41 Conj 4.7 (via 43 Prop 6.1). Any consequence for $\chi_\delta(D^n_k)$ goes through the 43/41/37 chain, which I did not re-referee. "What the programme needs" should read "what the tiling route needs".
- **"$k=2$ can never give superquadratic": Correct but vacuous.** $\chi(D^n_2)\le\binom n2$ trivially, so no method gives a superquadratic bound at $k=2$. The observation $\alpha\ge1=k/2$ is consistent with this.
- **Schur-product inequalities: Correct.** $C^{*(a+b)}$ is spanned by $u*v$ with $u\in C^{*a}$, $v\in C^{*b}$, so $h(a+b)\le h(a)h(b)$. Assuming $h(1),h(2)\le c\,\mathrm{polylog}$, this gives $h(3)\lesssim c^2$ and $h(5)\lesssim c^3$, which miss $3/2$ and $5/2$.
  - Side remark (referee): the same inequalities give $h(4)\le h(2)^2\lesssim c^2=c^{4/2}$, exactly the quadratic borderline at $k=4$. So a $k=2$ Conj 5.5 would make $k=4$ tight-but-not-superquadratic, consistent with the brief's $k\in\{3,5\}$ focus.
- **Target 4.2** is correctly labelled Conjecture, and it is indeed implied by Conj 5.5. No counterexample is known to me (see §6 below for what a counterexample must look like).

## 4. Priority (4): Prop 4.1, Lemma 4.3, Prop 4.4, Cor 4.5

**Prop 4.1: Correct.** $h_Q(k)\le\binom{\dim C-1}{\le k}=D_k(\delta)$ (54 checked this). With $\delta\le2c(L+0.443)$ we get $D_k(2cL')\le(2c)^kD_k(L')(1+O(k^2/L'))$. The error factor is right: $\binom{aL}j/\binom Lj=\prod_{i<j}\big(a+(a-1)i/(L-i)\big)\le a^j\exp(\sum_{i<j}i/(L-i))$. Note the ratio is $\ge a^j$, so the $1+O(k^2/L)$ really is needed. "$M\gtrsim N^{1/k}/L$" follows.

**Lemma 4.3 (flag recursion): Correct.**
- Codewords are idempotent under $*$, so $E_k(Q)$ is spanned by products of $\le k$ distinct elements of the basis $\{1,a_1,\dots,a_\delta\}$.
- A product containing $a_i$ is $a_i*f$ with $f\in E_{k-1}(Q)$. The map $a_i*E_{k-1}(Q)\to E_{k-1}(Q_i)$, $a_i*f\mapsto f\vert_{Q_i}$, is well defined and bijective: $a_i*f$ is $f\vert_{Q_i}$ extended by $0$, and $E_{k-1}(Q)\vert_{Q_i}=E_{k-1}(Q_i)$.
- $Q_i=Q\cap\{a_i=1\}$ is $2^{L-1}$-divisible: $\hat{\mathbf 1}_{Q_i}(\xi)=\tfrac12(\hat{\mathbf 1}_Q(\xi)\pm\hat{\mathbf 1}_Q(\xi+\eta))$.
- The only product containing no $a_i$ is $1$. So the first term can be replaced by $1$, i.e. $h_Q(k)\le1+\sum_ih_{Q_i}(k-1)$; as stated it is weaker but true.
- A genuine flag version (assign each product to its smallest index $i$) gives $h_Q(k)\le1+\sum_ih_{Q\cap\{a_i=1,a_j=0\ (j<i)\}}(k-1)$. The pieces are then disjoint, but they are only $2^{L-i}$-divisible. That may be what the name intends; it is not what is stated.

**Prop 4.4 (shadow bound): Correct.**
- $x^S\vert_Q$, $\lvert S\rvert\le k$, span $E_k(Q)$ in any affine coordinates on $\mathrm{aff}(Q)$. Divisibility is intrinsic to the affine hull (54, Dictionary), so Lemma 4.1 applies in these coordinates.
- $u_Q(S)>0$ forces $u_Q(S)\ge2^{L-\lvert S\rvert}$ (trivially so for $\lvert S\rvert\ge L$).
- Double counting: $\#\{S:\lvert S\rvert=j,\ u_Q(S)>0\}\le2^{j-L}\sum_{S}u_Q(S)=2^{j-L}\sum_q\binom{\lvert q\rvert}j$.
- The low-weight corollary $h\le c\sum_{j\le k}2^j\binom wj\le c\,2^kD_k(w)$ is right.

**$R_d$ in weight-$\le2$ coordinates: Correct.**
- The points $0,e_1,e_1+e_2,\dots,e_{d-1}+e_d,e_d$ satisfy: the $d$ vectors $e_1,e_1+e_2,\dots,e_{d-1}+e_d$ are independent (triangular), and the sum of all $d+1$ nonzero points is $0$. So the affine dependency space is spanned by the whole set.
- Two projective point sets with the same code (up to coordinate order) are affinely equivalent. Both codes here are $\{0,\mathbf 1\}^\perp$.
- Prop 4.4 then gives $h\le c+d+(d-1)=O(c)$ for $k\ge2$.

**Cor 4.5: Correct.** $Q\subseteq\bigcup Q_i$ makes $E_k(Q)\to\bigoplus_iE_k(Q_i)$ injective. $Q\cap V$ is $2^{L-j}$-divisible for $V$ of codimension $j$ (49 Lemma 1.1(b) argument). Then apply Prop 4.4 on each piece. Nit: Lemma 5.2 is a special case only **up to the factor $2^k$** (a flat $F\subseteq Q$ of dimension $L_i$ has weights $\le L_i$ in its own coordinates, so Prop 4.4 gives $2^kD_k(L_i)$, not $D_k(L_i)$). The reformulation "Conj 5.5 follows from a sparse-decomposition statement" is correct, and close to tautological. Its value is the explicit form of the cost.

## 5. Priority (5): integer $g$ (55 §3)

**Prop 3.1 ($g\ge0$): Correct.**
- The column multiset has length $\lVert g\rVert_1=\hat g(0)\in2^L\Z$. The word of the affine function $\xi\cdot x+b$ has weight $\sum_xg(x)[\xi\cdot x+b=1]=(\lVert g\rVert_1\mp\hat g(\xi))/2\in2^{L-1}\Z$.
- Theorem 1.2 tolerates repeated columns (see §1). So $\dim C_g=1+\dim\mathrm{aff}(R)\le2c(L+0.443)$ with $c=\lVert g\rVert_1/2^L$.
- Repeated coordinates do not change the rank, so $\dim C_g^{*k}=h_R(k)$.
- Lemma 2.1 uses only $u_g(T)=\sum_{x\supseteq T}g(x)\in2^{L-\lvert T\rvert}\Z$. The 49 Lemma 4.1 identity $\hat g(\xi)=\sum_{S\subseteq\xi}(-2)^{\lvert S\rvert}u_g(S)$ and its Möbius inversion hold for any integer $g$.
- Lemma 5.1 gives $\lvert P\cap\Lambda_k\rvert\le h_R(k)$ since $P\subseteq R$.
- **Caveat to add.** For the tiling bookkeeping one also needs $c\lesssim M$, i.e. $\lVert g\rVert_1\lesssim M2^L$. This holds when $g=\mathbf 1_P+\sum(\text{small-flat indicators})$ with nonnegative coefficients. It is not automatic for a general $g\ge0$ produced by 43's identity, and should be stated as a hypothesis.

**Signed $g$: Correct (obstruction and reduction), Conjecture correctly labelled.**
- Obstruction: $g=\mathbf 1_A-\mathbf 1_B$ with the affine form equal to $1$ on $A\cup B$ gives a nonzero word of signed weight $2^L-2^L=0$. Correct. This only breaks the proof: the signed statement itself is not refuted, and 55 does not claim it is.
- Reduction: $R'=\{g\text{ odd}\}\supseteq P$ (since $g=1$ on $P$), $u_{R'}(S)\equiv u_g(S)\equiv0\pmod2$ for $\lvert S\rvert<L$, so $\mathbf 1_{R'}\perp\mathrm{RM}(L-1,d)$, i.e. $\mathbf 1_{R'}\in\mathrm{RM}(d-L,d)$. $\lvert R'\rvert\le\lVert g\rVert_1$. Correct, and the parity version of Conj 5.5 at $R'$ implies the signed case. This answers 54's request (§0) in reduced form.
- **Referee data on the parity version at $k=1$** (Sketch, from standard facts):
  - $L=2$: parity means $\lvert R\rvert$ even and $\sum_{r\in R}r=0$. $R_d$ works for **every** even $d$, not only $d\equiv2\pmod4$. It gives $\dim C=d+1\approx4c$ with $c=\lvert R\rvert/4$. Fine.
  - $L=3$: parity means $\mathrm{wt}(a*b)$ even for all $a,b\in C_R$, i.e. $C_R$ is self-orthogonal. So $\dim C_R\le\ell/2=4c=c(L+1)$, which is **tight**, with no factor 2.
  - $L=4$: parity means $C_R^{*2}\perp C_R$, so $\dim C_R+\dim C_R^{*2}\le\ell$. A Kneser-type lower bound $\dim C^{*2}\ge\min(\ell,2\dim C-1)$ (Mirandola–Zémor; recalled, and it needs their non-degeneracy hypothesis) would give $\dim C_R\lesssim\ell/3=5.33c$, versus $5c$.
  - General $L$: the same idea gives only $\dim C\lesssim\ell/(L-1)$, which is exponential in $L$. So the $k=1$ parity version is genuinely open for large $L$, as 55 says.

## 6. Priority (6): the "low-weight coordinates" refutation and the §5 families

**Refutation of "low-weight coordinates" (Sketch): Correct after small fixes.**
- Disjointness: two random $L$-flats in $\F_2^\delta$ meet with probability $\lesssim2^{2L-\delta}$. With $\delta=cL/10$ and $c\ge100$, a union bound over $c^2$ pairs shows the union is disjoint, hence $2^L$-divisible, w.h.p. This should be said, since a union of overlapping flats need not be divisible.
- If all points of $v_a+U_a$ have weight $\le w$ in some affine coordinates, then $U_a$ has weights $\le2w$, and the mean weight $\lvert\mathrm{supp}\,U_a\rvert/2$ gives $\lvert\mathrm{supp}\,U_a\rvert\le4w$. Correct.
- For a fixed linear change of basis, the probability that a random $L$-subspace lies in a given $4w$-dimensional subspace is $\approx2^{-L(\delta-4w)}$. There are $\binom\delta{4w}$ coordinate subspaces and at most $2^{\delta^2}$ linear maps (translations do not move $U_a$).
- The exponent is $\delta^2+c[4w\log_2\delta-L(\delta-4w)]=\delta^2-10\delta^2+O(\delta w(1+\log\delta/L))$. The extra "$+10\delta L$" in 55 is not needed, but it is harmless for $c\ge100$ ($10\delta L=cL^2\le\delta^2$).
- So some point has weight $\Omega(\delta/(1+\log\delta/L))$. This refutes the conjecture as stated (max weight $\le L\,\mathrm{polylog}$).
- **Fix to "typical weights must be $\Omega(\delta)$".** As written, the argument controls the maximum weight only. The typical-weight version does follow, with one more step: apply the bound to each flat separately (union bound over the $2^c$ subsets of "good" flats), and use that the mean weight on a coset $v_a+U_a$ is $\ge\lvert\mathrm{supp}\,U_a\rvert/2>2w$ for every bad flat. Then most flats have mean weight $\Omega(\delta/\log)$.
- **Moral paragraph: Correct after a fix.** "Covering alone fails on the 8-point set and on $R_d$" is inaccurate at $L=2$. $R_d$ is covered by $(d+2)/2$ lines, and Lemma 5.2 gives $h\le d+2=4c$, which is fine. What is true is that $R_d$ contains no flat of dimension $\ge2$ ($d\ge6$: the only affine dependency has size $d+2>4$). So covering by flats of dimension $\approx L$ fails there, and it would be a real failure for any analogue with $L\to\infty$.

**§5 families.**
- **Item 1 (fixed $L$): Correct**, with a Gap in the concluding sentence (see "necessary shape" below). Golay: $e=2$, $L=3$, $\ell=24$, $c=3$; projective (dual distance $8$) and $\mathbf 1\in C$. The claim about its Schur square is correctly flagged unverified; it does not matter because $h\le\ell$.
- **Item 2 (products with cubes): Correct.** Every function on $A\times\F_2^t$ is uniquely $\sum_Ty^Tf_T(x)$, and degree $\le k$ means $f_T\in E_{k-\lvert T\rvert}(A)$ independently for each $T$, so $E_k(A\times\F_2^t)\cong\bigoplus_Ty^TE_{k-\lvert T\rvert}(A)$. The divisibility of $A\times\F_2^t$ is exactly $L_A+t$, since $\hat{\mathbf 1}=\hat{\mathbf 1}_A\cdot2^t\delta_0$. $Q_8^t$ ($c=2^t$) is hopeless: $h\le D_3(6t)$. Correct.
- **Item 3 ($\mathrm{RM}(r,m)$ / Veronese): Correct.** McEliece divisibility is exact, so $L=\lceil m/r\rceil$ and $h(3)=D_{3r}(m)$.
- **Item 4 (Gold graphs): Correct.** For $m$ odd the Walsh values of $\mathrm{Tr}(bx^3)$, $b\ne0$, are $0,\pm2^{(m+1)/2}$. The bound can be sharpened to $h(3)\le D_6(m)$, since coordinates are quadratic in $x$.
- **Item 5 (bounded-rank quadratic graphs): Correct, and the Sketch can be upgraded to Proved with a one-line argument that needs no classification.** $Q=\{(x,F(x))\}$ with $F$ quadratic is the injective image of $\F_2^m$ under a degree-2 map. So every degree-$\le k$ polynomial in the coordinates of $Q$ is a degree-$\le2k$ function of $x$, and $h_Q(k)\le D_{2k}(m)=D_{2k}(\log_2\ell)=\mathrm{polylog}(\ell)$, whatever the ranks. (The same one-liner covers item 4, and every graph of a degree-$\rho$ map: $h\le D_{\rho k}(\log_2\ell)$.) As an aside, the recalled dichotomy is slightly off: for alternating forms of rank $\le2t$ the second compression type is "forms on a $(2t+1)$-dimensional space", not "$2t$ variables" (e.g. $\Lambda^2$ of a 3-space has rank $\le2$). Moot given the one-liner.
- **Item 6 (unions of flats): Correct for disjoint unions and sunflowers; the phrase "in any position" is an overclaim.**
  - Sunflower check: $\mathbf 1_Q=\sum_i\mathbf 1_{F_i}-(m-1)\mathbf 1_K$ with $m-1=2^{L-w}$, so $\hat{\mathbf 1}_Q\in2^L\Z$. And $\lvert Q\rvert=m(2^L-2^w)+2^w=2^{2L-w}$, so $c=2^{L-w}$. Correct.
  - Every set is a union of $0$-flats, so "unions of flats in any position" is vacuous as a class. The cover bound helps only when $\#\text{flats}\cdot D_k(\dim)\lesssim c^{3/2-\epsilon}$. "Heavily overlapping unions" is anecdotal and should be labelled so.
- **Item 7 (twisted fibrations): Correct.**
  - $\hat{\mathbf 1}_Q(\sigma,\eta)=2^{L-t}\hat g_\eta(\sigma)$ gives the stated criterion.
  - $S=\F_2^t$: $\sum_\sigma(\hat g_\eta(\sigma)/2^t)^2=2^{-t}\sum g_\eta^2\le1$, with integer terms. So $g_\eta\in\{0,\pm\chi_\sigma\}$. Then for each $\eta$ either all fibres are $\perp\eta$ or none are, so all directions coincide, and $o_s$ is affine mod the direction. So $Q$ is an $L$-flat.
  - $S=R_d$: $\hat g_\eta\in4\Z$ implies that $T=\{s:\eta\perp\mathrm{dir}\,W_s\}$ has $\mathbf 1_T\in\mathrm{RM}(d-2,d)$, i.e. $T$ is an affine dependency of $R_d$, so $T\in\{\emptyset,R_d\}$. Then all fibres are parallel, and $Q=\{(s,o_s)\}+(0\times W)$ is a product of a $(d+2)$-point base with a cube. Correct, and it obeys by item 2.
  - $t=1$: here $t$ denotes the fibre codimension, not $\dim S$; the notation should make that explicit. The cover by $2c$ flats of dimension $L-1$ is correct.
- **Item 8: Correct after a scope fix.** It is proved for sets inside a Hamming ball of radius $w\ge3$: $L\le w$, $c\ge D_w(d)/2^w$, and $h\le D_3(d)\ll c^{3/2}$. "Symmetric" sets in general are not covered: $\F_2^d$ and the even-weight code are symmetric with $L\approx d$. Low-plus-co-low unions rest on 49's Sketch. **Referee addition (Proved): down-closed sets obey Conj 5.5 outright.** A down-closed $Q$ with a point of weight $w$ contains the $2^w$-point subcube below it, so every weight is $\le\log_2\lvert Q\rvert$. Prop 4.4 in the given coordinates then gives $h_Q(k)\le c\,2^kD_k(\log_2\ell)$.

**"Necessary shape of a counterexample to Target 4.2": Correct after fixes (two bullets have gaps).**
- "$L\to\infty$": Correct. From $h\le\ell=c2^L$ and $h\ge c^{3/2-\epsilon}$ we get $2^L\ge c^{1/2-\epsilon}$, so $L\ge(1/2-\epsilon)\log_2c\to\infty$.
- **"$c=2^{o(L)}$": Gap.** Nothing in 55 forces it. The item-1 argument gives only $c\le2^{(2+O(\epsilon))L}$. Families with $c=2^{\Theta(L)}$ (items 3, 4) happen to have $\alpha\approx0$, but for a structural reason (small ambient dimension), not as a general principle. The same applies to the last sentence of item 1 ("only families with $L\to\infty$ and $c=2^{o(L)}$ can matter"). It should read $c\le2^{(2+o(1))L}$.
- "$\delta\ge c^{1/2}$": Correct up to $c^{-\epsilon/3}$ and polylog, from $h\le D_3(\delta)$.
- "No cover by $\ll c^{3/2}/L^3$ flats of dimension $O(L)$": Correct (Lemma 5.2).
- **"Average weight $\gtrsim c^{1/2}/L$ in every coordinate system": Wrong as stated.** Prop 4.4 gives $h\le8c\,\mathbb E_{q\in Q}D_3(\lvert q\rvert)$. So a counterexample needs $\mathbb E_q\binom{\lvert q\rvert}3\gtrsim c^{1/2}$, i.e. a cubic-mean weight $\gtrsim c^{1/6}$. It does not need an average weight $\gtrsim c^{1/2}/L$: a few heavy points can carry the cubic mean (54 made the same point about 49 §6(b)).
- **"Not a product with a cube of dimension $\ge\log L$": the argument cited does not give it, but a better one does.** Item 2 only disposes of products whose base has $L_A=O(\log L)$, i.e. cubes of dimension $\ge L-O(\log L)$. The correct statement is a WLOG reduction. $h_{A\times\F_2^t}(3)\le D_3(t)\,h_A(3)$ (since $h_A(j)\le h_A(3)$ for $j\le3$, as $\mathbf 1\in C$), and $c_{A\times\F_2^t}=c_A$. So $A\times\F_2^t$ is a counterexample only if $A$ is one, up to a factor $\mathrm{poly}(L)$. One may therefore assume $Q$ is not a product with any cube.
- "Not a twisted fibration over a flat": Correct (item 7).

**Literature (§5 end).** I could not verify (ii) Liu or (vi) with the tools allowed; both remain **unverified**. (i) Ward's criterion is consistent with the inclusion–exclusion identity $\mathrm{wt}(\sum_ig_i)=\sum_{\emptyset\ne I}(-2)^{\lvert I\rvert-1}\mathrm{wt}(\prod_{i\in I}g_i)$, which is 49 Lemma 4.1 in code form, so it is at least internally consistent. Theorem 1.2 does not depend on any cited literature.

## Hand-back

**Verdicts.**

| Item | Verdict |
|---|---|
| Lemma 1.1 (Delsarte $s$-distance, linear form) | Correct |
| Theorem 1.2: $\dim C\le(\ell/2^e)(e+1.443)$ | Correct. Entropy estimate and constant right; projectivity, $\mathbf 1\in C$ and $2^e\le\ell/2$ all unnecessary; beats the trivial $\ell/2$ only for $e\ge4$ |
| Cor 1.3 (49b Q4.3 in the form $\lvert Q\rvert\ge2^Ln/(2L+1)$), tightness example | Correct. So Question 1.3 is proved at $k=1$ with constant 2 |
| "Q4.3 as literally stated is Refuted for $L\gg\mathrm{polylog}$" | Correct, but only a normalisation issue (superpolynomial $\lvert Q\rvert$; already noted by 54) |
| Product-of-gadgets consequence | Correct after fix: add an upper bound on the product side ($\binom{3\beta}3$, or $h_Q(3)=O(c_1^3L_1^3)$ via tensor Schur powers) |
| $R_d$ family ($4$-divisible, $\dim C=d+1\approx4c$) | Correct. Referee note: $C_{R_d}$ is the even-weight code |
| Lemma 2.1 ($C^{*k}$ is $2^{\lceil L/k\rceil-1}$-divisible) | Correct |
| Cor 2.2 | Correct |
| "RM(k,L) has $\approx2^{L-L/k}$ distinct weights" | Wrong at $k=2$ ($\mathrm{RM}(2,L)$ has $O(L)$ weights); harmless. The loss is divisibility-only weight counting, not Delsarte |
| §2 $\gamma$-bookkeeping ($\gamma<1/4$ at $k=3$, $\gamma<3/8$ at $k=5$) | Correct |
| §4 $\alpha$-bookkeeping ($M\ge n^{k/\alpha}$; superquadratic iff $\alpha<k/2$) | Correct after wording fixes: $M$ is a tile count, not $\chi_\delta$; "no polynomial-pocket regime needed" should be "no relevant-regime assumption, pockets up to $2^{\mathrm{polylog}}$" |
| "$k=2$ can never give superquadratic" | Correct but vacuous ($\chi(D^n_2)\le\binom n2$) |
| Prop 4.1, Schur-product inequality remark | Correct |
| Lemma 4.3 (flag recursion) | Correct (first term can be $1$) |
| Prop 4.4 (shadow bound) and the $R_d$ coordinates | Correct |
| Cor 4.5 | Correct (Lemma 5.2 is a special case only up to $2^k$) |
| Prop 3.1 ($g\ge0$) | Correct; add the hypothesis $\lVert g\rVert_1\lesssim M2^L$ for the tiling use |
| Signed $g$: obstruction and reduction to the parity version | Correct; parity version correctly Conjecture (referee: true and tight at $L=3$, via self-orthogonality) |
| Refutation of "low-weight coordinates" | Correct after small fixes (state disjointness w.h.p.; "typical" needs the per-flat mean-weight step, supplied above) |
| "Covering alone fails on $R_d$" | Inaccurate at $L=2$ (lines cover $R_d$ at cost $4c$); true for flats of dimension $\ge2$ |
| §5 items 1–4, 7 | Correct |
| Item 5 | Correct, upgradable to Proved without the rank classification: graphs of quadratic maps have $h\le D_{2k}(\log_2\ell)$ |
| Item 6 | Correct for disjoint unions and sunflowers; "any position" is an overclaim |
| Item 8 | Correct for sets in a Hamming ball; not for general symmetric sets. Referee: down-closed sets satisfy Conj 5.5 via Prop 4.4 |
| Necessary shape: "$c=2^{o(L)}$" | Gap (only $c\le2^{(2+o(1))L}$ follows) |
| Necessary shape: "average weight $\gtrsim c^{1/2}/L$" | Wrong as stated; correct form $\mathbb E_q\binom{\lvert q\rvert}3\gtrsim c^{1/2}$ |
| Necessary shape: "not a product with a cube of dim $\ge\log L$" | Correct after fix: it is a WLOG reduction ($h_{A\times\F_2^t}(3)\le D_3(t)h_A(3)$, same $c$), not a consequence of item 2 |
| Literature (ii), (vi) | Unverified (no web access under the tool rule) |

**No Wrong verdict on any theorem, lemma or proposition.** The two Wrong items are side remarks with no downstream use.

**Main results of 55 that stand (Proved):**
- Theorem 1.2: the $k=1$ case of Conj 5.5 with constant 2. It proves 49 Question 1.3 at $k=1$ and settles 49b Q4.3 in its correct normalisation.
- Lemma 2.1, Prop 4.4, Cor 4.5, Lemma 4.3: correct tools.
- The bookkeeping: Target 4.2 ($h_Q(3)\le c^{3/2-\epsilon}\mathrm{polylog}$) suffices for the **tiling route**.
- The extension to $g\ge0$, and the reduction of signed $g$ to the parity version. This closes 54's scope gap modulo that Conjecture.

**Best exponent.** Unchanged. 55 proves no new capture bound, and any consequence for $\chi_\delta$ goes through the 43/41/37 chain.

**Referee additions (Proved unless marked):**
- $C_{R_d}$ is the even-weight code.
- Down-closed divisible sets obey Conj 5.5.
- Graphs of degree-$\rho$ maps have $h\le D_{\rho k}(\log_2\ell)$.
- Product-with-cube is WLOG excluded.
- Parity version at $L=3$ is tight ($\dim C\le4c$). At $L=4$ it gives $\lesssim5.33c$ (Sketch; relies on a recalled Kneser-type Schur bound).

**Next steps.**
- (a) Target 4.2 at $k=3$ is the right single open statement for the tiling route. The corrected necessary shape is: $\delta\gtrsim c^{1/2}$, cubic-mean weight $\gtrsim c^{1/6}$ in every coordinate system, no cheap flat cover, not a product with a cube.
- (b) The parity version at $k=1$ for large $L$ is the obstacle to the signed/overlapping case. The $L=3,4$ cases suggest trying "$C^{*a}\perp C^{*b}$ for $a+b=L-1$" together with Schur-power growth lower bounds.
- (c) Apply the edits above to 55.

