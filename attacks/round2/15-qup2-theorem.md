# A quadratic uncertainty principle: support of sparse combinations of quadratic phases

Written 6 Sept 2026, continuing `14-qup2-and-fs.md`; revised the same day (part 2 of Theorem 1 replaced by a Warning-type bound, literature corrected). Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

## (i) Statement

Quadratic phases on $\mathbb F_2^n$: $e(Q) = i^{a(x)}$ with $a(x) = m\cdot x+2q(x)\in\mathbb Z_4$, $m\in\mathbb Z_4^n$, $q$ a quadratic polynomial (constants absorbed into coefficients). Let
$$g(x) = \sum_{j=1}^{s}c_j\,i^{a_j(x)},\qquad c_j\in\mathbb C\setminus\{0\},\qquad g\not\equiv0 .$$
Write $R_j := a_j-a_1:\mathbb F_2^n\to\mathbb Z_4$ ($j = 2,\dots,s$), $R := (R_2,\dots,R_s)$, and for $a\in\mathbb Z_4^{s-1}$ let $a\cdot R := \sum_ja_jR_j$. The function $\tfrac14(a\cdot R)$ is a nonclassical polynomial of degree $\le2$; let $D_a$ be its bilinear form and $\rho(a) := \operatorname{rk}D_a$. Since $D_{a+b} = D_a+D_b$ (only the parities of the $a_j$ matter), $\Lambda := \{a:\rho(a) = 0\}$ is a subgroup of $\mathbb Z_4^{s-1}$ containing $2\mathbb Z_4^{s-1}$; it is the group of *$\mathbb Z_4$-relations* among the phases: $a\in\Lambda$ iff $\prod_je(Q_j)^{a_j}$ is a character times a constant. For $a\in\Lambda$ write $(a\cdot R)(x) = c_a+2\lambda_a(x)$ with $\lambda_a$ linear, and let $\Lambda_2 := \{a\in\Lambda:\lambda_a = 0\}$. The three complexity parameters of the family are
$$d := \log_2[\mathbb Z_4^{s-1}:\Lambda] = \dim_{\mathbb F_2}\operatorname{span}\{B_j-B_1\},\qquad \ell' := \log_2[\Lambda:\Lambda_2] = \dim_{\mathbb F_2}\{\lambda_a:a\in\Lambda\},\qquad \ell := \dim_{\mathbb F_2}\operatorname{span}\{m_j-m_1\bmod 2\},$$
($B_j$ the bilinear form of $a_j$; $d$ is the number of independent bilinear forms among the relations, $\ell'$ the number of independent characters among the $\mathbb Z_4$-relations, $\ell$ the number of independent linear parts). They satisfy $d\le s-1$, $\ell\le\min(n,s-1)$ and
$$2d+\ell'\ \le\ 2(s-1)+\ell\ \le\ 3(s-1),\qquad\text{and } \ell = 0 \text{ for real phases } (m_j\in\{0,2\}^n).$$
Finally put $\Sigma := \sum_{a\in\mathbb Z_4^{s-1}\setminus\Lambda}2^{-\rho(a)/2}$.

**Theorem 1 (quadratic uncertainty principle). Proved.**
1. If $\Sigma\le\tfrac12$ then $\Pr_x[g(x)\ne0]\ge\dfrac{1}{2s}$.
2. Unconditionally, for every $x_0\in\mathbb F_2^n$,
$$\lvert g(x_0)\rvert^2\ \le\ 2^{\,2d+\ell'}\ \mathbb E_x\lvert g(x)\rvert^2,\qquad\text{hence}\qquad \Pr_x[g(x)\ne0]\ \ge\ 2^{-(2d+\ell')}\ \ge\ 2^{-2(s-1)-\ell}\ \ge\ 2^{-3(s-1)} .$$
For real phases (all $q_j$ classical, $g = \sum c_j(-1)^{q_j}$) this reads $\Pr[g\ne0]\ge 2^{-2(s-1)}$.

