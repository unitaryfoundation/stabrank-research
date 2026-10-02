# Route 11: higher-order Fourier view of upper bounds

Round 16, no computation. Report of route 11.

## Plan

1. Set up the dictionary: $T^{\otimes n}\leftrightarrow e(\lvert x\rvert/8)$, a nonclassical cubic phase of depth 2; stabilizer states $\leftrightarrow$ nonclassical quadratic phases $i^{\ell}(-1)^{q}$ on affine subspaces.
2. Idea (1): restriction to subspaces / cosets on which $\lvert x\rvert\bmod 8$ becomes quadratic, plus conditioning on linear forms. Compute the trade-off by hand.
3. Idea (2): auxiliary-variable (Hubbard–Stratonovich / Gauss-sum) linearisations of the cubic phase; cost = number of auxiliary assignments.
4. Idea (3): partition-rank style decompositions of the cubic part.
5. For each, compute the rate $\beta$ by hand and compare with $\alpha=\log_2 3/4\approx0.3963$; where the mechanism cannot beat $\alpha$, try to say why.

## Progress log

### 2026-09-19, step 1: dictionary and the core-reduction lemma

**Setting.** For $P:\mathbb F_2^D\to\frac18\mathbb Z/\mathbb Z$ a nonclassical polynomial of degree $\le3$ write $\psi_P=\sum_y e(P(y))\ket y$. The diagonal Clifford phases on the full cube are exactly $e(R)$ with $R$ of degree $\le2$ (Tao–Ziegler normal form: $R=c+\sum a_j\frac{y_j}4+\sum b_{jk}\frac{y_jy_k}2$, i.e. $i^{\ell}(-1)^q$). The third derivative
$$T_P(a,b,c)=\Delta_a\Delta_b\Delta_cP\in\tfrac12\mathbb Z/\mathbb Z$$
is constant in $y$, symmetric, and additive in each argument (from $\Delta_{a+a'}f(x)=\Delta_af(x+a')+\Delta_{a'}f(x)$ and $\Delta^4P=0$); identify it with a symmetric trilinear form over $\mathbb F_2$. $P\mapsto T_P$ is injective on $\mathrm{Poly}_{\le3}/\mathrm{Poly}_{\le2}$ (a polynomial with vanishing third derivatives has degree $\le2$).

**Gadget/code states.** For a code $C=\{(r_1(y),\dots,r_w(y))\}\subseteq\mathbb F_2^w$, $r_j\in(\mathbb F_2^D)^*$ spanning, the code state is $\psi_P$ with $P(y)=\frac18\lvert(r_j(y))_j\rvert$. Inclusion–exclusion $\lvert\bigoplus_ja_j\rvert=\sum_{S\neq\emptyset}(-2)^{\lvert S\rvert-1}\lvert\bigwedge_Sa\rvert$ gives
$$T_P(a,b,c)=\sum_{j\le w}r_j(a)r_j(b)r_j(c)\pmod 2,\qquad T_P=\sum_{j\le w}r_j^{\otimes3}.$$
(Check: for $P=\lvert x\rvert/8$ on $\mathbb F_2^n$, $\Delta_a\Delta_b\Delta_c\lvert x\rvert=4\lvert a\wedge b\wedge c\rvert\bmod8$ directly.) In particular $T(a,a,a)=\lvert x_a\rvert\bmod2$ and $T(a,a,b)=x_a\cdot x_b$ (inner product of the codewords). QPG's rate of the code state is
$$\rho(C)=\frac{\log_2\chi(\psi_P)}{2D-w}\qquad(D=\dim C,\ w=\text{length}),$$
$T^{\otimes n}$: $D=w=n$; $\mathrm{cat}_m$: $D=m-1$, $w=m$, $2D-w=m-2$. Two equal gadgets cancel in $T$ ($\omega^{2r}=i^r$ is Clifford), consistent with $2D-w$ being invariant under adding a trivial pair.

**Lemma A (core reduction). Proved.** Let $\mathrm{rad}\,T_P=\{a:T_P(a,\cdot,\cdot)=0\}$ and $W$ any complement. Then $\chi(\psi_P)=\chi(\psi_{P|_W})$.

*Proof.* Let $\pi$ be the projection onto $W$ along $\mathrm{rad}$. $P'=P-P\circ\pi$ has $\Delta_a\Delta_b\Delta_cP'=T(a,b,c)-T(\pi a,\pi b,\pi c)=0$ by multilinearity, so $e(P')$ is a Clifford phase on the whole cube. In adapted coordinates $y=(w,k)$ (a CNOT circuit), $\psi_P=D_{e(P')}(\psi_{P|_W}\otimes\ket{+}^{\otimes\dim\mathrm{rad}})$, giving $\le$; conversely $\psi_{P|_W}$ is the projection of $\psi_P$ onto $k=0$, a stabilizer operation, giving $\ge$. $\square$

So $\chi(\psi_P)$ is a function of the $GL$-orbit of the nondegenerate symmetric trilinear form $T_P$ alone (degree-$\le2$ parts, translations, radicals are free). The whole problem is: *which symmetric trilinear forms $T$ over $\mathbb F_2$ with small "Waring length" $w(T)$ (least number of cubes $r^{\otimes3}$) relative to $\dim$ have small $\chi$*; rate $\log_2\chi(T)/(2D-w(T))$.

### 2026-09-19, step 2: partition-rank / isotropic-subspace bounds are capped at rate $1/2$

**Lemma B (isotropic splitting). Proved.** If $K\le\mathbb F_2^D$ is $T_P$-isotropic ($T_P(K,K,K)=0$) then $\chi(\psi_P)\le2^{\operatorname{codim}K}$. More generally, for any $K$, $\chi(\psi_P)\le2^{\operatorname{codim}K}\chi(T_P|_K)$.

*Proof.* On a coset $z+K$ the function $k\mapsto P(z+k)$ has third derivatives $T_P|_{K}$, independent of $z$; so every coset piece $1_{z+K}\psi_P$ is Clifford-equivalent to $\psi_{P_z}$ with $T_{P_z}=T_P|_K$ (Lemma A: same rank for all $z$); if $T|_K=0$ each piece is a stabilizer state. Sum over the $2^{\operatorname{codim}K}$ cosets. $\square$

This is the exact analogue of the partition-rank bound: $P=\sum_{i\le s}\ell_i\,q_i/2+(\deg\le2)$ means $K=\bigcap\ker\ell_i$ is isotropic, giving $\chi\le2^s$; conversely an isotropic $K$ of codimension $s$ gives such a decomposition. Conditioning on $s$ linear forms = the $2^s$ coset terms.

**Proposition C (rate-$\frac12$ barrier for partition rank). Proved.** For every code state (every $C\subseteq\mathbb F_2^w$ of dimension $D$ with $2D>w$), the bound of Lemma B gives rate
$$\frac{\operatorname{codim}K}{2D-w}\ \ge\ \frac12 .$$

*Proof.* If $K$ is isotropic, the subcode $C_K=\{x_a:a\in K\}$ satisfies $x_a\cdot x_b=T(a,a,b)=0$ for all $a,b\in K$, i.e. it is self-orthogonal in $\mathbb F_2^w$, so $\dim K\le w/2$ and $\operatorname{codim}K\ge D-w/2=\frac12(2D-w)$. $\square$

Equality is attained by pairing ($K$ spanned by $e_{2i-1}+e_{2i}$ for $T^{\otimes n}$: $\chi(T^{\otimes n})\le2^{n/2}$). So *every* "condition on few linear forms, the rest is quadratic" scheme, in any code frame and after any gluing, is stuck at exponent $1/2$; QPG's $0.3963$ already beats all of them. The first instance where the cap is broken is $\mathrm{cat}_6$: $D=5$, $w=6$, isotropic $K$ of dimension $3=w/2$ (pairs $\{12\},\{34\},\{56\}$), Lemma B gives $4$, truth is $3$.

**Proposition D (restriction never improves the rate). Proved.** Suppose the restriction $T|_K$ ($\operatorname{codim}K=c$) is realised by a code of length $w'\le w$ and dimension $D-c$, with rate $\rho'<\frac12$. Then the rate of $T$ obtained from Lemma B is
$$\frac{c+\rho'(2D-2c-w')}{2D-w}=\rho'+\frac{c(1-2\rho')+\rho'(w-w')}{2D-w}\ \ge\ \rho'.$$
(The restricted cubes $r_j|_K$ form a code of length $\le w$ realising $T|_K$, so $w'\le w$ is automatic.) Hence the "(codimension, rank of the restricted cubic)" trade-off in idea (1) is monotone the wrong way: a codimension-$c$ restriction costs a factor $2^c$ but in QPG accounting it is worth only a factor $2^{2\rho' c}<2^c$. In words: under gluing, the marginal price of a linear condition is $2^{2\alpha}=\sqrt3$, not $2$, so paying $2$ per condition is a loss whenever $\alpha<\frac12$. $\square$

