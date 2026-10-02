# Route 49: referee of route 44, Theorem 3.1 ($\chi(Y)\ge6$)

Pure reasoning; Read/Write/Edit only. Verdicts: **Correct** / **Gap-fixable** / **Wrong**. Notation as in `44-veronese.md`.

## 1. Dictionary (§1): Correct

- **1.1.** $f(\varphi(v))=c+\alpha\cdot v+\sum\beta_{ij}v_iv_j$. All 11-parameter quadratic functions arise ($\dim\mathrm{RM}(2,4)=11$). Correct.
- **1.2.** The relations of $\{(1,\varphi(v))\}_{v\in\mathbb F_2^4}$ are $\mathrm{RM}(2,4)^\perp=\mathrm{RM}(1,4)$. Those supported off $0$ are the 15 hyperplane complements $C_b$ and $0$. Rank $15-4=11$, so $\mathrm{aff}(Y)=\mathbb F_2^{10}$. Correct.
- **1.3.**
  - Even $U\mapsto$ class of $\mathbf 1_U$ mod $\mathrm{RM}(1,4)$ has kernel $S$. $2^{14}/2^4=2^{10}$ classes, matched by $(c_3,q_2)$ with $4+6$ bits, so it is a bijection.
  - $\deg\mathbf 1_U\le3$ because $\lvert U\rvert$ is even.
  - Cubic part: $\delta_v=\prod_i(1+x_i+v_i)$ has cubic part $\sum_i(1+v_i)\prod_{j\ne i}x_j$. Summed over an even $U$ this is $\sum_i(a_1)_i\prod_{j\ne i}x_j$, so $c_3\leftrightarrow a_1$ for **every** even $U$, not only pairs. Correct.
- **1.4 pairing formula, re-derived. Correct.**
  - $f_{\rm lin}(\sum_U\varphi)=\sum_U\tilde q(v)=\sum_x\mathbf 1_U\tilde q$, which is the top ANF coefficient.
  - Replacing $\mathbf 1_U$ by $c_3+q_2$ changes the product by (affine)$\times$(degree $\le2$), of degree $\le3$.
  - For $c_3=x_2x_3x_4$: $x_2x_3x_4\cdot x^S$ reaches $x_1x_2x_3x_4$ iff $1\in S$, with $\lvert S\rvert\le2$. This gives $\tilde q_1+\tilde q_{12}+\tilde q_{13}+\tilde q_{14}$.
  - For $q_2$: $x_ix_j\cdot x^S$ needs $S\supseteq\overline{ij}$, i.e. $S=\overline{ij}$, giving $\sum(q_2)_{ij}\tilde q_{\overline{ij}}$. Linear parts of $\tilde q$ times $q_2$ have degree 3 and drop.
  - For general $a_1$: sum over $i\in\mathrm{supp}(a_1)$ of $\tilde q_i+\sum_{j\ne i}\tilde q_{ij}$.

## 2. Lemma-A reduction and Criterion 2.1: Correct

- **Kill.** Some term has a stabilizer with $X$-part $a\ne0$, unless all 15 terms are basis states. $\Pi$ maps the other terms to stabilizer vectors or 0.
- **Projection.** For $F_0\not\ni a$, each $y\in Y$ lands once at $\pi(y)$ with value $\tfrac12\cdot$unit. Collisions happen iff $y+y'=a$. There is **at most one** colliding pair: two pairs would give a 4-point relation, but all relations have weight 8.
- **Criterion 2.1.**
  - (A) makes $f$ constant on $\langle a\rangle$-cosets.
  - (M) plus "only $e_1,e_2$ collide" makes $\pi(Z)$ nine distinct unit points.
  - Affine dependencies in the quotient are even $U$ with $\sum_U\varphi\in\{0,a\}$, which is (I).
  - Restricting to the hyperplane gives $\sum_{p\in\pi(Z)}\alpha_p\delta_p$ with all $\alpha_p\ne0$ on 9 affinely independent points. Round 3-W Thm 2 (arbitrary nonzero weights) gives rank $\ge5$. Correct.