Part 1 contains the classical uncertainty principle (characters: $\Lambda = \mathbb Z_4^{s-1}$, $\Sigma = 0$) and the "far forms" lemma of `14-qup2-and-fs.md`. Part 2 is an $n$-independent bound with an exponent *linear* in $s$; it replaces the earlier $2^{-4s^2}$ obtained by a chain of restrictions to radicals (kept as a remark in (ii)). Its parameters are sharp: the pairs representation $\delta_0 = \prod_{i\le n/2}\tfrac12(1+(-1)^{x_{2i-1}\lor x_{2i}})$ has $d = n/2$, $\ell' = 0$, and support density exactly $2^{-n} = 2^{-2d}$. Conjecture QUP$_2$ asks for $s^{-2}$ in place of $2^{-3(s-1)}$; Section (iii) shows that this exponent gap is precisely the open "quadratic uncertainty principle" for AND of Filmus–Hatami–Heilman–Mossel–O'Donnell–Sachdeva–Wan–Wimmer and Williams.

## (ii) Proof

**Step 0 (the pushforward picture).** $g(x) = i^{a_1(x)}\,\Gamma(R(x))$ with $\Gamma(\alpha) := c_1+\sum_{j\ge2}c_j\,i^{\alpha_j}$, a function on the group $\mathbb Z_4^{s-1}$ whose Fourier support consists of the trivial character and the $s-1$ coordinate characters $\chi_j(\alpha) = i^{\alpha_j}$. Let $\nu$ be the law of $R(x)$ for uniform $x$. Then
$$\Pr_x[g(x)\ne0] = \nu(\{\Gamma\ne0\}),\qquad \mathbb E\lvert g\rvert^2 = \sum_\alpha\nu(\alpha)\lvert\Gamma(\alpha)\rvert^2 .$$
Its Fourier coefficients are $\hat\nu(a) = \mathbb E_x\,i^{(a\cdot R)(x)}$, Gauss sums of the nonclassical quadratics $\tfrac14(a\cdot R)$.

**Lemma 2 (Gauss sums).** For a nonclassical polynomial $F$ of degree $\le2$ on $\mathbb F_2^n$ with bilinear form $B_F$, $\lvert\mathbb E_xe(F(x))\rvert\in\{0,2^{-\operatorname{rk}B_F/2}\}$. If $\operatorname{rk}B_F = 0$ then $F = c+\tfrac12\lambda(x)$ with $\lambda$ linear, and $\mathbb E e(F) = e(c)\,[\lambda = 0]$.

*Proof.* $\lvert\mathbb E e(F)\rvert^2 = \mathbb E_h\mathbb E_xe(F(x+h)-F(x))$, and $\partial_hF$ is affine in $x$ with linear part $B_F(h,\cdot)$; the inner average vanishes unless $h\in\operatorname{rad}B_F$. $\square$

**Step 1 (the structured part of $\nu$).** By Lemma 2,
$$\hat\nu(a) = i^{c_a}\ (a\in\Lambda_2),\qquad \hat\nu(a) = 0\ (a\in\Lambda\setminus\Lambda_2),\qquad \lvert\hat\nu(a)\rvert\le 2^{-\rho(a)/2}\ (a\notin\Lambda).$$
Let $G := \Lambda_2^{\perp} = \{\alpha: a\cdot\alpha = 0\ \forall a\in\Lambda_2\}$ and $C := \{\alpha: a\cdot\alpha = c_a\ \forall a\in\Lambda_2\}$. Since $(a\cdot R)(x) = c_a$ for $a\in\Lambda_2$, $R(x)\in C$ for every $x$; so $C$ is a nonempty coset of $G$ and $\operatorname{supp}\nu\subseteq C$. Let $\nu_0$ be the uniform measure on $C$; then $\hat\nu_0(a) = i^{c_a}[a\in\Lambda_2] = \hat\nu(a)$ for all $a\in\Lambda$. By Fourier inversion, for every $\alpha$,
$$\lvert\nu(\alpha)-\nu_0(\alpha)\rvert = 4^{-(s-1)}\Big\lvert\sum_{a\notin\Lambda}\hat\nu(a)\,i^{-a\cdot\alpha}\Big\rvert\le 4^{-(s-1)}\Sigma,$$
while $\nu_0(\alpha) = 1/\lvert C\rvert = \lvert\Lambda_2\rvert/4^{s-1}\ge 4^{-(s-1)}$ on $C$. Hence, if $\Sigma\le\tfrac12$, then $\nu(\alpha)\ge\tfrac12\nu_0(\alpha)$ for all $\alpha\in C$.