Consequence for idea (1) of the brief: triorthogonal / divisible subspaces on which $\lvert x\rvert\bmod8$ becomes quadratic are exactly the isotropic $K$ of Lemma B (for $T^{\otimes n}$: $K$ even, self-orthogonal, all triple intersections even), and by C they give exactly rate $\frac12$ at best. **Idea (1) is closed** unless coset pieces are *shared* (not summed independently), which is a different mechanism (step 3).

### 2026-09-19, step 3: the cat_6 mechanism as a "level fit", and the Pfaffian obstruction

Work with an even code $C$ (length $w$, dim $D$, excess $d=2D-w$); the odd case costs a factor $2$ via $\omega^{\ell}=\frac{1+\omega}2+\frac{1-\omega}2(-1)^{\ell}$. Write $\tilde P(x)=\lvert x\rvert/2\bmod4$, so $\psi_C=\sum_{x\in C}i^{\tilde P(x)}\ket x$. Put $E_C=1_C$ and $K_C=i^{\lvert x\rvert}1_C=(-1)^{\tilde P}1_C$; both are stabilizer states ($K_C=S^{\otimes w}E_C$).

**Level-fit identity. Proved.** For every $u\in\mathbb Z_4$ let $B_u=\{x\in C:\tilde P(x)\in\{u+2,u+3\}\}$, $\alpha_u=i^u\frac{1+i}2$, $\beta_u=(-i)^u\frac{1-i}2$. Then
$$\psi_C=\alpha_uE_C+\beta_uK_C+2\,\psi_C1_{B_u}.$$
*Check.* $\alpha_u+\beta_u(-1)^{u+\epsilon}=i^u\frac{(1+i)+(-1)^\epsilon(1-i)}2=i^{u+\epsilon}$ for $\epsilon\in\{0,1\}$. That is the target on $\tilde P=u+\epsilon$. On $\tilde P=u+2+\epsilon$ the fit is again $i^{u+\epsilon}$ and the target is $-i^{u+\epsilon}$, so the difference is $2i^{\tilde P}$. $\square$
For $\mathrm{cat}_6$ ($C$ = even code of length $6$, $u=1$): $\alpha_1=\frac{-1+i}2$, $\beta_1=\frac{-1-i}2$, $B_1=\{\lvert x\rvert\equiv0,6\ (8)\}=\{0,1^6\}$, correction $2(\ket{0^6}+i^3\ket{1^6})=2(\ket{0^6}-i\ket{1^6})$. This is exactly the brief's formula. So the cat_6 decomposition is the level fit with an *affine* exceptional set. Consequently $\chi(\psi_C)\le2+\chi(\psi_C1_{B_u})$, and if $B_u$ is an affine subspace $A$ then $\psi_C1_A$ takes only two consecutive values of $i^{\tilde P}$, so it has rank $\le2$, and rank $1$ if $\tilde P|_A$ is Clifford.