- **"Independent of the $Z$-part, signs and unit values": Correct.** The criterion depends only on $a$ through the configuration. The $Z$-part and sign of the Pauli change only the unit factors $\zeta(-1)^{b\cdot(y+a)}$ and the merged value, and the merged point is kept off the section by (M). 3-W Thm 2 needs only nonzero weights, not stabilizer phases. So Theorem 3.1 indeed holds for every unit function on $Y$.
- **Simplification of (I): Correct.**
  - $\tilde q$ vanishing on the affine hyperplane $C_b$ forces $\tilde q=(b\cdot x+1)h$ with $h$ affine, and then it has $8+\{0,4,8\}$ zeros, not 10.
  - Coset form: $\mathbf 1_U=c_3+q_2+\ell$ with $\ell$ linear (value $0$ at $0$), and $U\subseteq Z\iff\mathbf 1_U\vert_O=0\iff(c_3+q_2)\vert_O=\ell\vert_O$. Every such $\{c_3+q_2+\ell=1\}$ is even (degree $\le3$), so all linear $\ell$ must be excluded. Correct.
- **Criterion 2.1$'$: not verified.** It relies on route 36 Lemma 1.1 and Thm 1.2, which I could not locate or re-derive. **It is not needed**: see §4, where I give Criterion-2.1 witnesses for case A.

## 3. Orbits: "every $GL_4(2)$ orbit of directions is covered": Correct

- **Action.** $g\in GL_4$ acts by $\varphi(v)\mapsto\varphi(gv)$. Since $(gv)_i(gv)_j$ is a quadratic in $v$ and $v_k^2=v_k$, this is a *linear* map of $\mathbb F_2^{10}$ preserving $Y$. So it is a Clifford (permutation) symmetry, and the criterion is invariant.
- **Case A** ($a_1=0$): $q_2$ is an alternating form of rank 2 (35) or rank 4 (28). $GL_4$ is transitive on each. $1+35+28=64$. Correct.
- **Case B** ($a_1\ne0$): transitive on $a_1$, and $a_1=e_1\leftrightarrow c_3=x_2x_3x_4$.
  - **Stabilizer: Correct.** It is $x_1\mapsto x_1+\alpha(x')$, $x'\mapsto Ax'$, of order $8\cdot168=1344=20160/15$. The cubic part of $L_2L_3L_4$ is $x_2x_3x_4$ iff no $L_i$ involves $x_1$ and $\det A=1$ (the coefficient of $x_2x_3x_4$ is the permanent, which equals the determinant mod 2).
  - **The action on $q_2$ is affine.** It is $q_2\mapsto(q_2\circ M)_{\rm quad}+\kappa(M)$, where $\kappa(M)$ is the quadratic part of $c_3\circ M$. The author's text does not mention $\kappa$. I checked it does not change the conclusion. With $\lambda=x_2$ normalised (row 2 of $A$ equal to $e_2$), write $(Ax')_3=b\cdot x'$ and $(Ax')_4=c\cdot x'$ with $b_3c_4+b_4c_3=1$. Then
    - $\kappa=x_2(b\cdot x')(c\cdot x')$ has quadratic part in $\mathrm{span}(x_2x_3,x_2x_4)$ only;
    - $\mu=x_3x_4\mapsto(b\cdot x')(c\cdot x')$ has $x_3x_4$-coefficient $\det=1$;
    - $\alpha$ adds $(\alpha x_2)_{\rm quad}\in\mathrm{span}(x_2x_3,x_2x_4)$.

    So the $x_3x_4$-coefficient of $\mu$ is invariant, and the 56 lifts form **exactly two orbits of 28**, with representatives $x_1x_2$ and $x_1x_2+x_3x_4$. Correct (Gap-fixable only in exposition: mention $\kappa$).
  - **$\lambda=0$: Correct.** $\delta_v+\delta_{v+e_1}=\prod_{i\ge2}(1+x_i+v_i)$ has quadratic part $\sum_j(1+v_j)x_kx_l$, running over all 8 $\mu$. $v'=0$ gives the point $\varphi(e_1)$ (B1). The other 7 give differences (B2).
