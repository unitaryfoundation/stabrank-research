# Route 44: the Veronese junk rank $\chi(Y)$

Pure reasoning, hand checks only; Read/Write/Edit only. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

**Setting.** $Y=\{\varphi(v):v\in\mathbb F_2^4\setminus0\}\subseteq\mathbb F_2^{10}$ with $\varphi(v)=(v,v^{(2)})$ and $v^{(2)}=(v_iv_j)_{i<j}$. The target is $g=\sum_{v\ne0}u_v\delta_{\varphi(v)}$ with units $u_v$ (the junk has $u\equiv-1$).
- Known before this route: $5\le\chi(Y)\le7$ (route 22 Entries 8 and 12, route 36 §3.2).
- $\chi(Y)=5$ would make the $PG(3,2)$-minus-spread tile a record ($45/7$).

## Plan
1. Dictionary: affine functionals on $\mathbb F_2^{10}$ are quadratic functions on $\mathbb F_2^4$, and the directions $a\in\mathbb F_2^{10}\setminus0$ are the even cosets of $\mathrm{RM}(1,4)$.
2. Lemma A with $L_0=L_Z$. After killing one term by a Pauli with $X$-part $a$ and restricting transversally to $a$, the state is a unit function on the projected configuration $\pi_a(Y)$ (15, 14 or 13 points).
3. For **every** $a$, exhibit a closed, affinely independent 9-subset of $\pi_a(Y)$. This is a hyperplane section by a hyperbolic quadric. It gives $\chi(\Pi g)\ge5$, hence $\chi(Y)\ge6$.
4. Consequences: the $PG(3,2)$ tile is not a record; route 36's Question 5.2 fails.

## 1. Dictionary (Proved)

**1.1 Hyperplanes.** An affine functional $f(v,w)=c+\alpha\cdot v+\sum_{i<j}\beta_{ij}w_{ij}$ restricts to $Y$ as the quadratic function $\tilde q(v)=c+\alpha\cdot v+\sum\beta_{ij}v_iv_j$. So hyperplane sections of $Y$ are the nonzero zeros of quadratic functions on $\mathbb F_2^4$ (route 22 Entry 8.2). The linear part $f_{\rm lin}$ corresponds to $\tilde q-\tilde q(0)$.

**1.2 Relations.** The even affine relations of $Y$ are the 15 plane complements $C_b=\{v:b\cdot v=1\}$, which form the simplex code $S$ (route 22 Entry 8.1).

**1.3 Directions as cosets.** Every $a\in\mathbb F_2^{10}$ is $\sum_{v\in U}\varphi(v)$ for an even set $U\subseteq\mathbb F_2^4\setminus0$, since even sums of $Y$ span the direction space $\mathbb F_2^{10}$. $U$ is determined up to $S$.
- Identify $U$ with $\mathbf 1_U:\mathbb F_2^4\to\mathbb F_2$ ($\mathbf 1_U(0)=0$). Then $\sum_U\varphi=\sum_{U'}\varphi$ iff $\mathbf 1_U+\mathbf 1_{U'}\in\mathrm{RM}(1,4)$: the relations of $(1,\varphi(v))_{v\in\mathbb F_2^4}$ are $\mathrm{RM}(2,4)^\perp=\mathrm{RM}(1,4)$.
- So $a$ corresponds to the class of $\mathbf 1_U$ mod $\mathrm{RM}(1,4)$, i.e. to the **degree-$\ge2$ part of the ANF** of $\mathbf 1_U$. This has no $x_1x_2x_3x_4$ term, since $\lvert U\rvert$ is even.
- Write it as $c_3+q_2$ ($c_3$ cubic, $q_2$ quadratic, both homogeneous). Counting: $2^{4+6}=1024$ classes, i.e. $a=0$ and 1023 nonzero directions. ✓
- The linear part of $a$ is $a_1=\sum_Uv$. For $U=\{v_1,v_2\}$ the cubic part is $\sum_i(v_1+v_2)_i\prod_{j\ne i}x_j$, so **$c_3\leftrightarrow a_1$**.