**Lemma F (the carry bit is a Pfaffian quartic). Proved.** Write $\tilde P=q+2h$ with $q,h\in\{0,1\}$, so $q=\mathrm{bit}_1\lvert x\rvert=e_2(x)\bmod2$ and $h=\mathrm{bit}_2\lvert x\rvert=e_4(x)\bmod2$ (Lucas). As a Boolean function on $C$, $h$ has degree $\le4$, and its fourth derivative is
$$\Delta_{a_1}\Delta_{a_2}\Delta_{a_3}\Delta_{a_4}h=\mathrm{Pf}\big(b(a_i,a_j)\big)_{4\times4}=b_{12}b_{34}+b_{13}b_{24}+b_{14}b_{23},\qquad b(x,y)=\lvert x\wedge y\rvert\bmod2 .$$
*Proof.* $e_4=\sum_{\lvert S\rvert=4}x_S$ is multilinear, so its 4th derivative is $\sum_S\mathrm{perm}(A_S)=\sum_S\det A_S$, where $A$ is the $4\times w$ matrix with rows $a_i$. Mod $2$, Cauchy–Binet gives $\sum_S\det(A_S)=\sum_S\det(A_S)^2=\det(AA^{T})$. For even $a_i$ the Gram matrix $AA^T$ is alternating, and $\det=\mathrm{Pf}^2=\mathrm{Pf}$ mod $2$. $\square$
The same holds for $h_u:=1_{B_u}=\mathrm{bit}_1(\tilde P-u)$, because $h_u$ differs from $h$ by a function of $q$ and constants ($h_1=h\oplus q\oplus1$ etc.), which has degree $\le2$.