- **Count:** $63+15\cdot(8+56)=1023$. B1: 15; B2: 105 (transitive on unordered independent pairs, so WLOG $e_1,e_2$); B3: 840. Correct.
- **No-merge claims: Correct.**
  - A merge needs $a=\varphi(v_1)+\varphi(v_2)$, so $a_1=v_1+v_2\ne0$ (not A) and $\lambda=0$ (not B3).
  - $\varphi(p)=\varphi(v_1)+\varphi(v_2)$ forces $v_1\wedge v_2=0$.

## 4. The cases

**Hyperbolicity** of the witnesses $\tilde q=Q+B_Q(\cdot,t)$ with $Q=x_1x_3+x_2x_4$ (Arf 0, 10 zeros) and $Q(t)=0$: $\tilde q(x)=Q(x+t)+Q(t)$, so the zero set is a translate of $\{Q=0\}$, with 10 points, and $\tilde q(0)=0$. Correct.

**Case B3: Correct.**
- $B_Q(x,e_3)=x_1$.
- Ones-table of $x_1(1+x_3)+x_2x_4$, recomputed:
  - "$x_1=1,x_3=0$ and not $x_2=x_4=1$" gives $1000,1100,1001$;
  - "$x_2=x_4=1$ and not ($x_1=1,x_3=0$)" gives $0101,0111,1111$.
  - So $O=\{0101,0111,1000,1001,1100,1111\}$. **Matches.**
- (A): $1+0+1+0=0$, and $\tilde q_{34}=\tilde q_{12}=0$. Correct.
- (I): $x_2x_3x_4+x_1x_2$ on $O$ is $(0,1,0,0,1,0)$; with $+x_3x_4$ it is $(0,0,0,0,1,1)$. Recomputed, matches. In both, $\ell(1000)=\ell(1001)=\ell(0101)=0$ forces $\ell(1100)=0\ne1$. Correct.

**Case B1: Correct.**
- The coset words are $\{x\ne0:b\cdot x=[x=p]\}$, of sizes 14, 6 ($b\cdot p=0$) and 8 ($b\cdot p=1$). Recomputed.
- With $\tilde q(0)=\tilde q(p)=0$, each word inside $Z$ makes $\tilde q$ vanish on $H_b$, which gives $8,12,16\ne10$ zeros.
- A hyperbolic $\tilde q$ through $p$ exists (translate $\{Q=0\}$).

**Case B2: Correct.**
- $t=0011$, $B_Q(x,t)=x_1+x_2$, $Q(t)=0$, and $\tilde q(e_1)=\tilde q(e_2)=1$. This gives (M), and (A) $=1+1=0$.
- Ones-table of $x_1(1+x_3)+x_2(1+x_4)$, recomputed:
  - "$x_1=1,x_3=0$ only" gives $1000,1001,1101$;
  - "$x_2=1,x_4=0$ only" gives $0100,0110,1110$.
  - **Matches.**
- The only non-$S$ relations among $Z$ are $U=C_b\setminus\{e_1,e_2\}$ with $b_1=b_2=1$: since $e_1,e_2\notin Z$, $U\cup\{e_1,e_2\}$ is a relation, hence some $C_b$.
- The four checks ($1001$ for $b=1100,1110$; $1101$ for $b=1101,1111$) are correct.
- The merged point has $f=\tilde q(e_1)=1$, so it is off the section whatever its value. Correct.