**Step 2 (uncertainty on the coset).** Fix $\alpha_0\in C$ and write $\alpha = \alpha_0+\beta$, $\beta\in G$. Then $\Gamma(\alpha_0+\beta) = c_1+\sum_jc_j\,i^{\alpha_{0,j}}\,i^{\beta_j}$ is a linear combination of at most $s$ characters of the finite abelian group $G$ (the trivial one and $\beta\mapsto i^{\beta_j}$, some of which may coincide on $G$). For a nonzero function $f$ on a finite abelian group with at most $s$ nonzero Fourier coefficients, $\lVert f\rVert_\infty^2\le\lVert\hat f\rVert_1^2\le s\lVert\hat f\rVert_2^2 = s\,\mathbb E\lvert f\rvert^2$, so $\lvert\operatorname{supp}f\rvert\ge\lvert G\rvert/s$. The function $\Gamma\rvert_C$ is not identically zero, because $g\ne0$ and $R(x)\in C$. Therefore $A := \{\alpha\in C:\Gamma(\alpha)\ne0\}$ has $\lvert A\rvert\ge\lvert C\rvert/s$, and if $\Sigma\le\tfrac12$,
$$\Pr_x[g\ne0] = \nu(A)\ \ge\ \tfrac12\,\nu_0(A) = \tfrac12\,\lvert A\rvert/\lvert C\rvert\ \ge\ \frac1{2s}.$$
This proves part 1.