**Lemma F' (excess is bounded by the rank of the inner product). Proved.** $d=2D-w\le\operatorname{rank}(b|_C)=:2r$. *Proof.* $\mathrm{rad}(b|_C)=C\cap C^\perp\subseteq C^\perp$, so $D-2r\le w-D$. $\square$
Moreover, for $r\ge2$ the annihilator of the 4-form $\mathrm{Pf}_b$ is exactly $\mathrm{rad}(b|_C)$. Given $k\notin\mathrm{rad}$, pick $x$ with $b(k,x)=1$ and a hyperbolic pair $y,z$ in $\langle k,x\rangle^{\perp}$; then $\mathrm{Pf}(k,x,y,z)=1$. So $\mathrm{Pf}_b$ is decomposable ($=\det(\ell_i(a_j))_{i,j\le4}$) iff $r=2$, and it vanishes iff $r\le1$.

**Proposition G (the level-fit mechanism is capped at exactly $\log_23/4$). Proved.** Suppose $\psi_C$ is fitted as above with an affine exceptional set $B_u=A$ of codimension $c$ in $C$. Then $d\le4$, and the resulting bound $2+\chi(\psi_C1_A)\ge3$ gives rate $\ge\log_23/4$, with equality only if $d=4$ and the correction is a single stabilizer state. $\mathrm{cat}_6$ is such an equality case.
*Proof.* $1_A$ is a product of $c$ affine forms, so it has degree exactly $c$ and its $c$-th derivative is $\det(\ell_i(a_j))$. By Lemma F, $1_A=h_u$ has degree $\le4$, so $c\le4$. If $c\le3$ its 4th derivative vanishes, so $\mathrm{Pf}_b\equiv0$, so $r\le1$ and $d\le2$. If $c=4$ then $\mathrm{Pf}_b$ is decomposable, so $r=2$ and $d\le4$. The rank is $2+\chi(\psi_C1_A)\ge3$, and $\log_23/4$ needs $d=4$. $\square$