**Case A: conclusion correct; the argument via Criterion 2.1$'$ is unverified, so here are direct Criterion-2.1 witnesses.** In case A there is no merge, and $\langle\tilde q,a\rangle=\sum(q_2)_{ij}\tilde q_{\overline{ij}}$.
- **Rank 2, $q_2=x_1x_2$.** Take $\tilde q=Q=x_1x_3+x_2x_4$, which is hyperbolic with $\tilde q_{34}=0$, so (A) holds.
  - $O=\{Q=1\}=\{1010,1110,1011,0101,1101,0111\}$.
  - $x_1x_2$ on $O$ is $(0,1,0,0,1,0)$.
  - A linear $\ell$ would need $l_1+l_3=0$ (1010), $l_4=0$ (1011), $l_2=0$ (0101), and then $\ell(1110)=l_1+l_3=0\ne1$. So (I) holds ✓.
- **Rank 4, $q_2=x_1x_2+x_3x_4$.** $Q$ itself fails: $x_1x_2+x_3x_4$ on its $O$ equals $\ell=x_1+x_2+x_3+x_4$ there. Take instead $\tilde q=x_1x_3+x_2x_4+x_1$ (the B3 witness), for which $\tilde q_{12}=\tilde q_{34}=0$, so (A) holds.
  - On $O=\{0101,0111,1000,1001,1100,1111\}$, $x_1x_2+x_3x_4$ is $(0,1,0,0,1,0)$.
  - $\ell(1000)=\ell(1001)=\ell(0101)=0$ forces $\ell(1100)=0\ne1$. So (I) holds ✓.

With these, **case A no longer depends on route 36**. I did not check the author's 6-sets $Q$ against Criterion 2.1$'$.

## 5. Consequences (§4 of `44`)

- Item 1: $225/36=6.25<120/19\approx6.316$. The arithmetic is correct. The formula $225/(30+\chi(Y))$ comes from route 22, not rechecked.
- Item 2 ($\tau_2=5$ for $Y$): depends on route 36's definition of $\tau_2$, not verified. The conclusion "restriction bound is not tight for $d=8$" needs $\tau_2(Y)\le5$, which I did not check.
- Item 4: as a statement about this method it is correct. Hyperplane traces of $\mathrm{Ver}_{16}$ are quadric level sets on $\mathbb F_2^4$, of even size, so no 9-point trace exists. A 9-point independent set in a 9-dimensional quotient spans at least a hyperplane, so only hyperplane traces are candidates. The inequality $\chi(Y)\le\chi(\mathrm{Ver}_{16})+1$ is correct.

## Verdict

**Theorem 3.1, $\chi(g)\ge6$ for every unit function $g$ on $Y$: Correct.** Hence $6\le\chi(Y)\le7$, and the $PG(3,2)$-minus-spread tile is not a record.
- **Pairing formula 1.4: Correct.**
- **B3 normal forms: Correct.** Exactly two orbits of 28. The write-up omits the affine correction $\kappa$ from $c_3\circ M$, but $\kappa$ only lies in $\mathrm{span}(x_2x_3,x_2x_4)$, so the invariant ($x_3x_4$-coefficient) and the normal forms are unaffected. Gap-fixable, exposition only.
- **Both ones-tables: Correct.**
- **"Independent of $Z$-part, signs, unit values": Correct.** 3-W Thm 2 needs only nonzero weights, and (M) handles the merged value.
- **"Every orbit covered": Correct.** The count is $63+15+105+840=1023$.
- **Case A:** the author's Criterion 2.1$'$ (route 36) is unverified by me, but the case is **closed independently** by the Criterion-2.1 witnesses above: $x_1x_3+x_2x_4$ for rank 2, and $x_1x_3+x_2x_4+x_1$ for rank 4. Recommend replacing the 6-set arguments with these.
- **Consequence item 2** (route 36's Question 5.2) depends on route 36's $\tau_2$ and is not refereed here.