**Step 3 (fibres of $R$; Warning's second theorem).** Fix $x_0$ and put $\alpha_0 := R(x_0)$, $F := R^{-1}(\alpha_0)$. On $F$, $g(x) = i^{a_1(x)}\Gamma(\alpha_0)$, so $\lvert g(x)\rvert = \lvert g(x_0)\rvert$ for all $x\in F$. Hence $\mathbb E\lvert g\rvert^2\ge(\lvert F\rvert/2^n)\lvert g(x_0)\rvert^2$, and if $g(x_0)\ne0$ then $\Pr[g\ne0]\ge\lvert F\rvert/2^n$. Part 2 therefore follows from

**Lemma 3 (fibre bound). Proved.** Every nonempty fibre of $R:\mathbb F_2^n\to\mathbb Z_4^{s-1}$ has at least $2^{\,n-\ell'-2d}$ elements.

*Proof.* Choose $b_1,\dots,b_d\in\mathbb Z_4^{s-1}$ whose images form an $\mathbb F_2$-basis of $\mathbb Z_4^{s-1}/\Lambda$ (an $\mathbb F_2$-space because $2\mathbb Z_4^{s-1}\subseteq\Lambda$). Then $\Lambda\cup\{b_i\}$ generates $\mathbb Z_4^{s-1}$, so $x\in F$ iff $a\cdot R(x) = a\cdot\alpha_0$ for all $a\in\Lambda$ and $b_i\cdot R(x) = b_i\cdot\alpha_0$ for all $i\le d$.

*The $\Lambda$-conditions.* For $a\in\Lambda$, $a\cdot R(x) = c_a+2\lambda_a(x)$, so the condition says $\lambda_a(x) = \tfrac12(a\cdot\alpha_0-c_a)$ in $\mathbb F_2$ (nonemptiness of $F$ gives $c_a\equiv a\cdot\alpha_0\bmod2$). As $a\mapsto\lambda_a$ is a homomorphism, these are linear conditions whose homogeneous parts span a space of dimension $\ell'$; they cut out an affine subspace $L\ni x_0$ of codimension $\ell'$.

*The $b_i$-conditions.* $b_i\cdot R$ is again of the form $m'\cdot x+2q'(x)$ ($m' = \sum_jb_{ij}m_j\in\mathbb Z_4^n$). Write $b_i\cdot R(x) = \beta_i(x)+2\eta_i(x)$ with binary digits $\beta_i,\eta_i:\mathbb F_2^n\to\{0,1\}$. The low digit satisfies $2\beta_i(x)\equiv(2b_i)\cdot R(x)\pmod4$ with $2b_i\in\Lambda$, so the condition $\beta_i(x) = \beta_i(x_0)$ is one of the $\Lambda$-conditions and holds on $L$. The high digit is a polynomial of degree $\le2$ over $\mathbb F_2$: with $m'_k = \mu_k+2\mu'_k$ ($\mu,\mu'\in\{0,1\}^n$), $N := \sum_k\mu_kx_k\in\mathbb Z$ has $N\bmod4 = e_1(x)+2e_2(x)$ with $e_1 = \sum_k\mu_kx_k\bmod 2$ and $e_2 = \binom N2\bmod2 = \sum_{k<k'}\mu_k\mu_{k'}x_kx_{k'}$ (Lucas), whence $\eta_i = e_2+\sum_k\mu'_kx_k+q'\bmod2$. Thus
$$F = L\cap\{x:\eta_i(x) = \eta_i(x_0),\ i = 1,\dots,d\}.$$
Identify $L$ affinely with $\mathbb F_2^{n-\ell'}$; the $\eta_i-\eta_i(x_0)$ become $d$ polynomials of degree $\le2$ in $n-\ell'$ variables with the common zero $x_0$. By Warning's second theorem (a system of polynomials over $\mathbb F_q$ in $N$ variables with total degree $D<N$ that has a common zero has at least $q^{N-D}$ of them; trivial when $D\ge N$) the fibre has at least $2^{(n-\ell')-2d}$ points. $\square$

**The inequality $2d+\ell'\le 2(s-1)+\ell$.** $\Lambda$ is generated by $2e_j$ ($j\le s-1$) and by lifts of an $\mathbb F_2$-basis of $\Lambda/2\mathbb Z_4^{s-1}$, which has dimension $(s-1)-d$. Since $\lambda_{2e_j}$ is the low binary digit of $R_j$, i.e. the linear form $(m_j-m_1\bmod2)\cdot x$, the $\lambda$'s of the first kind span a space of dimension $\ell$, and each further generator adds at most one dimension: $\ell'\le\ell+(s-1)-d$. Hence $2d+\ell'\le d+\ell+s-1\le 2(s-1)+\ell$. For real phases $\ell = 0$. $\square$

*Numerical check* (`scripts/check_qup2_fibre_bound.py`, random families with $n\le8$, $s\le4$, $300$ trials each): the minimal fibre always satisfies Lemma 3, and the ratio (minimal fibre)/$2^{n-\ell'-2d}$ equals $1$ in the worst trial of every $(n,s)$, so Lemma 3 is attained.

**Remark (the earlier restriction chain, superseded).** The first version of part 2 removed the lowest-rank relation $a^\ast\notin\Lambda$ by restricting to $\operatorname{rad}D_{a^\ast}$ (codimension $\rho(a^\ast)\le 4s-3$, which is forced by $\Sigma>\tfrac12$), at least doubling $\Lambda$ each time, hence at most $s-1$ steps and $\Pr[g\ne0]\ge 2^{-4s^2}$. The loss relative to Lemma 3 is that restricting to a *subspace* on which a relation becomes affine costs its full rank, whereas fixing the *value* of the relation (a fibre, not a subspace) costs only $2$ dimensions by Warning's theorem. The pairs example has the same cost in both accountings ($\log_2s$ steps of cost $2$), but in general the chain pays $O(s)$ per relation.

## (iii) The exponent gap is the quadratic uncertainty principle for AND

**Corollary 4 (test problem). Proved.** Any representation $\delta_0 = \sum_{j\le s}c_j\,i^{a_j}$ satisfies $2d+\ell'\ge n$; hence $\operatorname{fs}_n\ge n/3+1$, and $\operatorname{fs}^{\mathrm{real}}_n\ge n/2+1$ for representations by real phases $(-1)^{q_j}$. The pairs construction attains $2d+\ell' = n$ with $d = n/2$, $\ell' = 0$.

The real-phase bound is exactly Williams' $r\ge n/2$ (CCC 2018, via Chevalley–Warning: $\delta_0 = \Gamma(q_2-q_1,\dots)$ forces the system $q_j-q_1 = 0$ to have the unique zero $0$), and the generalisation to nonclassical polynomials of higher degree is Theorem 6.2 of Labib (Quantum 2022). Corollary 4 supersedes Proposition 3 of `14-qup2-and-fs.md` ($\Omega(n/\log n)$) and the $\sqrt n/2$ of the first version of this note.

**Correction of the literature assessment in `14-qup2-and-fs.md`.** That note called the "quadratic uncertainty principle" of FHHMOSWW (Simons open problem list 2014), Williams (CCC 2018), PSV (Quantum 2022) and Mehraban–Tahmasbi "a different statement". It is the special case $g = \delta_0$ of QUP$_2$: the conjecture that $\mathrm{AND} = \sum_{j\le r}c_j(-1)^{q_j}$ forces $r\ge 2^{\Omega(n)}$. Consequently:
- QUP$_2$ with any bound $\Pr[g\ne0]\ge s^{-C}$ implies $\operatorname{fs}_n\ge 2^{n/C}$, i.e. the FHHMOSWW–Williams conjecture (for real and for $\mathbb Z_4$ phases).
- Any bound of the form $\Pr[g\ne0]\ge 2^{-o(s)}$ already implies a *super-linear* lower bound for the quadratic sparsity of AND, which is open since 2014 (best known: $n/2$; Williams' $\Omega(n^k)$ bounds are for functions in NP, and the $\tilde\Omega(n^2)$ of Mehraban–Tahmasbi is for the weight-mod-$8$ function, not for AND).
- Conversely Theorem 1(2) is, on $\delta_0$, exactly the state of the art. So the exponent gap between $2^{-3(s-1)}$ and $s^{-2}$ is not a defect of the proof method: closing it to anything sub-exponential in $s$ would resolve a twelve-year-old open problem, and closing it to $s^{-O(1)}$ would prove the exponential AND conjecture.

**What is tight and what is not.** Lemma 3 is sharp as a statement about fibres (pairs example; numerics). So any improvement must use the coefficients: the image of $R$ minus $\{R(x_0)\}$ lies in the zero set of the $s$-sparse exponential polynomial $\Gamma$ on $\mathbb Z_4^{s-1}$, and QUP$_2$ says that this forces the fibres over the support of $\Gamma$ to be large *or* $s$ to be large. Part 1 is the case where $\nu$ is close to uniform on $C$ (then $\lvert A\rvert\ge\lvert C\rvert/s$ suffices); part 2 is the case of a single fibre. The regime in between (many low-rank relations, image of $R$ much smaller than $C$) is where the AND conjecture lives.

**Sharp form (Conjecture, the projection/leverage inequality).** For every $x$ and every $g$ in the span $V$ of $s$ quadratic phases, $\lvert g(x)\rvert^2\le s^2\,\mathbb E\lvert g\rvert^2$; equivalently $\lVert P_V\delta_x\rVert^2\le s^2/2^n$, equivalently $\mathbf 1^\ast G^{-1}\mathbf 1\le s^2$ for the Gram matrix $G$ of the phases normalised by $a_j(0) = 0$. Part 2 proves it with $2^{2d+\ell'}$ in place of $s^2$; part 1 proves it with $2s$ when $\Sigma\le\tfrac12$. It is tight for the pairs family, consistent with random families for $n\le5$ (`leverage.py`), and it implies both QUP$_2$ with exponent $2$ and the exact value $\operatorname{fs}_n\ge 2^{n/2}$ (a representation of $\delta_0$ has $\mathbf 1^\ast G^{-1}\mathbf 1 = 2^n$). It is therefore strictly stronger than the AND conjecture and no proof is expected from the present tools.

## (iv) Consequences and non-consequences

- For the test problem: $\operatorname{fs}_n\ge n/3+1$ ($\mathbb Z_4$ phases), $n/2+1$ (real phases); Corollary 4.
- Part 1 gives $\Pr[g\ne0]\ge 1/(2s)$ for all "generic" families (all nontrivial $\mathbb Z_4$-combinations of the phases of rank $\ge 4s$), the first case of QUP$_2$ with the conjectured exponent (even $1$ instead of $2$).
- Part 2 gives the exponential $\ell_\infty$-flatness $\lvert g(x)\rvert^2\le 2^{2d+\ell'}\mathbb E\lvert g\rvert^2$, i.e. the leverage of the span of the phases is at most $2^{2d+\ell'}/2^n$ at every point.
- Nothing here transfers to stabilizer rank: the theorem concerns supports, and $e(P)$ has full support.

## (v) Verdict

Theorem 1 proves a quadratic uncertainty principle with an $n$-independent constant $2^{-(2d+\ell')}\ge 2^{-3(s-1)}$ (sharp in the parameters $d,\ell'$), and $1/(2s)$ under a rank condition. On the test problem it reproduces the best known bound for the AND function. The conjectured polynomial constant contains, as its special case $g = \delta_0$, the open quadratic uncertainty principle for AND; improving the rate of the exponent is therefore at least as hard as a super-linear bound for that problem, and no route to it was found here.