Reading: the non-symmetric version of the round-15 mod-4 wall. The "third bit" $h$ of the weight is a quartic whose top form is the Pfaffian of the code's inner product, and the excess $d$ forces that Pfaffian to have rank $\ge d$. So you cannot cheaply isolate the exceptional region once $d>4$. cat_6 sits exactly on the boundary ($r=2$, $d=4$, $c=4$, exceptional set a line).

### 2026-09-19, step 4: small-rank code states have small excess (a lower-bound by-product)

The same tools (flats and third derivatives, the Pfaffian carry) give lower bounds that close whole ranges of $d$ for the code-state route. Throughout, a stabilizer decomposition of $\psi_C$ may be assumed to have all supports inside $C$ (apply the stabilizer projector onto $\mathrm{span}\{\ket x:x\in C\}$).

**Flat lemma. Proved.** Suppose $\psi_C=\gamma\,e(R)$ on $C\setminus A$ with $R$ Clifford. If a translate $x+U$ of a 3-dimensional $U\le C$ avoids $A$, then $T_C|_U=0$, because the third difference of $P$ at $x$ only uses values on $x+U$, where it equals that of $R$, which is $0$. If some subspace $H$ has a coset avoiding $A$, then $H$ is $T$-isotropic, so by Prop. C $\dim H\le w/2$.

**Proposition I ($\chi\le2\Rightarrow d\le2$). Proved, for every code $C$.** Let $\psi_C=a_1s_1+a_2s_2$ with supports $A_1,A_2\subseteq C$ covering $C$.
* $A_1=A_2=C$: $e(P)=a_1e(R_1)+a_2e(R_2)$ is unimodular. The circle $\{a_1+a_2\zeta:\lvert\zeta\rvert=1\}$ meets the unit circle in at most two points unless $a_1=0$ (rank 1), so $e(R_2-R_1)$ takes at most two values and so does $e(P)$ (up to a constant). *Even $C$:* write $F=\tilde P-4R_1$ (values $v$, $v+\kappa$ with pattern $g$). If $\kappa=2$, $g$ is the pattern of a two-valued Clifford function, so $\deg g\le2$ and $\mathrm{bit}_1F=g+$const. If $\kappa$ is odd, $\mathrm{bit}_1F$ is a function of $g$, which is affine or quadratic. Either way $\deg\mathrm{bit}_1F\le2$. But $\mathrm{bit}_1F$ has 4-form $\mathrm{Pf}_b$ (Lemma F plus the step-3 remark that Clifford twists change $\mathrm{bit}_1$ by degree $\le3$), so $\mathrm{Pf}_b=0$, $r\le1$, $d\le2$. *Odd $C$:* $e(P)$ takes values in both $\mu_4$ and $\omega\mu_4$ but only two values in total, so $\lvert x\rvert\bmod8\in\{0,v\}$. The even subcode (codim 1) is then triply even, hence isotropic, so $D-1\le w/2$ and $d\le2$.
* $A_1=C\supsetneq A_2$: by the flat lemma, the direction space of the cosets off $A_2$ is isotropic. For codim $c=1$ the complement is a hyperplane coset, so $D-1\le w/2$. For $c=2,3$ every hyperplane $H\supseteq\vec A_2$ has a coset avoiding $A_2$. For $c\ge4$ every 3-flat has a translate avoiding $A_2$ ($8<2^c$), so $T\equiv0$. In all cases $d\le2$.
* Both proper: then they are the two cosets of one hyperplane, each carrying one stabilizer term, so the hyperplane is isotropic and $d\le2$. $\square$

Checks: $\mathrm{cat}_4$ ($d=2$, $\chi=2$) is sharp; $\mathrm{cat}_5$ ($d=3$) has $\chi=3$, consistent.

**Corollary. Proved.** No code state with excess $d\le4$ beats QPG: at $d\le4$ one would need $\chi<3^{d/4}\le3$, i.e. $\chi\le2$, which forces $d\le2$, and at $d\le2$ one would need $\chi<3^{1/2}$, i.e. $\chi=1$, which forces $d\le0$ (isotropic). Together with Prop. G this explains why $\mathrm{cat}_6$ is the first point on the $0.3963$ line.