**1.4 Pairing.** For a quadratic function $\tilde q$ with $\tilde q(0)=0$ (the linear part of a functional),
$$\langle\tilde q,a\rangle:=f_{\rm lin}(a)=\sum_{v\in U}\tilde q(v)=[x_1x_2x_3x_4]\big(\mathbf 1_U\cdot\tilde q\big).$$
With $\mathbf 1_U\equiv c_3+q_2$ mod $\mathrm{RM}(1,4)$, and for $c_3=x_2x_3x_4$:
$$\langle\tilde q,a\rangle=\tilde q_1+\tilde q_{12}+\tilde q_{13}+\tilde q_{14}+\sum_{i<j}(q_2)_{ij}\,\tilde q_{\overline{ij}},$$
where $\overline{ij}$ is the complementary pair. The first four terms come from $x_2x_3x_4\cdot x^S$ with $1\in S$, and the sum from quadratic×quadratic products covering $[4]$. Terms from $\mathrm{RM}(1,4)$ and linear parts drop, since their products have degree $\le3$.

## 2. The Lemma-A reduction (Proved)

WLOG the ambient space is $\mathrm{aff}(Y)=\mathbb F_2^{10}$: restricting a decomposition to this flat keeps it a decomposition. Apply Lemma A (projection–separation) with $L_0=L_Z$.
- If every term is a computational basis state, then $r\ge15$.
- Otherwise some term is fixed by a Pauli $P=\pm i^{a\cdot b}X^aZ^b$ with $a\ne0$, and $\Pi=\tfrac12(1-P)$ kills it. So $\chi(g)\ge1+\chi(\Pi g)$.

Fix a linear hyperplane $F_0\not\ni a$ and restrict $\Pi g$ to it. Every $y\in Y$ contributes exactly once, at $\pi(y)\in\{y,y+a\}\cap F_0$, with value $\tfrac12\cdot$unit. Two contributions land on the same point iff $y+y'=a$. Identifying $F_0$ with $\mathbb F_2^{10}/\langle a\rangle$:

**(P) $\chi(\Pi g)\ge\chi(h_a)$, where $h_a$ is a function on the projected configuration $\pi(Y)\subseteq\mathbb F_2^{10}/\langle a\rangle\cong\mathbb F_2^9$.** Its values are units ($\times\tfrac12$) at non-merged points. At the (at most one) merged point the value is $\tfrac12(u\pm u')$, which may be $0$.

A hyperplane of the quotient is $\{f=0\}$ with $f_{\rm lin}(a)=0$, i.e. $\langle\tilde q,a\rangle=0$ in the notation of 1.4. Its trace on $\pi(Y)$ is $\pi(\{v:\tilde q(v)+\tilde q_0=0\})$.

**Criterion 2.1.** Suppose some quadratic function $\tilde q$ with $\tilde q(0)=0$ satisfies:
- (H) $\tilde q$ is *hyperbolic*: 10 zeros in $\mathbb F_2^4$ including $0$, so $Z:=\{v\ne0:\tilde q(v)=0\}$ has 9 points and $O:=\{\tilde q=1\}$ has 6;
- (A) $\langle\tilde q,a\rangle=0$;
- (I) no even $U\subseteq Z$ has $\sum_U\varphi\in\{0,a\}$;
- (M) $Z$ avoids the merged pair, if there is one.

Then $\chi(h_a)\ge5$.

*Proof.*
- By (A) the functional descends to the quotient.
- By (M) its trace $\pi(Z)$ consists of 9 distinct non-merged points with unit values.
- By (I) these points are affinely independent in the quotient. A relation $\sum_U\pi(y)=0$ with $\lvert U\rvert$ even means $\sum_Uy\in\langle a\rangle$.
- The trace of a hyperplane is closed by construction.
- So restriction gives an affine $W_9$ up to a Clifford (unit weights on affinely independent points are stabilizer phases; route 36, Thm 1.2), and $\chi(W_9)=5$. $\square$

So **$\chi(Y)\ge6$ follows once Criterion 2.1 is met for every $a\ne0$.** The criterion is independent of the Pauli's $Z$-part, its sign and phase, and of the values $u_v$.

**Simplification of (I).** The words of $S$ never lie in $Z$. If $\tilde q$ vanished on $C_b$, then $\tilde q=(b\cdot x+1)h$ with $h$ affine, and its zero count would be $8+\lvert H_b\cap\{h=0\}\rvert\in\{8,12,16\}\ne10$. So (I) only concerns the **coset words** $U$ with $\sum_U\varphi=a$, $U\subseteq Z$.

Equivalently, with $\mathbf 1_U=c_3+q_2+\ell$ ($\ell$ linear, since $\mathbf 1_U(0)=0$), (I) says **$(c_3+q_2)\vert_O$ is not the restriction of a linear function to $O$**.

**Criterion 2.1$'$ (combinatorial form, route 36 Lemma 1.1 + Thm 1.2).** When there is no merge, it suffices to find a 6-set $Q\subseteq\mathbb F_2^4\setminus0$ that meets every $C_b$ and every coset word in $\ge2$ points. Then $\tau_2\le6$ and $\chi(h_a)\ge\lceil(15-6)/2\rceil=5$.

## 3. Every direction $a$ satisfies the criterion (Proved)

**Orbits.** $GL_4(\mathbb F_2)$ acts on everything, fixing $0$, and the criterion is invariant. The 1023 directions split as follows.
- **(A) $a_1=0$ (no cubic part):** $q_2$ is an alternating form of rank 2 (35 directions) or rank 4 (28). The coset words are $\{q_2+\ell=1\}$ for all 16 linear $\ell$.
- **(B) $a_1\ne0$:** $15\cdot64$ directions. By transitivity take $a_1=e_1$, $c_3=x_2x_3x_4$.
  - The stabilizer consists of $x_1\mapsto x_1+\alpha(x')$, $x'\mapsto Ax'$ with $x'=(x_2,x_3,x_4)$. A product of three linear forms has cubic part $x_2x_3x_4$ only if none involves $x_1$.
  - Write $q_2=x_1\lambda(x')+\mu(x')$.
  - $\lambda=0$ (8 lifts): these are exactly the classes of $\delta_v+\delta_{v+e_1}$ (quadratic part $\sum_j(v_j+1)x_kx_l$). Seven are **differences** $\varphi(v)+\varphi(v+e_1)$ with $v,v+e_1\ne0$ (case B2), and one is the **point** $\varphi(e_1)$, from the pair $\{0,e_1\}$ (case B1).
  - $\lambda\ne0$ (56 lifts, case B3): normalise $\lambda=x_2$ by $A$. Then $\alpha$ adds $x_2x_3$ and $x_2x_4$ to $\mu$. With $L_2=x_2$ fixed, $A$ acts on $x_3x_4$ only by $\det=1$. So there are two normal forms, $q_2=x_1x_2$ and $q_2=x_1x_2+x_3x_4$.

In cases A, B1 and B3 there is no merge (a merge needs $a=\varphi(v_1)+\varphi(v_2)$, and $\varphi(p)$ is never such a sum: $\varphi(v_1)+\varphi(v_2)=\varphi(v_1+v_2)$ forces $v_1\wedge v_2=0$).

**Case A, rank 2 ($q_2=x_1x_2$).** Take $Q=\{1000,1010,0100,0101,1100,1111\}$ (coordinates $x_1x_2x_3x_4$).
- *Plane complements.* $b\cdot q$ over $Q$ is $(b_1,\ b_1{+}b_3,\ b_2,\ b_2{+}b_4,\ b_1{+}b_2,\ b_1{+}b_2{+}b_3{+}b_4)$.
  - If $(b_1,b_2)\ne0$, the entries $b_1,b_2,b_1+b_2$ contain exactly two 1's.
  - Otherwise $(b_3,b_4)\in\{10,01,11\}$ gives two 1's.
  - So $\ge2$ always ✓.
- *Coset words* $x_1x_2+\ell=1$. The values on $Q$ are the triples $(l_1,\ l_2,\ 1{+}l_1{+}l_2)$ (on $1000,0100,1100$) and $(l_1{+}l_3,\ l_2{+}l_4,\ 1{+}l_1{+}l_2{+}l_3{+}l_4)$ (on $1010,0101,1111$).
  - The first triple has at least one 1, and three when $l_1=l_2=1$.
  - For $(l_1,l_2)\in\{00,10,01\}$ and $(l_3,l_4)\ne0$, the second triple has $\ge1$ one (checked in all 9 sub-cases: counts $1,1,3\,/\,1,3,1\,/\,3,1,1$).
  - For $(l_3,l_4)=0$ the words are the three cosets of $W=\{x_1=x_2=0\}$ ($\ell\in\mathrm{span}(x_1,x_2)$, weight 4) or $\mathbb F_2^4\setminus W$. $Q$ has exactly 2 points in each nonzero coset.
  - So $\ge2$ always ✓.

**Case A, rank 4 ($q_2=x_1x_2+x_3x_4$, $B$ its alternating form).** The coset words are $\{q_2+B(\cdot,c)=1\}$, $c\in\mathbb F_2^4$. Take $Q=\{e_1,e_2,e_3,e_4,1100,0011\}$.
- $B(q,c)$ on $Q$ is $(c_2,c_1,c_4,c_3,c_1{+}c_2,c_3{+}c_4)$. The triples $(c_2,c_1,c_1{+}c_2)$ and $(c_4,c_3,c_3{+}c_4)$ each have 0 or 2 ones, not both 0 for $c\ne0$. So plane complements are met $\ge2$ times ✓.
- $q_2(q)+B(q,c)$ on $Q$ is $(c_2,\ c_1,\ c_4,\ c_3,\ 1{+}c_1{+}c_2,\ 1{+}c_3{+}c_4)$. Each triple $(c_2,c_1,1{+}c_1{+}c_2)$ has 1 or 3 ones, so the total is $\ge2$ ✓.

**Case B1, $a=\varphi(p)$.**
- (A) reads $\langle\tilde q,\varphi(p)\rangle=\tilde q(p)=0$. Take any hyperbolic $\tilde q$ with $\tilde q(p)=0$.
- The coset words are $\mathbf 1_U=\delta_0+\delta_p+c$ with $c\in\mathrm{RM}(1,4)$, $c(0)=1$. That gives $H_b\setminus\{0,p\}$ (weight 6, $p\in H_b$), $(H_b\setminus0)\cup\{p\}$ (weight 8, $p\notin H_b$), and $\mathbb F_2^4\setminus\{0,p\}$ (weight 14).
- Each of these inside $Z$ would force $\tilde q$ to vanish on a linear hyperplane $H_b$. Then $\tilde q=(b\cdot x)h$ with $h$ affine, which has $8+\lvert\{b\cdot x=1,h=0\}\rvert\in\{8,12,16\}$ zeros, not 10.
- So (H), (A), (I) hold ✓.

**Case B3, $c_3=x_2x_3x_4$, $q_2\in\{x_1x_2,\ x_1x_2+x_3x_4\}$.** Take $\tilde q=x_1x_3+x_2x_4+x_1$.
- (H): $\tilde q=Q(x)+B_Q(x,t)$ with $Q=x_1x_3+x_2x_4$, $t=e_3$, $Q(t)=0$, so it is hyperbolic. Its ones are
$$O=\{0101,\ 0111,\ 1000,\ 1001,\ 1100,\ 1111\}$$
  (full table of $x_1(1+x_3)+x_2x_4$ checked by hand).
- (A) by 1.4: $\tilde q_1=1$, $\tilde q_{12}=0$, $\tilde q_{13}=1$, $\tilde q_{14}=0$. The complementary coefficients are $\tilde q_{34}=0$ (for $x_1x_2$) and $\tilde q_{12}=0$ (for $x_3x_4$). Sum $=0$ in both cases ✓.
- (I) for $q_2=x_1x_2$: $g=x_2x_3x_4+x_1x_2$ on $O$ (in the order listed) is $(0,1,0,0,1,0)$. A linear $\ell$ matching it needs:
  - $\ell(1000)=0$, so $l_1=0$;
  - $\ell(1001)=0$, so $l_4=0$;
  - $\ell(0101)=0$, so $l_2=0$;
  - but then $\ell(1100)=l_1+l_2=0\ne1$.

  Not linear ✓.
- (I) for $q_2=x_1x_2+x_3x_4$: $g=(0,0,0,0,1,1)$. The same three equations give $l_1=l_4=l_2=0$, contradicting $\ell(1100)=1$. Not linear ✓.

**Case B2, $a=\varphi(v_1)+\varphi(v_2)$ (a merge).** WLOG $v_1=e_1$, $v_2=e_2$. The merged point may carry value $0$ or not.
- Take $\tilde q=x_1(1+x_3)+x_2(1+x_4)=Q+B_Q(\cdot,t)$ with $Q=x_1x_3+x_2x_4$, $t=0011$, $Q(t)=0$. So (H) holds, and $\tilde q(e_1)=\tilde q(e_2)=1$.
  - This gives (M): $e_1,e_2\notin Z$.
  - It also gives (A): $\langle\tilde q,a\rangle=\tilde q(e_1)+\tilde q(e_2)=0$.
- Its ones are $O=\{1000,0100,1001,1101,1110,0110\}$.
- **Words.** With the merged points removed, the configuration has 13 points. Its relations are:
  - the words $C_b$ with $b\perp e_1,e_2$;
  - the coset words $U=C_b\setminus\{e_1,e_2\}$ for the four $b$ with $b_1=b_2=1$ (from $U\cup\{e_1,e_2\}\in S$).
- **(I).** $Z$ must not contain $C_b\setminus\{e_1,e_2\}$, i.e. $O$ must meet each such $C_b$ outside $\{e_1,e_2\}$. Check with $O\setminus\{e_1,e_2\}=\{1001,1101,1110,0110\}$:
  - $b=1100$: $1001$ ✓;
  - $b=1110$: $1001$ ✓;
  - $b=1101$: $1101$ ✓;
  - $b=1111$: $1101$ ✓.
- The 9 points of $Z$ are therefore closed and affinely independent in the projected configuration, and the merged point (value $0$ or not) lies off the section. So $\chi(h_a)\ge5$ ✓.

**Theorem 3.1.** For every unit function $g$ on $Y$, **$\chi(g)\ge6$**. In particular the Veronese junk has $6\le\chi(Y)\le7$.

*Proof.* Section 2 and the cases above cover all 1023 directions. $\square$

## 4. Consequences

1. **The $PG(3,2)$-minus-spread tile is not a record (Proved).** Its efficiency is $225/(30+\chi(Y))\le225/36=6.25<120/19\approx6.316$. The record $120/19$ stands. (The upper bound is still route 22's $225/37\approx6.08$.)
2. **Route 36's Question 5.2 has a negative answer (Proved).** That question asked whether $\chi=\lceil(t-\tau_2)/2\rceil$ for codes of minimum distance $\ge8$. For $Y$, $\lceil(15-5)/2\rceil=5<6\le\chi$. The restriction bound is not the truth even for a $d=8$ code, matching the graphic evidence of route 38 §1.
3. **Junk rate.** $\chi(Y)/t\ge6/15=0.4>3/8$. So this dense $d=8$ configuration is *more* expensive per point than the record's $\Xi_6$ junk. The obstruction to beating $3/8$ is now visible beyond the tight-piece model of route 38 Thm 3.2 on one explicit dense example. This supports Conjecture 38.1 ($\rho\ge1/3$) with room to spare on $Y$.
4. **Why the argument is special to $Y$ (Proved, remark).** For $\mathrm{Ver}_{16}=Y\cup\{\varphi(0)\}$ the same Lemma-A route gives only 5. A 9-point closed independent set in the 9-dimensional quotient would be a hyperplane trace, i.e. a level set of a quadratic function on $\mathbb F_2^4$. All such level sets have **even** size. For $Y$ the 9 points arise as "10 zeros of a hyperbolic quadric minus the origin", which is exactly what removing $\varphi(0)$ buys. So $\chi(\mathrm{Ver}_{16})\in\{5,6\}$ stays open (route 38). Since $\chi(Y)\le\chi(\mathrm{Ver}_{16})+1$, **$\chi(\mathrm{Ver}_{16})=5$ would give $\chi(Y)=6$.**
5. **Upper bound: still 7.** The known decompositions are $C_a$ as $\Xi_6$ (3) plus an affine $W_7$ (4), or the two halves $x_4=0,1$ of $\mathrm{Ver}_{16}$ (3+3) minus the origin (+1). Route 38's $S_6$/$S_7$ pieces all leave unshared aux points (their Lemma 5.2). I found no 6-term decomposition. By item 4, one route to 6 is a 5-term decomposition of $\mathrm{Ver}_{16}$.

## Summary

**Main result: $\chi(Y)\ge6$ (Proved; Theorem 3.1).** More precisely, every unit-valued function on the 15-point Veronese set has stabilizer rank $\ge6$. So $\chi(Y)\in\{6,7\}$, and the $PG(3,2)$-minus-spread tile has efficiency $\le6.25$: **not a record**. $120/19$ stands.

**Method.**
- Lemma A (projection–separation) with the computational-basis Lagrangian. Killing any term by a Pauli with $X$-part $a$, then restricting transversally to $a$, leaves a unit function on the projection $\pi_a(Y)$ into $\mathbb F_2^{10}/\langle a\rangle$. There may be one merged point, whose value is possibly 0.
- A **hyperbolic-quadric section** gives a closed, affinely independent 9-subset: 9 nonzero zeros of a quadratic $\tilde q$ with 10 zeros, $\langle\tilde q,a\rangle=0$, containing no coset word. That is an affine $W_9$, of rank 5. Hence $\chi(Y)\ge1+5$.
- **Dictionary.** Directions $a\ne0$ are the even cosets of $\mathrm{RM}(1,4)$, i.e. degree-$\ge2$ parts $c_3+q_2$ of the ANF. The pairing is the top ANF coefficient of $\mathbf 1_U\tilde q$. Coset words inside $Z$ correspond to "$(c_3+q_2)\vert_O$ is linear".
- **Orbits under $GL_4(\mathbb F_2)$.** Each has an explicit witness, all checked by hand:
  - $a_1=0$, rank 2 and rank 4: 6-sets $Q$;
  - $a=\varphi(p)$: any hyperbolic $\tilde q$ through $p$;
  - the 56-lift orbits $q_2\in\{x_1x_2,\ x_1x_2+x_3x_4\}$ over $c_3=x_2x_3x_4$: $\tilde q=x_1x_3+x_2x_4+x_1$;
  - the 105 difference directions $a=\varphi(v_1)+\varphi(v_2)$: $\tilde q=x_1(1+x_3)+x_2(1+x_4)$, whose section avoids the merged point whatever its value.

**Consequences (Proved).**
- Route 36's Question 5.2 (restriction bound exact for $d\ge8$) is **false**, with $Y$ as a counterexample (5 vs $\ge6$).
- $Y$'s junk rate is $\ge0.4>3/8$, which supports Conjecture 38.1.
- The method gives nothing beyond 5 for $\mathrm{Ver}_{16}$, because quadric level sets have even size. $\chi(\mathrm{Ver}_{16})=5$ would give $\chi(Y)=6$.

**Open.** $\chi(Y)\in\{6,7\}$; $\chi(\mathrm{Ver}_{16})\in\{5,6\}$. Route 38's killing lemma and $S_m$ pieces were not needed for the lower bound. They are the natural tools for deciding 6 versus 7.

*Referee note.* The case checks to re-derive first are:
- the orbit normal forms in case B3 (stabilizer of $x_2x_3x_4$);
- the two ones-tables ($O$ for $x_1(1+x_3)+x_2x_4$ and for $x_1(1+x_3)+x_2(1+x_4)$);
- the pairing formula 1.4.

---

# Part 2: $\chi(Y)\in\{6,7\}$

## 5. No 6-term decomposition from tight pieces (Proved)

The tight pieces are route 38's L (line, 1 term, 2 points), Pl (plane, 1 term, 3 points + 1 aux), E ($S_5$, 2 terms, 5 points + 1 aux) and Q4 (2 terms, 4 points).

**Proposition 5.1.** No decomposition of a unit function on $Y$ into such pieces has 6 terms. Every point may be covered 1 or 3 times; aux points may be covered by any number $\ge2$ of pieces.

*Proof.* Write $r=2n_E+n_P+n_L+2n_Q=6$ and let $\kappa=5n_E+3n_P+2n_L+4n_Q$ be the coverage.
- A sum of $k$ units equals a unit only for odd $k$, so every point of $Y$ is covered an odd number of times. Hence $\kappa\equiv15\pmod2$ and $\kappa\ge15$. Substituting $r=6$ gives $\kappa=15+\tfrac12(n_P-n_L)-n_Q$, so $n_P\ge n_L+2n_Q$.
- Aux points need $\ge2$ covering pieces, and three units never sum to $0$.
- Two Pl pieces cannot share an aux point (route 38 Thm 3.2).
- Two E pieces sharing an aux point have 5-sets $A,B$ with $A\triangle B$ a relation, so $\lvert A\triangle B\rvert=8$ and $\lvert A\cap B\rvert=1$: they double-cover a point.

Hence $n_P\le n_E$, and $(n_E,n_P)\in\{(3,0),(2,2),(2,1),(2,0),(1,1),(1,0),(0,0)\}$.
- $(3,0)$: $\kappa=15$ exactly, so no double cover and no E–E sharing. The three aux points are then unshared. ✗
- $(2,2)$: $\kappa=16$ is even. ✗
- $(2,1)$ with $n_L=1$: $\kappa=15$. There are 3 aux incidences (E, E, Pl). They cannot all be absorbed, since a triple point is impossible and E–E sharing needs a double cover. ✗
- $(2,0)$, $(1,1)$, $(1,0)$, $(0,0)$ violate $n_P\ge n_L+2n_Q$. ✗ $\square$

So **a 6-term decomposition of $Y$, if it exists, must use slack pieces** ($S_6$, $S_7$, or supports that are not spanned by $Y$-points). This matches route 22's "E/P gives exactly 7" and makes it rigorous for 6.

## 6. Why the section method cannot give 7 (Proved, a cap)

A two-step Lemma A needs $\chi(h_a)\ge6$ for every $a$. The second kill projects $\pi_a(Y)$ to an 8-dimensional affine space.
- A closed affinely independent set there is either all points (only possible if $\le9$ points survive) or lies in a hyperplane, so it has $\le8$ points.
- Restriction bounds therefore give $\le4$ after the second step, and the method gives at most $1+1+4=6$.

Similarly, the **killing lemma** (route 38 Lemma 6.1) is empty at rank 6. Every hyperplane trace of $Y$ is:
- $\le10$ points (rank $\le5$);
- $Y$ minus an affine 2-flat not through 0: 11 points with one relation, rank $\lceil11/2\rceil-1=5$ (route 36 Thm 2.3);
- $Y$ minus a linear 2-flat: the petal configuration $[12,2,8]$, rank 5.

So no trace has rank $\ge6$. **Any proof of $\chi(Y)\ge7$ needs a non-restriction ingredient**, the same obstruction as for $D^7_2\ge6$.

## 7. Symmetric construction attempts via $\mathbb F_{16}$ (negative)

**The $\mathbb F_{16}$ model.** Quadratic functions on $\mathbb F_{16}$ are spanned by $\mathrm{Tr}(ax)$, $\mathrm{Tr}(bx^3)$ and $\mathrm{Tr}_{\mathbb F_4}(cx^5)$, of dimensions $4+4+2=10$. So $Y\cong\{(x,x^3,x^5):x\in\mathbb F_{16}^\ast\}$, with the Singer cycle $x\mapsto\lambda x$ acting linearly.

- **Norm orbits (E pieces).** The three $\mu_5$-orbits $O_c=\{x^5=c\}$ are 5 affinely independent points each, with sum $(0,0,c)$.
  - Three E pieces give 6 terms covering $Y$ exactly, plus junk at the 3 points $(0,0,c)$, $c\in\mathbb F_4^\ast$.
  - Those junk points are 3 affinely independent points, costing $\ge2$ more terms (8 in total).
  - For $\mathrm{Ver}_{16}$ the junk together with the origin is the 2-flat $0\times0\times\mathbb F_4$, so one plane term finishes: $\chi(\mathrm{Ver}_{16})\le7$. That is worse than the known 6.
- **Cube fibres (Pl pieces).** The five $\mu_3$-fibres $\{x:x^3=d\}$ are 3 points each, with aux $(0,d,0)$.
  - Five planes cover $Y$, with junk on $\{(0,d,0):d\in\mu_5\}$.
  - $\sum_{\mu_5}d=0$ is an *odd* relation, so these 5 points are affinely independent: cost 3, total 8.
- **Two norm orbits.** $O_c\cup O_{c'}$ contains no plane complement ($\mu_5x_0b$ spans $\mathbb F_{16}$ and so lies in no hyperplane), so it is 10 independent points. No saving there.

So the symmetric constructions give $\ge7$. A 6-term decomposition would have to break the $\mu_5$ and $\mu_3$ symmetries and use slack pieces with heavy aux sharing, which route 38 Lemma 5.2 restricts.

## Summary 2

**$\chi(Y)\in\{6,7\}$ is not decided.** The part-1 lower bound 6 stands. New in part 2:

**Proved.**
1. **No 6-term decomposition from tight pieces** (Prop 5.1: L, Pl, E, Q4, with points covered 1 or 3 times). The parity of coverage, the ban on Pl–Pl sharing and the double cover forced by E–E sharing exclude every piece count. So a 6 needs slack pieces ($S_6$, $S_7$, or supports with directions not spanned by $Y$).
2. **The method cannot give 7.** Two-step Lemma A with section bounds is capped at 6. The killing lemma is empty at rank 6, because every hyperplane trace of $Y$ has rank $\le5$ (10 independent points; 11 points with one relation; the petals). A proof of 7 needs a non-restriction ingredient.
3. **Symmetric ($\mathbb F_{16}$) constructions fail.** Norm-orbit E pieces or cube-fibre planes give 8 for $Y$ and 7 for $\mathrm{Ver}_{16}$.

**For route 38.** Nothing new on $\mathrm{Ver}_{16}$ beyond $\chi(\mathrm{Ver}_{16})\le6$ (known) and the remark that the section method is stuck at 5 for it (quadric level sets have even size, §4 item 4). $\chi(\mathrm{Ver}_{16})=5$ remains the most plausible route to $\chi(Y)=6$.

**Lean.** Weakly towards $\chi(Y)=7$: every structured attempt lands at 7 or 8, and tight pieces provably cannot give 6. Either value keeps the $PG(3,2)$ tile below $120/19$, so the tile question is settled regardless.