**Proposition I' (rank 3). Proved for even $C$, partial.** If $\chi(\psi_C)\le3$ then $d\le6$. Moreover $d\le4$ unless all three terms have full support $C$.
*Sketch of the case analysis (each step is a full argument in the style above).*
(b) Two full terms and one partial term on $A$: off $A$, $F$ is a function of a two-valued Clifford function $G$, and every function of $G=\bar\ell+2\kappa$ has degree $\le3$. So $\mathrm{bit}_1F+(\deg\le3)$ is supported on $A$ and has degree $\le4$. Its top form is $\ell_1\wedge\cdots\wedge\ell_c\wedge(\cdot)$, so $\mathrm{Pf}_b$ is divisible by a linear form, which forces $r\le2$ (for $r\ge3$, $\ell\wedge\beta^{[2]}\ne0$ for every $\ell\ne0$). Hence $d\le4$. This is Prop. G with arbitrary Clifford twists.
(c) One full and two partial terms: the complement of $A_2\cup A_3$ always contains a coset of a subspace of codim $\le2$, found by intersecting the "other" cosets of hyperplanes $H_i\supseteq\vec A_i$. If $A_2,A_3$ are complementary hyperplane cosets, apply Prop. I to each coset (a rank-$\le2$ piece of a subcode of excess $d-2$). Either way $d\le4$.
(d) No full term: one support is a hyperplane coset and the other coset is covered by the remaining two terms. This reduces to Prop. I on a subcode of excess $d-2$, or to an isotropic subspace of codim 2. So $d\le4$.
(a) Three full terms: $i^{F}=a_1+a_2i^{G_2}+a_3i^{G_3}$ with $G_j=\bar\ell_j+2\kappa_j$. On each coset of $C_1=\ker\bar\ell_2\cap\ker\bar\ell_3$ the four sign patterns of $(\kappa_2,\kappa_3)$ would give four values in $\mu_4$ with $v_{++}+v_{--}=v_{+-}+v_{-+}$ $(=2a_1)$, which forces some $a_j=0$. So on each coset a pattern is missing, a shifted product $(\kappa_2+\sigma)(\kappa_3+\tau)$ vanishes there, and $\mathrm{bit}_1F$ has degree $\le2$ on the coset. Hence $\mathrm{Pf}(b|_{C_1})=0$, $\operatorname{rank}b|_{C_1}\le2$, $\operatorname{rank}b|_C\le6$, and $d\le6$.
**Open residue:** case (a) with $d\in\{5,6\}$. It needs $\operatorname{rank}b|_C=6$, $C_1$ of codim exactly $2$ with $\ker(\bar\ell_2,\bar\ell_3)$ coisotropic in the 6-dim symplectic quotient, and on every coset of $C_1$ either two patterns with value ratio $\pm i$ or three patterns. If this residue were realisable it would give $\chi=3$ at $d=5$ or $6$, i.e. exponent $0.317$ or $0.264$. I expect it is not (Heuristic, 75%), but I have not closed it by hand.

### 2026-09-19, step 5: idea (2), auxiliary-variable linearisation, is exactly gluing

**Principle. Proved.** If $e(P(x))=\sum_{s\in\mathbb F_2^k}g(s)\,e(Q(x,s))$ with $Q$ of degree $\le2$ on $\mathbb F_2^{n+k}$, then $\psi_P=(\mathbb 1\otimes\langle\bar g\rvert)\Phi_Q$ with $\Phi_Q$ a stabilizer state. Expanding $\bar g$ in $\chi(g)$ stabilizer states and contracting gives $\chi(\psi_P)\le\chi(g)$. Hubbard–Stratonovich with uniform weights ($g=$ const) produces only stabilizer states; the whole cost is the auxiliary weight $g$. This is precisely QPG's gluing, where the auxiliary legs are the contracted $\mathrm{cat}_2$ legs. So "optimising the number of auxiliary assignments" means optimising $\log_2\chi(g)$ per qubit produced. That is the code-state / multi-input-map rate (routes 03, 07), not a new mechanism.

**Two exact depth-reduction identities** (checked by hand on all residues):
1. For even $w$: $\omega^{w}=i^{w/2}=i^{\binom w2}$ (since $\binom{2k}2=2k^2-k$ and $i^{2k^2-k}=(-1)^ki^{-k}=i^k$). Hence $\mathrm{cat}_m=\prod_{j<k}\mathrm{CS}_{jk}\,E_m$: the depth-2 cubic $\lvert x\rvert/8$ equals the depth-1 cubic $\binom{\lvert x\rvert}2/4$ on the even code. Consistently, the classes $\lvert x\rvert/8$ and $\binom{\lvert x\rvert}{2}/4$ differ in $\mathrm{Poly}_3/\mathrm{Poly}_2$ by the partition-rank-one form $\mathrm{sym}((a\cdot b)\sigma(c))$, $\sigma=$ total parity, which vanishes on $\sigma=0$.
2. For $Z\in\mathbb Z$: $(-1)^{\binom Z2}=\frac{1-i}2i^{Z}+\frac{1+i}2i^{-Z}$. With $Z=\sum_{i\le r}x_iy_i$ in symplectic coordinates, the Pfaffian carry quartic of Lemma F satisfies $(-1)^{\mathrm{Pf}}=(-1)^{e_2(x_1y_1,\dots,x_ry_r)}$, which is a two-term combination of the CS products $\prod_i i^{\pm x_iy_i}$. This is an HS step with one auxiliary bit that lowers the carry from a classical quartic to nonclassical cubics. But each term is again a nondegenerate cubic of the same excess, so it is circular for rank purposes. **No rate from idea (2)** beyond what gluing already gives.

## Verdict

**Best concrete outcome (barrier, not an improvement).** No higher-order-Fourier upper-bound scheme I could build beats $\log_23/4$. Each natural HOFA mechanism has a proved cap:

| mechanism | cap | status |
|---|---|---|
| conditioning on linear forms / partition rank / isotropic (triorthogonal) subspaces, in any code frame | rate $\ge\frac12$ (Prop. C) | **Proved** |
| restriction to a subspace plus coset splitting | never beats the restricted piece (Prop. D) | **Proved** |
| cat_6-type level fit: two full quadratic phases plus one affine exceptional set (any Clifford twist) | $d\le4$, rate $\ge\log_23/4$; cat_6 extremal (Props. G, I'(b)) | **Proved** |
| auxiliary-variable (HS) linearisation | identical to gluing (step 5) | **Proved** |

Structural reason (**Proved**, Lemma F): on an even code the third bit of the weight is a quartic whose top form is the Pfaffian of the code's inner product, and the excess satisfies $d\le\operatorname{rank}b|_C$. Isolating the non-quadratic region cheaply forces the Pfaffian to be decomposable, hence $d\le4$. This is the non-symmetric version of the round-15 mod-4 wall.

**Lower-bound by-products.** $\chi(\psi_C)\le2\Rightarrow d\le2$ for every code (**Proved**), so no code state with $d\le4$ beats QPG. $\chi(\psi_C)\le3\Rightarrow d\le6$ for even codes, and $d\le4$ unless all three terms have full support (**Proved**). The remaining residue (three full-support terms, $d\in\{5,6\}$) is **open**, and I believe it is empty (**Heuristic**).

**Confidence.** Props. C, D, G, I and Lemma F correct: 85%. I' as stated: 70%. That HOFA-type structure cannot beat $0.3963$ within code states with a single affine exceptional set: 85%. Chance that any of this yields a better exponent: under 5%.

**Small computation that would settle the residue (not run):** search rank-3 decompositions with three full-support terms for even code states with $d=5$ ($k=2$, $m=9$).
