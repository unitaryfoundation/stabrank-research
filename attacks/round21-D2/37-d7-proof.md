# Route 37: a clean proof that $\chi(D^7_2)\ge5$

Verified by routes 15 and 50, 2026-09-26.

Assembled from `01`, `03`, `12`, `14` and the referee file `15`, taking the shortest correct path and with the gap of `12` Thm 6.1 closed (§4.1). Pure reasoning. (The former [check] marks were resolved by the second reader, route 50.)

**Theorem.** $D^7_2=\sum_{\lvert x\rvert=2}\delta_x\in\mathbb C^{2^7}$ has stabilizer rank $\ge5$. With the known 6-term decomposition, $\chi(D^7_2)\in\{5,6\}$.

**Plan.**
- Suppose $D^7_2=\sum_{l=1}^4t_l$ with $t_l=c_l\omega_l\mathbf 1_{A_l}$.
- §2: move all supports into $V:=V_{\rm even}(7)$, and show every support has dimension $\ge3$ and is one of ten shapes. This uses $\gamma(3,4)=4$, proved in Appendix A.
- Let $n_6=\#\{l:A_l=V\}$. §4 excludes $n_6=4,3,2,1$ (a full-support term).
- §5 treats $n_6=0$. The hyperplane types $\{x_i=1\}$, $\{x_a+x_b=1\}$, $\{\lvert x_T\rvert\text{ odd}\}$ are excluded directly. Every remaining term lies in some $\{x_v=0\}$ or some $\{x_a=x_b\}$ and can be killed by a restriction that leaves a rank-3 decomposition of $W_6$ or $W_5$. These decompositions are rigid: their moduli are $\{1,\tfrac12,\tfrac12\}$. Requiring this for all four killed terms is impossible.

## 1. Preliminaries

**Notation.**
- Vectors are functions on $\mathbb F_2^n$. $\Lambda_2$ is the set of weight-2 points ("edges", $ij\leftrightarrow e_i+e_j$), and $E=\Lambda_2\subseteq\mathbb F_2^7$, so $\mathbf 1_E=D^7_2=\mathbf 1_{K_7}$.
- $U=\{\pm1,\pm i\}$. A *stabilizer function* on a flat $A$ (dimension $d$) is $c\,\omega\,\mathbf 1_A$ with $c\in\mathbb C^\ast$, $\omega=i^{\varphi}$, and in affine coordinates $\varphi(t)=\sum_k\ell_kt_k+2Q(t)$ with $\ell_k\in\mathbb Z_4$ and $Q$ an $\mathbb F_2$-quadratic. These are exactly the nonzero multiples of stabilizer states. In particular every term has **constant modulus** $m_l=\lvert c_l\rvert$ on its support.
- For $S\subseteq[n]$, $\mathrm{Even}(S)$ is the set of even-weight vectors supported in $S$, and $V_n=\mathrm{Even}([n])$.
- $X_{ab}=\{x_a=x_b\}\cap V_7$.

**(F1) Ratios.** For two stabilizer phases on one flat, $\omega_2/\omega_1=\kappa\,i^{\ell}(-1)^{q}$ with $\kappa\in U$, $\ell$ a $\{0,1\}$-valued affine function and $q$ quadratic. So $(\omega_2/\omega_1)^2=\pm(-1)^{\ell}$ is $\pm$ an affine character. A ratio taking values in $\{\pm1\}$ is $\pm(-1)^q$.

**(F2) Plane rule.** On a 2-flat $\{x,x+u,x+v,x+u+v\}$, $\omega(x)\omega(x+u+v)/(\omega(x+u)\omega(x+v))\in\{\pm1\}$, independent of $x$. It is bilinear in $(u,v)$ and multiplicative in $\omega$. Consequently, three equal values on a 2-flat force the fourth to be $\pm$ the same value.

**(F3) Translation.** If $u\in\vec A$ then $\omega(x+u)/\omega(x)=\kappa(-1)^{\lambda(x)}$ with $\lambda$ affine, because $\varphi(t+u)-\varphi(t)\equiv\text{const}+2\cdot\text{affine}\pmod4$.

**(F4) Unit sums.**
- $u+v\notin U$ for $u,v\in U$; indeed $\lvert u+v\rvert\in\{0,\sqrt2,2\}$. Likewise $\lvert1-u\rvert\in\{0,\sqrt2,2\}$.
- A sum of three elements of $U$ is never $0$: $\lvert\mathrm{Re}\rvert+\lvert\mathrm{Im}\rvert$ is odd.

**(R) Restriction.** For a flat $G$, $t_l\vert_G$ is a stabilizer function on $A_l\cap G$ or $0$. Hence if $\chi(\mathbf 1_{E\cap G})=k$, at least $k$ terms have $A_l\cap G\ne\emptyset$. Such a restricted decomposition is called *minimal* when exactly $k$ terms meet $G$.

**(Q) Quadrics.** On an $m$-flat with $m\ge3$, every quadric level set has even size, since $\mathrm{RM}(2,m)$ lies in the even-weight code. A nonempty proper level set has $\ge2^{m-2}$ points, with equality only for an $(m-2)$-flat. Sizes:
- on a 3-flat: $0,2,4,6,8$;
- on a 4-flat: $0,4,6,8,10,12,16$ (4 only for a 2-flat; a 6-point level set contains no 2-flat and spans the 4-flat);
- on a 5-flat: $0,8,12,16,20,24,32$.

**(Deg) Degree.** For $X\subseteq\mathbb F_2^d$, the coefficient of $x_1\cdots x_d$ in the algebraic normal form of $\mathbf 1_X$ is $\lvert X\rvert\bmod2$. So $\lvert X\rvert$ odd implies $\deg\mathbf 1_X=d$. A flat of codimension $c$ has an indicator of degree $c$. An affine basis $P$ of $\mathbb F_2^5$ (6 points) has $\deg\mathbf 1_P=4$: for $P=\{0,e_1,\dots,e_5\}$ the coefficient of $x_1x_2x_3x_4$ is $1+4\equiv1$.

**(G) Edges in flats** (route 5, Lemma 1.1 and Cor 1.2–1.3).
- A graph's edge set with $v$ vertices and $c$ components has affine hull of dimension $v-c-[\text{all components bipartite}]$.
- A 3-flat holds $\le6$ edges, with equality only for the hulls of $K_4$ (non-edges $0,1_P$) and of $K_{2,3}$.
- A 4-flat holds $\le10$ edges, with equality only for $\mathrm{Even}$ of a 5-set.
- A 5-flat holds $\le15$ edges, with equality only for $\mathrm{Even}$ of a 6-set.
- $\ge14$ edges in a 5-flat forces $\mathrm{Even}(S)$ with $\lvert S\rvert=6$.

**(W) Affinely independent points** (round 3-W, Theorem 2). If $P$ consists of $m$ affinely independent points and all $\alpha_p\ne0$, then $\chi(\sum_{p\in P}\alpha_p\delta_p)\ge\lceil m/2\rceil$, with equality for $\alpha\equiv1$. In particular $W_5$ and $W_6$ have rank 3.

## 1b. Local lemmas

**Lemma 1.1 (two-term flats).** Let $G$ be a flat of dimension $\ge3$ that lies in $A_l\cap A_m$ and meets no other support. Normalise $\rho=t_m/t_l$ on $G$. Then $\rho$ takes values in $U$. Either:
- (a) $\rho$ takes values in $\{\pm1\}$ on all of $G$; $E\cap G=\{\rho=1\}$ is a quadric level set of $G$ (possibly empty); and $t_l=\tfrac12$ on $E\cap G$, so $2c_l\omega_l\in U$ on $G$ if $E\cap G\ne\emptyset$; or
- (b) $\dim G=3$ and $E\cap G$ is a 2-flat.

*Proof.* $G\not\subseteq\Lambda_2$, so there is a zero $x$, and $t_m(x)=-t_l(x)$. Since $\omega_m/\omega_l$ takes values in $U$, so does $\rho$. Now $f=t_l(1+\rho)$ with $\lvert t_l\rvert$ constant, and $\lvert1+\rho\rvert\in\{0,\sqrt2,2\}$.
- All edges share one value of $\lvert1+\rho\rvert$, and every non-edge is a zero ($\rho=-1$).
- If an edge has $\rho=\pm i$: then no point has $\rho=1$, so $E\cap G=\{\rho^2=-1\}$. This is the complement of an affine hyperplane, a flat of dimension $\dim G-1$ inside $\Lambda_2$, hence $\dim G-1\le2$.
- Otherwise $\rho\in\{\pm1\}$ everywhere. This includes $E\cap G=\emptyset$, where $\rho\equiv-1$. By (F1), $\rho=\pm(-1)^q$. $\square$

**Lemma 1.2 (odd edge sets).** If $G\subseteq\Lambda_2$ and $\lvert G\rvert$ is odd and $\ge7$, then $\chi(\mathbf 1_G)\ge3$.

*Proof.* Rank 1 means $G$ is a flat in $\Lambda_2$, so $\lvert G\rvert\le4$. Let $\mathbf 1_G=t_1+t_2$.
- *Equal supports $A$:* by Lemma 1.1 (or directly when $\dim A\le2$), $G$ is a level set of even size, or a flat, or has $\le4$ points.
- *Nested $A_1\subsetneq A_2$:* $A_2\setminus A_1\subseteq G$ contains a flat of dimension $d_2-1$, so $d_2\le3$ and $\lvert G\rvert\le6$.
- *Neither contains the other:* on $A_l\setminus B$ ($B=A_1\cap A_2$) only $t_l$ lives, so $t_l\equiv1$ there and $t_l$ takes values in $U$. On $B$, (F4) forces $t_1+t_2=0$. So $G=A_1\triangle A_2$ has size $\lvert A_1\rvert+\lvert A_2\rvert-2\lvert B\rvert$, which is odd only if one support is a point $p\notin A_{\rm other}$. Then $\lvert G\rvert\le4+1$. $\square$

**Lemma 1.3 (free points).** Let $x\in A_l$ lie in no other support, and let $k$ be the number of other supports. Then there is a flat $G\ni x$ of codimension $\le k$ in $A_l$ that meets no other support. On $G$, $t_l\equiv1$ and $G\subseteq E$, so $\dim G\le2$ and $d_l\le k+2$.

*Proof.* For each other support $A_m$, in turn, pass to the part of the current flat that lies on the side of a hyperplane containing $A_m$ away from $x$. Such a hyperplane exists because $x\notin A_m$ and $A_m$ is an intersection of hyperplanes. Each step costs at most one dimension. $\square$

**Lemma 1.4 (three terms on a common flat).** Let $G$ be a flat on which exactly three terms live, all with support $\supseteq G$. The two ratio characters $(\omega_2/\omega_1)^2$, $(\omega_3/\omega_1)^2$ cut $G$ into $2^r$ pieces ($r\le2$), which are parallel flats. On a piece $P$, $\bar\omega_1f=c_1+\alpha_Ps+\beta_Pt$ with $s=(-1)^{q_2}$, $t=(-1)^{q_3}$.
- (i) If $\dim P\ge3$, exactly one sign pattern vanishes, and $E\cap P$ is a single quadric level set. In particular it has even size.
- (ii) If $r=2$, no three of the four pieces all contain a zero of $f$. (Any three of the four points of $\mathbb F_2^2$ form an "L": one of them differs from the other two in exactly the first, resp. exactly the second, coordinate. Take it as $P_{00}$ below.)

*Proof.* (i) $P\not\subseteq\Lambda_2$ gives a zero. Two zeros differing in one sign force $\alpha=0$ or $\beta=0$; differing in both, they force $c_1=0$. Nonzero cells are edges or empty, with $v\in U$. The single-flip values are $u_1=-2\alpha s_0$ and $u_2=-2\beta t_0$, and the double flip is $u_1+u_2$.
- If both single cells are nonempty, then $u_1,u_2\in U$, so $u_1+u_2\notin\{0\}\cup U$ by (F4) (it is nonzero since $c_1\ne0$). So the double cell is empty and $E\cap P=\{q_2+q_3=\text{const}\}$.
- If a single cell is empty, $E\cap P$ is a level set of the other $q$.

(ii) Moving to a piece where the first character changes multiplies $\alpha$ by $\pm i$. Subtracting the zero equations of $P_{00}$ and $P_{10}$ gives $\alpha(s-is')=\beta(t'-t)$. Since $\lvert s-is'\rvert=\sqrt2$, this forces $\sqrt2\lvert\alpha\rvert=2\lvert\beta\rvert$. Likewise $P_{01}$ gives $\sqrt2\lvert\beta\rvert=2\lvert\alpha\rvert$. Hence $\lvert\alpha\rvert=\lvert\alpha\rvert/2$, a contradiction. $\square$

**Lemma 1.5 (four terms on a common piece).** On a piece $P$ with $\bar\omega_1f=c+\alpha s+\beta t+\gamma w$ (all coefficients nonzero), the set $Z$ of vanishing sign patterns has minimum distance $\ge2$ and $\lvert Z\rvert\le3$.

*Proof.* A one-coordinate difference gives $2\alpha=0$ (or $2\beta=0$, $2\gamma=0$). A full parity class would give $4c=0$ by summing its four equations. $\square$

## 2. Normalising the supports

**Lemma 2.1 (supports in $V$).** Some 4-term decomposition has all supports inside $V=V_7$, provided $\chi(D^7_2)=4$.

*Proof.* $D^7_2$ is supported on $V$, and projecting with $\Pi_{+Z^{\otimes7}}$ (restriction to $V$) maps each term to a stabilizer function or $0$. Fewer than 4 surviving terms would contradict $\chi(D^7_2)\ge4$. That bound follows, for instance, from (R) and Appendix A, since $\{\lvert x_T\rvert\text{ odd}\}$ carries $W_3\otimes W_4$. $\square$

From now on $D^7_2=\mathbf 1_E=\sum_{l\le4}t_l$ with $A_l\subseteq V$, $\dim V=6$.

**Lemma 2.2 (no support in $\{\lvert x_T\rvert\text{ even}\}$).** For every 3-set $T$, all four supports meet $F_T=\{\lvert x_T\rvert\text{ odd}\}\cap V$.

*Proof.* $\mathbf 1_{E\cap F_T}$ is the indicator of the edges between $T$ and $[7]\setminus T$, i.e. $W_3\otimes W_4$. Its rank is 4 (Appendix A), so by (R) all four terms meet $F_T$. $\square$

**Proposition 2.3 (support shapes).** Every $A_l$ has dimension $\ge3$. Its linear span is one of $V$, $\{x_i=0\}$, $\{x_i=x_k\}$, $\{x_i=x_k=0\}$, $\{x_i=x_k=x_l\}$ (always intersected with $V$). $A_l$ is either that span or an affine hyperplane of it not through $0$.

*Proof.* Let $N_l\subseteq V^\ast=\mathbb F_2^7/\langle1^7\rangle$ be the annihilator of $\mathrm{span}(A_l)$. The classes of $V^\ast$ have weight pairs $\{1,6\}$, $\{2,5\}$, $\{3,4\}$. A class $\{3,4\}$ in $N_l$ means $A_l\subseteq\{\lvert x_T\rvert\text{ even}\}$ for a 3-set $T$, which Lemma 2.2 forbids.
- Each other class has a unique representative of weight $\le2$.
- The sum of two such representatives has weight $\le4$. It must not be of type $\{3,4\}$, so it has weight $\le2$.
- So the representatives form a subspace of $\mathbb F_2^7$ with all weights $\le2$. Such a subspace has dimension $\le2$: an echelon basis of a 3-dimensional one sums to weight $\ge3$.
- The possible $N_l$ are $0$, $\langle x_i\rangle$, $\langle x_i+x_k\rangle$, $\langle x_i,x_k\rangle$, $\langle x_i+x_k,x_i+x_l\rangle$. ($\langle x_i,x_k+x_l\rangle$ contains a weight-3 class.)
- Hence $\dim\mathrm{span}(A_l)\ge4$. $A_l$ equals its span or is an affine hyperplane of it avoiding $0$, so $\dim A_l\ge3$. $\square$

**The shapes.**
- Dimension 5, the hyperplanes of $V$:
  - Ha $=\{x_i=1\}$;
  - Hb $=\{x_a+x_b=1\}$;
  - Hc $=\{\lvert x_T\rvert\text{ odd}\}$ with $\lvert T\rvert=3$;
  - Z $=\{x_i=0\}$;
  - E $=X_{ik}$.
- Dimension $\le4$: every shape lies in some Z (types ZZ, Z$'$, ZZ$'$) or in some E (types T, T$'$, E$'$).
- **Key consequence.** Every support that is not $V$ and not of type Ha, Hb or Hc lies in some $\{x_v=0\}$ or some $X_{ab}$.

**Lemma 2.4 (hyperplane sections of $K_7$).** Up to $S_7$ the affine hyperplanes of $V$ and their sections are:

| hyperplane | section | edges | rank |
|---|---|---|---|
| $\{x_i=0\}$ | $K_6$ | 15 | $\ge3$ (Lemma 1.2) |
| $X_{ab}$ | $K_5\sqcup K_2$ | 11 | $\ge3$ (Lemma 1.2) |
| $\{\lvert x_T\rvert\text{ even}\}$ | $K_4\sqcup K_3$ | 9 | $\ge3$ (Lemma 1.2) |
| $\{x_i=1\}$ | star $K_{1,6}\cong W_6$ | 6 | 3 (W) |
| $\{x_a+x_b=1\}$ | $K_{2,5}$ | 10 | $\ge3$ (restricts to $W_5$ on $\{x_a=1,x_b=0\}$) |
| $\{\lvert x_T\rvert\text{ odd}\}$ | $K_{3,4}$ | 12 | 4 (App. A) |

So **every affine hyperplane of $V$ meets at least three supports** (by (R)). Equivalently, any two supports affinely span $V$, and no hyperplane of $V$ is seen by $\le2$ terms.

**Lemma 2.5 (level sets on 5-flats).** A quadric level set of a 5-flat that lies inside $\Lambda_2$ is empty.

*Proof.* By (Q) the size is $0,8,12$ or $\ge16$.
- $8$ is a 3-flat, impossible in $\Lambda_2$.
- $\ge16$ exceeds the 15 edges of a 5-flat (G).
- A 12-point level set has polar form of rank 4 with radical line $\{0,u\}$ and $Q\vert_{\{0,u\}}=0$, so it is a union of 6 pairs $\{x,x+u\}$ of edges. For $\lvert u\rvert=2$ ($u=ab$) the edge pairs are $\{aj,bj\}$, at most 5. For $\lvert u\rvert=4$ they are the 3 perfect matchings of $u$'s support. Neither gives 6. $\square$

## 3. Supports equal to $V$ ($n_6\ge1$)

### 3.1 $n_6=4$ (common support)

Write $\varphi_j=\omega_j/\omega_1=\kappa_j\,i^{\ell_j}(-1)^{q_j}$ ($j=2,3,4$) with $\ell_j$ $\{0,1\}$-valued affine and $q_j$ global quadratics on $V$ (F1). Let $r$ be the rank of the linear parts of $\ell_2,\ell_3,\ell_4$. The **pieces** are the $2^r$ common level sets, parallel flats of dimension $6-r$. On a piece $P$,
$$v_P:=\bar\omega_1f=c+\alpha_Ps+\beta_Pt+\gamma_Pw,\qquad s=(-1)^{q_2},\ t=(-1)^{q_3},\ w=(-1)^{q_4},$$
with $c=c_1$. Passing to a piece where $\ell_2$ changes multiplies $\alpha_P$ by $\pm i$, and similarly for $\beta,\gamma$; signs are absorbed into $s,t,w$ piece by piece. A point is an edge iff $v_P\in U$ at it, and a zero iff $v_P=0$. A sign pattern whose value is neither is **forbidden**, and its cell is empty. Every piece of dimension $\ge3$ contains a zero.

**$r\le1$ (pieces of dimension $\ge5$).** Let $Z$ be the set of zero patterns on $P$ (Lemma 1.5).
- Any level set $\{q_j=\text{const}\}$ (or $\{q_j+q_k=\text{const}\}$, $\{q_2+q_3+q_4=\text{const}\}$) of $P$ made of nonzero patterns only lies in $E$, hence is empty by Lemma 2.5 (or trivially when $\dim P=6$, where level sets have $\ge16$ points and are 4-flats or have $\ge24>21$ points).
- $\lvert Z\rvert=1$: $\{s\ne s_0\}$, $\{t\ne t_0\}$, $\{w\ne w_0\}$ are all empty, so $E\cap P=\emptyset$.
- $\lvert Z\rvert=2$: if the two zeros agree in $s$, then $\{s\ne s_0\}$ is empty, then $\{tw\ne t_0w_0\}$ is empty, and $E\cap P=\emptyset$. If $Z=\{z,-z\}$, then $\{st\ne\cdot\}$ and $\{sw\ne\cdot\}$ are empty, and again $E\cap P=\emptyset$.
- $\lvert Z\rvert=3$: $Z$ is three vertices of a parity class $C$, and the other class is empty. So $E\cap P\subseteq\mathrm{cell}(z^\ast)=\{q_2=a_P,q_3=b_P\}\cap P$ ($z^\ast$ the fourth vertex of $C$). Hence $\mathbf 1_{E\cap P}=(1+q_2+a_P)(1+q_3+b_P)\mathbf 1_{E\cap P\ne\emptyset}$.

So $\mathbf 1_E=\sum_P\mathbf 1_P(1+q_2+a_P)(1+q_3+b_P)$ over some pieces. $\mathbf 1_P$ is a product of $r$ affine functions, so $\deg\mathbf 1_E\le r+4\le5<6$. By (Deg), $\lvert E\rvert$ is even. But $\lvert E\rvert=21$. **Excluded.**

**$r=3$ (eight 3-dimensional pieces).** Normalise $\alpha=1$, put $x=\beta$, $y=\gamma$, and flip global signs so that $P_{000}$ has its zero at $(+,+,+)$: $c=-(1+x+y)$. Write $M=\{\mu_\pm=\tfrac{-1\pm i}2\}$, so $-1\pm i=2\mu_\pm$, $1/\mu_\pm=2\mu_\mp$, $\mu_+^2=-\tfrac i2$, $\mu_-^2=\tfrac i2$, $\mu_+\mu_-=\tfrac12$. The zero equations of $P_{100},P_{010},P_{001}$, minus that of $P_{000}$, give:
- (100): $x\in M$, or $y\in M$, or $x+y\in M$;
- (010): $x\in2M\cup2My\cup2M(1+y)$;
- (001): $y\in2M\cup2Mx\cup2M(1+x)$.

The cases:
- If $x\in M$: (010) gives $\lvert y\rvert\in\{\tfrac12,\tfrac{\sqrt5}2\}$, while (001) gives $\lvert y\rvert\in\{\sqrt2,1\}$. Symmetric for $y\in M$.
- If $x+y\in M$ and $x,y\notin M$:
  - $x\in2M$ puts $y\in\{\tfrac{1\pm i}2,\tfrac{1\pm3i}2\}$, not in the (001) sets, whose moduli are $\sqrt2,2,\sqrt2$.
  - $x\in2My$ gives $x+y=\pm iy\in M$, so $y\in-M$ with $\lvert y\rvert=\tfrac1{\sqrt2}$; again not in the (001) sets, whose moduli are $\sqrt2,\sqrt2,0\text{ or }2$.
  - Symmetrically for $y$.
  - Otherwise $x=p(1+y)$, $y=q(1+x)$ with $p,q\in2M$. For $p=q$, $x=y=\tfrac{-3\pm i}5$; for $p\ne q$, $\{x,y\}=\{-1\pm i\}$. In both, $x+y\notin M$.

**Excluded.**

**$r=2$ (four 4-dimensional pieces).** The values of $(\ell_2,\ell_3,\ell_4)$ form an affine plane of $\mathbb F_2^3$. Constants are absorbed into $\alpha,\beta,\gamma$, so the plane can be taken linear, $W$. Up to permuting the terms $2,3,4$ there are three types:
- I: $W=\{000,100,010,110\}$;
- II: $W=\{000,100,011,111\}$;
- III: $W=$ the even-weight plane.

Normalise $\alpha=1$, $b=\beta$, $g=\gamma$, with the zero of $P_{000}$ at $(+,+,+)$, so $c=-(1+b+g)$. **The true edge condition becomes $v\in\lambda U$ for a fixed, unknown $\lambda$** ($\lambda=1/\alpha$ before normalising). Subtracting the $P_{000}$ equation from the other three pieces' zero equations (each $\mu$ below denotes some element of $M$):
- I: $\mu\in\{b,g,b+g\}$; $\ b\mu'\in\{1,g,1+g\}$; $\ \mu''+b\mu'''\in\{0,g\}$.
- II: $\mu\in\{b,g,b+g\}$; $\ b\mu'+g\mu''\in\{0,1\}$; $\ \mu'''+b\mu^{(4)}+g\mu^{(5)}=0$.
- III: $\mu+b\mu'\in\{0,g\}$; $\ \mu''+g\mu'''\in\{0,b\}$; $\ b\mu^{(4)}+g\mu^{(5)}\in\{0,1\}$.

**Lemma 3.1 (solutions).** Up to complex conjugation, and the swap $b\leftrightarrow g$ in types II and III, the solutions with $c\ne0$ are:
- **I:** $S_1=(\mu_+,-\tfrac i2)$; $S_2=(\mu_+,-\tfrac12)$; $S_3=(-1+i,\mu_-)$; $S_4=(i,\mu_-)$; $S_5=(-1,\mu_+)$; $S_6=(-1+i,\tfrac{1-i}2)$; $S_7=(-1,\tfrac{1+i}2)$.
- **II:** $(\mu_+,\mu_+)$, $(\mu_+,-\mu_+)$, $(\mu_+,-\mu_-)$, and $U_1=(-\tfrac12,\tfrac i2)$. The pair $(\mu_+,\mu_-)$ has $c=0$.
- **III:** $(-1,-1)$, $(-1,i)$, $(i,-i)$, $(-1,1)$ (the orbits give 9 solutions in all).

*Proof* (each branch recomputed by hand in `15` §2 and §8).
- **I.**
  - (1a) $b\in M$: then $b\mu'\ne1$ and $\mu''+b\mu'''\ne0$. Intersecting $\{b\mu',b\mu'-1\}$ with $\{\mu''+b\mu'''\}$ gives $g\in\{-\tfrac12,-\tfrac i2\}$ (for $b=\mu_+$).
  - (1b) $g\in M$: $b\in2M\cup\{g/\mu'\}\cup\{(1+g)/\mu'\}$. The third relation leaves $S_3,S_4,S_5$.
  - (1c) $b+g\in M$, $b,g\notin M$: gives $S_6,S_7$. The branches $b=\pm i$ fall back to (1b), and $b=1$ fails.
- **II.**
  - (1a) $b=\mu_+$: the third relation gives $g\in\pm M\cup\{\tfrac{-3-i}2,\tfrac{1-3i}2\}$, and the second kills the last two.
  - (1c): $b\in\{-\tfrac12,-\tfrac12+i,\pm\tfrac i2\}\cap\{\tfrac i2,-1+\tfrac i2,\pm\tfrac12\}$.
- **III.** The four branches of (R1)/(R2) $\in\{0,g\}\times\{0,b\}$:
  - both $0$: $b,g\in\{-1,\pm i\}$ minus $(\pm i,\pm i)$ with equal signs;
  - mixed: adds $(-1,1)$ and $(1,-1)$; the candidates $-2\mp i$, $1\mp2i$ fail (R3);
  - both nonzero: candidates $-1-2i$, $\tfrac{-2+i}5$, $\tfrac{1+2i}5$, $\tfrac{-4-3i}5$, $\tfrac{-1-2i}5$ all fail (R3), or reproduce listed solutions. $\square$

**Parity criterion.** On a 4-flat $P$, $\lvert\mathrm{cell}(z)\rvert\equiv L(z)\pmod2$ for an affine $L:\mathbb F_2^3\to\mathbb F_2$. To see this, expand $\prod_j(1+q_j+z_j)$; only its degree-4 part contributes to the top coefficient. Forbidden cells are empty, so $L=0$ on the forbidden set $F$. Hence
$$\lvert E\cap P\rvert\equiv\sum_{z\in N}L(z),\qquad N=\{z:v_P(z)\in\lambda U\}.$$
Relative to the zero $z_0$ of $P$, write patterns as flip sets $S\subseteq\{1,2,3\}$ with $v(S)=\sum_{j\in S}d_j$ and $d_j=-2\sigma_j\cdot(\text{coefficient }j)$. Group the nonzero values into classes $\lambda U$. Put $\mathcal A=Z\cup N$. The sum is even in each of these situations:
- (α) $\lvert\mathcal A\rvert\le3$, or (β) $\lvert\mathcal A\rvert=4$ and $\mathcal A$ is not an affine plane. Then $F$ affinely spans $\mathbb F_2^3$, so $L\equiv0$.
- (γ) $N$ is an affine plane. The sum of any affine function over an affine plane is $0$.
- (δ) $F$ spans a plane $H$ (so $L\in\{0,\mathbf 1_{H^c}\}$), and $\lvert N\cap H^c\rvert$ is even.

**Lemma 3.2 (per-piece tables; recomputed independently in `50`).**
- Pieces are listed as $\varepsilon\in W$, with coefficients $(i^{\varepsilon_2},i^{\varepsilon_3}b,i^{\varepsilon_4}g)$ (type I: $\varepsilon_4=0$). The table gives the increments $d$ at the piece's zero, the zero set $Z$ (as flip sets), and the classes with $\ge2$ members.
- Every class not listed is a singleton. A singleton class gives $\lvert\mathcal A\rvert\le\lvert Z\rvert+1\le3$ (α), or, with $\lvert Z\rvert=3$, the exceptional case below.
- Conjugate and swapped solutions give conjugate or permuted tables.

| sol. | piece | $d$ | $Z$ | classes (reason) |
|---|---|---|---|---|
| $S_1$ | 000 | $(-2,1-i,i)$ | $\emptyset$ | $U$:$\{3,23,123\}$ (β); $(1+i)U$:$\{2,12\}$ (α) |
| | 100 | $(-2i,-1+i,i)$ | $\emptyset$ | $U$:$\{3,13,123\}$ (β); $\{2,12\}$ (α) |
| | 010 | $(-2,1+i,-i)$ | $\emptyset$ | $U$:$\{3,23,123\}$ (β); $\{2,12\}$ (α) |
| | 110 | $(2i,-1-i,-i)$ | $\emptyset$ | $U$:$\{3,13,123\}$ (β); $\{2,12\}$ (α) |
| $S_2$ | 000 | $(-2,1-i,1)$ | $\emptyset$ | $U$:$\{3,13,123\}$ (β); $\{2,12\}$ (α) |
| | 100 | $(-2i,-1+i,1)$ | $\emptyset$ | $U$:$\{3,23,123\}$ (β); $\{2,12\}$ (α) |
| | 010 | $(2,-1-i,-1)$ | $\emptyset$ | $U$:$\{3,13,123\}$ (β); $\{2,12\}$ (α) |
| | 110 | $(-2i,1+i,-1)$ | $\emptyset$ | $U$:$\{3,23,123\}$ (β); $\{2,12\}$ (α) |
| $S_3$ | 000 | $(-2,2-2i,1+i)$ | $\emptyset$ | $2U$:$\{1,12\}$ (α); $(1+i)U$:$\{3,13,123\}$ (β) |
| | 100 | $(2i,2-2i,-1-i)$ | $\emptyset$ | $2U$:$\{1,12\}$; $(1+i)U$:$\{3,13,123\}$ (β) |
| | 010 | $(2,-2-2i,1+i)$ | $\emptyset$ | $2U$:$\{1,12\}$; $(1+i)U$:$\{3,23,123\}$ (β) |
| | 110 | $(-2i,2+2i,-1-i)$ | $\emptyset$ | $2U$:$\{1,12\}$; $(1+i)U$:$\{3,23,123\}$ (β) |
| $S_4$ | 000 | $(-2,-2i,1+i)$ | $\emptyset$ | $2U$:$\{1,2\}$ (α); $(1+i)U$:$\{3,13,23,123\}$ (γ) |
| | 100 | $(-2i,2i,-1-i)$ | $\{\emptyset,12\}$ | $2U$:$\{1,2\}$ (δ); $(1+i)U$:$\{3,23,123\}$ (δ) |
| | 010 | $(-2,2,-1-i)$ | $\{\emptyset,12\}$ | as 100 |
| | 110 | $(-2i,-2,1+i)$ | $\emptyset$ | as 000 |
| $S_5$ | 000 | $(-2,2,1-i)$ | $\{\emptyset,12\}$ | $2U$:$\{1,2\}$ (δ); $(1+i)U$:$\{3,13,123\}$ (δ) |
| | 100 | $(-2i,2,-1+i)$ | $\emptyset$ | $2U$:$\{1,2\}$ (α); $(1+i)U$:$\{3,13,23,123\}$ (γ) |
| | 010 | $(2,-2i,-1+i)$ | $\emptyset$ | as 100 |
| | 110 | $(-2i,2i,1-i)$ | $\{\emptyset,12\}$ | $2U$:$\{1,2\}$ (δ); $(1+i)U$:$\{3,23,123\}$ (δ) |
| $S_6$ | 000 | $(-2,2-2i,-1+i)$ | $\emptyset$ | $2U$:$\{1,12\}$; $(1+i)U$:$\{3,23,123\}$ (β) |
| | 100 | $(-2i,-2+2i,1-i)$ | $\emptyset$ | $2U$:$\{1,12\}$; $(1+i)U$:$\{3,23,123\}$ (β) |
| | 010 | $(2,-2-2i,-1+i)$ | $\emptyset$ | $2U$:$\{1,12\}$; $(1+i)U$:$\{3,13,123\}$ (β) |
| | 110 | $(2i,-2-2i,1-i)$ | $\emptyset$ | $2U$:$\{1,12\}$; $(1+i)U$:$\{3,13,123\}$ (β) |
| $S_7$ | 000 | $(-2,2,-1-i)$ | $\{\emptyset,12\}$ | $2U$:$\{1,2\}$ (δ); $(1+i)U$:$\{3,23,123\}$ (δ) |
| | 100 | $(-2i,-2,1+i)$ | $\emptyset$ | $2U$:$\{1,2\}$; $(1+i)U$:$\{3,13,23,123\}$ (γ) |
| | 010 | $(-2,-2i,1+i)$ | $\emptyset$ | as 100 |
| | 110 | $(-2i,2i,-1-i)$ | $\{\emptyset,12\}$ | as 000 |
| II $(\mu_+,\mu_+)$ | 000 | $(-2,1-i,1-i)$ | $\emptyset$ | $2U$:$\{1,123\}$ (α); $(1+i)U$:$\{2,3,12,13\}$ (γ) |
| | 100 | $(-2i,1-i,-1+i)$ | $\{\emptyset,23\}$ | $2U$:$\{1,123\}$ (δ); $(1+i)U$:$\{2,3,13\}$ (δ) |
| | 011 | $(2,-1-i,-1-i)$ | $\emptyset$ | as 000 |
| | 111 | $(-2i,1+i,-1-i)$ | $\{\emptyset,23\}$ | $2U$:$\{1,123\}$ (δ); $(1+i)U$:$\{2,3,12\}$ (δ) |
| II $(\mu_+,-\mu_+)$ | 000 | $(-2,1-i,-1+i)$ | $\{\emptyset,23\}$ | $2U$:$\{1,123\}$ (δ); $(1+i)U$:$\{2,3,12\}$ (δ) |
| | 100 | $(-2i,-1+i,-1+i)$ | $\emptyset$ | $2U$:$\{1,123\}$ (α); $(1+i)U$:$\{2,3,12,13\}$ (γ) |
| | 011 | $(-2,1+i,-1-i)$ | $\{\emptyset,23\}$ | as 000 |
| | 111 | $(2i,-1-i,-1-i)$ | $\emptyset$ | as 100 |
| II $(\mu_+,-\mu_-)$ | 000 | $(-2,1-i,-1-i)$ | $\emptyset$ | $2U$:$\{1,23\}$ (α); $(1+i)U$:$\{2,3,12\}$ (β) |
| | 100 | $(-2i,-1+i,-1-i)$ | $\emptyset$ | $2U$:$\{1,23\}$; $(1+i)U$:$\{2,3,12\}$ (β) |
| | 011 | $(-2,-1-i,1-i)$ | $\emptyset$ | $2U$:$\{1,23\}$; $(1+i)U$:$\{2,3,13\}$ (β) |
| | 111 | $(-2i,-1-i,-1+i)$ | $\emptyset$ | $2U$:$\{1,23\}$; $(1+i)U$:$\{2,3,13\}$ (β) |
| II $U_1$ | 000 | $(-2,1,-i)$ | $\emptyset$ | $U$:$\{2,3,12\}$ (β); $(1+i)U$:$\{23,123\}$ (α) |
| | 100 | $(-2i,-1,i)$ | $\emptyset$ | $U$:$\{2,3,13\}$ (β); $\{23,123\}$ (α) |
| | 011 | $(-2,-i,1)$ | $\emptyset$ | $U$:$\{2,3,13\}$ (β); $\{23,123\}$ (α) |
| | 111 | $(-2i,i,-1)$ | $\emptyset$ | $U$:$\{2,3,12\}$ (β); $\{23,123\}$ (α) |
| III $(-1,-1)$ | 000 | $(-2,2,2)$ | $\{\emptyset,12,13\}$ | $2U$:$\{1,2,3,123\}$ (γ); $4U$:$\{23\}$ (**exc.**) |
| | 110 | $(-2i,2i,2)$ | $\{\emptyset,12\}$ | $2U$:$\{1,2,3,123\}$ (γ); $2\sqrt2$-class $\{13,23\}$ (δ) |
| | 101 | $(-2i,2,2i)$ | $\{\emptyset,13\}$ | $2U$ (γ); $\{12,23\}$ (δ) |
| | 011 | $(2,2i,-2i)$ | $\{\emptyset,23\}$ | $2U$ (γ); $\{12,13\}$ (δ) |
| III $(-1,i)$ | 000 | $(-2,2,-2i)$ | $\{\emptyset,12\}$ | $2U$ (γ); $\{13,23\}$ (δ) |
| | 110 | $(-2i,2i,-2i)$ | $\{\emptyset,12,23\}$ | $2U$ (γ); $4U$:$\{13\}$ (**exc.**) |
| | 101 | $(-2i,2,-2)$ | $\{\emptyset,23\}$ | $2U$ (γ); $\{12,13\}$ (δ) |
| | 011 | $(-2,-2i,2)$ | $\{\emptyset,13\}$ | $2U$ (γ); $\{12,23\}$ (δ) |
| III $(i,-i)$ | 000 | $(-2,-2i,2i)$ | $\{\emptyset,23\}$ | $2U$ (γ); $\{12,13\}$ (δ) |
| | 110 | $(-2i,-2,2i)$ | $\{\emptyset,13\}$ | $2U$ (γ); $\{12,23\}$ (δ) |
| | 101 | $(-2i,2i,-2)$ | $\{\emptyset,12\}$ | $2U$ (γ); $\{13,23\}$ (δ) |
| | 011 | $(-2,2,-2)$ | $\{\emptyset,12,23\}$ | $2U$ (γ); $4U$:$\{13\}$ (**exc.**) |
| III $(-1,1)$ | 000 | $(-2,2,-2)$ | $\{\emptyset,12,23\}$ | $2U$ (γ); $4U$:$\{13\}$ (**exc.**) |
| | 110 | $(-2i,2i,-2)$ | $\{\emptyset,12\}$ | $2U$ (γ); $\{13,23\}$ (δ) |
| | 101 | $(-2i,-2,2i)$ | $\{\emptyset,13\}$ | $2U$ (γ); $\{12,23\}$ (δ) |
| | 011 | $(-2,2i,-2i)$ | $\{\emptyset,23\}$ | $2U$ (γ); $\{12,13\}$ (δ) |

Notes on the reasons.
- In type III the $2U$ class is always the set of odd flip-sets, an affine plane (γ). The $2\sqrt2$-pairs together with $Z$ form the even-weight plane; there $F$ is the odd plane and $\lvert N\rvert=2$ (δ).
- In the (δ) rows with $Z=\{\emptyset,12\}$ and $N=\{1,2\}$, $F$ is the plane $z_3=1$ and $N\cap H^c=\{1,2\}$.
- In the (δ) rows with $N$ a 3-set containing $3$ and $123$, the plane $H=\mathrm{aff}(F)$ has $H^c\cap N=\{3,123\}$ (in type II, $\{2,3\}$).

**Exceptional class.** The class $4U$ occurs, in each type-III solution, on **exactly one** piece. If $\lambda U=4U$, every other piece has $E\cap P=\emptyset$, so $E$ lies in a single 4-flat. But $\mathrm{aff}(E)=V$ is 6-dimensional. Contradiction.

**Conclusion for $r=2$.** Every piece has $\lvert E\cap P\rvert$ even, so $\lvert E\rvert$ is even. But $\lvert E\rvert=21$. **Excluded.**

*Remark.* `12` Thm 6.1 is the same statement. Its proof silently took $\lambda\in U$. That is exactly the gap closed here: with $\lambda$ free, the sieve-type class $4U$ does occur, and it is killed by the hull.

So $n_6=4$ is impossible.

### 3.2 $n_6=3$

**Lemma 3.3.** No affine hyperplane $F$ of $V$ carries exactly three terms whose supports all contain $F$.

*Proof.* Apply Lemma 1.4 on $F$.
- If $r_F=2$, the pieces are 3-flats and all contain zeros, contradicting 1.4(ii).
- If $r_F=0$, $E\cap F$ is a level set of a 5-flat inside $\Lambda_2$, hence empty (Lemma 2.5). But every section has $\ge6$ edges.
- If $r_F=1$, $E\cap F=L_0\sqcup L_1$ with $L_j$ a level set of the 4-flat half $F_j$. By (Q), each $L_j$ has size $0,4$ (a 2-flat), $6$ (no 2-flat, spanning $F_j$), $8$ or $10$. The sections of Lemma 2.4:
  - $K_6$, $K_5\sqcup K_2$, $K_4\sqcup K_3$ are odd.
  - $K_{3,4}$ has rank $4>3$.
  - Star: its 6 points are affinely independent, so it contains no 2-flat, and 6 of them span 5 dimensions. Hence $L_0=L_1=\emptyset$.
  - $K_{2,5}$ (hubs $a,b$): the hyperplanes of its hull split it as $2k\,\vert\,10-2k$ (functional $x_R$, $R$ inside the non-hubs) or $5\vert5$ (functional $x_a+x_R$). The $0\vert10$ split is impossible, since the hull is 5-dimensional. $2\vert8$ has a part of size 2. In $4\vert6$ the 6-part is a $K_{2,3}$, whose hull is 3-dimensional. $5\vert5$ is odd.
  - None works. $\square$

**Theorem 3.4.** $n_6=3$ is impossible.

*Proof.* The proper $A_4$ lies in an affine hyperplane of $V$. The complementary hyperplane carries only the three full terms, contradicting Lemma 3.3. $\square$

### 3.3 $n_6=2$

Let $A_1=A_2=V$ and $A_3,A_4$ proper. On $V$ put $\rho=t_2/t_1$.

**Lemma 3.5.** Let $F$ be an affine hyperplane of $V$ missing $A_4$, and $B=A_3\cap F$.
- (a) $\emptyset\ne B\ne F$ and $\lvert B\rvert\ge4$.
- (b) If $\lvert B\rvert\le8$: $\rho^2\equiv1$ on $F$. $T:=\{\rho=1\}\cap F$ is a quadric level set of $F$, and $u:=2c_1\omega_1$ takes values in $U$ on $F$. Either $E\cap F=T\triangle B$, or $B$ is a 2-flat of edges inside $T$ and $E\cap F=T$.
- (c) If $\lvert B\rvert=16$: $\lvert E\cap F\rvert$ is even. Also, $E\cap(F\setminus B)$ is empty or a quadric level set of the 4-flat $F\setminus B$.

*Proof.*
- (a) $B=\emptyset$ gives a two-term hyperplane (Lemma 2.4). $B=F$ gives $A_3=F$, contradicting Lemma 3.3. $\lvert B\rvert\ge4$ because $\dim A_3\ge3$.
- (b) Every $x\in F\setminus B$ lies in a 4-flat of $F$ missing $B$. Lemma 1.1(a) applies there (dimension 4), so $\rho\in\{\pm1\}$ on $F\setminus B$, which is more than half of $F$. So the affine character $\rho^2$ is $\equiv1$ on $F$, and $\rho=\pm(-1)^q$. Terms 1+2 equal $u\mathbf 1_T$ on $F$.
  - If $T\setminus B=\emptyset$, then $E\cap F\subseteq B$, at most 6 edges in a flat of dimension $\le3$. Only the star has 6, and it spans 5 dimensions. So some $x\in T\setminus B$ is an edge, $u(x)=1$, and $u$ takes values in $U$.
  - On $B$, $f=u\mathbf 1_T+t_3$. If $B\not\subseteq T$: at $B\setminus T$, $f=t_3\ne0$, so $t_3=1$ there and $t_3$ takes values in $U$. Then $u+t_3\ne1$ on $B\cap T$ (F4), so those points are zeros, and $E\cap F=T\triangle B$.
  - If $B\subseteq T$: zeros need $\lvert t_3\rvert=1$, and edges need $\lvert t_3\rvert=\lvert1-u\rvert\in\{\sqrt2,2\}$. So $B$ is all zeros ($E\cap F=T\setminus B$) or all edges (a 2-flat in $\Lambda_2$, and $E\cap F=T$).
- (c) $F\setminus B$ is a two-term 4-flat: Lemma 1.1(a), an even level set. $B$ is a three-term 4-flat (Lemma 1.4). For $r_B\le1$ the pieces have dimension $\ge3$ and even edge sets. For $r_B=2$ the pieces are parallel 2-flats, and a zero-free piece is a $C_4$ inside $\Lambda_2$. A $C_4$ $\{ac,ad,bc,bd\}$ is determined by its direction set $\{ab,cd,abcd\}$, so two parallel ones cannot both occur. Hence three pieces have zeros, contradicting 1.4(ii). $\square$

**Theorem 3.6.** $n_6=2$ is impossible.

*Proof.*
**Step 1: $A_3,A_4$ lie in some $X_{ab}$.** By §2 every proper support lies in some $\{x_v=0\}$, lies in some $X_{ab}$, or is of type Ha, Hb or Hc, i.e. lies in $\{\lvert x_T\rvert\text{ odd}\}$ with $\lvert T\rvert\in\{1,2,3\}$. Take $A_4$; $A_3$ is symmetric.
- If $A_4\subseteq\{x_v=0\}$, use $F=\{x_v=1\}$, where $E\cap F$ is the star, an affine basis of $F$ with $\deg=4$ (Deg).
  - In case (b), $\lvert T\rvert=6$ is not a level-set size of a 5-flat. And $\deg(\mathbf 1_T+\mathbf 1_B)\le\max(2,\operatorname{codim}_FB)\le3$.
  - In case (c), $E\cap(F\setminus B)$ is a level set of a 4-flat inside the star. Such a set is empty: the star has no 2-flat, and a 6-point level set would be the whole star, which spans 5 dimensions. So the star lies in the 4-flat $B$, which is impossible.
- If $A_4\subseteq\{\lvert x_T\rvert\text{ odd}\}$, use $F=\{\lvert x_T\rvert\text{ even}\}$ with $\lvert E\cap F\rvert\in\{15,11,9\}$ odd. Case (b) gives $\lvert T\triangle B\rvert\equiv\lvert B\rvert\equiv0$ or $\lvert T\rvert$ even. Case (c) gives even.

**Step 2: $A_3\subseteq X_{ab}$ and $A_4\subseteq X_{cd}$ with $\{a,b\}\cap\{c,d\}=\emptyset$.** Put $\alpha=x_a+x_b$, $\gamma=x_c+x_d$. The flat $\{\alpha=\gamma=1\}\cap V$ misses $A_3$ and $A_4$.
- If $\{a,b\}=\{c,d\}$, it is the hyperplane $\{\alpha=1\}$, seen by two terms. This contradicts Lemma 2.4.
- If $b=d$ (one shared vertex), it is a two-term 4-flat with the 5 edges $bj$ ($j\notin\{a,b,c\}$) and $ac$. An odd number is not a level set (Lemma 1.1(a), (Q)).

**Step 3: $A_4\in\{X_{cd},\ X_{cd}\cap\{\alpha=1\}\}$ (and symmetrically for $A_3$).** Take $F=\{\alpha=1\}$ (it misses $A_3$), with $E\cap F=K_{2,5}$ (hubs $a,b$), and $B=A_4\cap F\subseteq X_{cd}\cap F$, a 4-flat.
- Case (b), $E\cap F=T$: impossible, since $\lvert T\rvert=10$ is not a size.
- Case (b), $\lvert B\rvert=4$: $\lvert T\rvert=6+2\lvert T\cap B\rvert\in\{8,12\}$.
  - $\lvert T\rvert=8$ gives 7 edges in the 3-flat $T$. Impossible.
  - $\lvert T\rvert=12$: $T$ is 6 pairs $\{x,x+u\}$ (Lemma 2.5) containing 9 edges, so at least 3 pairs are edge–edge and $u=ab$. Translation by $ab$ maps edges of $K_{2,5}$ to edges and non-edges of $F$ to non-edges, so $T$ contains an even number of edges, not 9.
- Case (b), $\lvert B\rvert=8$: $\lvert T\rvert=2+2\lvert T\cap B\rvert\equiv0\pmod4$ forces $\lvert T\cap B\rvert$ odd. But $T\cap B$ is a level set of a 3-flat, which is even.
- So case (c) holds: $B=X_{cd}\cap F$, and the list follows from Prop 2.3.

**Step 4.** With $a,b,c,d=1,2,3,4$ and $J'=\{5,6,7\}$, the cosets $Q_{\alpha\gamma}$ of $\{\alpha=\gamma=0\}$ carry:
- $Q_{11}$: $C_4=\{13,14,23,24\}$, terms $1,2$;
- $Q_{01}$: $K_{2,3}(\{3,4\};J')$, terms $1,2,3$;
- $Q_{10}$: $K_{2,3}(\{1,2\};J')$, terms $1,2,4$;
- $Q_{00}$: $\{12,34,56,57,67\}$, terms $1,2$, plus $3$ iff $A_3=X_{12}$, plus $4$ iff $A_4=X_{34}$.

If $Q_{00}$ carried 2 or 3 terms, its edge count would be even (Lemma 1.1(a), or Lemma 1.4 with $r\le1$). The case $r=2$ is excluded by 1.4(ii), because the 5 edges contain no $C_4$, so every 2-flat piece has a zero. But 5 is odd. So $A_3=X_{12}$ and $A_4=X_{34}$.

**Step 5.** $Q_{11}$ is a two-term 4-flat with 12 non-edges. So $\rho\in\{\pm1\}$ there, $\{\rho=1\}\cap Q_{11}=C_4$, and $u=2c_1\omega_1=1$ on $C_4$, so $u$ takes values in $U$. Let $F=\{\gamma=1\}=Q_{01}\sqcup Q_{11}$ (it misses $A_4$). The affine character $\rho^2$ is $1$ on the half $Q_{11}$.
- (A) $\rho^2\equiv1$ on $F$. Then $T=\{\rho=1\}\cap F$ is a level set of $F$. As in Lemma 3.5(b), $E\cap Q_{01}=Q_{01}\setminus T$ (the alternative makes $Q_{01}$ all zeros or all edges). So $\lvert T\rvert=4+10=14$, which is not a size.
- (B) $\rho^2=-1$ on $Q_{01}$. Then $\rho=i(-1)^q$ there with $q$ quadratic, and terms 1+2 equal $\tfrac u2(1+\rho)=\tfrac{1+i}2\,i^{D}$ with $D=U-q$ ($u=i^U$).
  - Zeros force $t_3=-\tfrac{1+i}2i^{D}$, so $t_3=\tfrac{1+i}2i^{E_3}$ with $E_3=D+2$.
  - Edges need $i^D+i^{E_3}=1-i$, i.e. $\{D,E_3\}=\{0,3\}$.
  - So $E_3\equiv U+q+\mathbf 1_K\pmod2$, with $K=K_{2,3}$. Since $E_3\bmod2$ and $U\bmod2$ are affine, $\mathbf 1_K$ would be quadratic on $Q_{01}$.
  - But in coordinates $(y_1,x_3,z_5,z_6)$ of $Q_{01}$ ($x_1=x_2=y_1$, $x_4=1+x_3$, $z_7=1+z_5+z_6$), $\mathbf 1_K=(1+y_1)(1+z_5z_6)$, which is cubic. $\square$

### 3.4 $n_6=1$

**Lemma 3.7 (coset sections).** Let $W\le V$ be a 4-dimensional linear subspace. Its four cosets are the sections of a colouring $\sigma:[7]\to\mathbb F_2^2$ whose image lies in no affine line. With class sizes $(n_1,..,n_4)$, the edge counts are $\sum\binom{n_i}2$ (coset of $0$) and $n_pn_q+n_rn_s$ (the other three). The seven possibilities are:

| classes | counts |
|---|---|
| $(5,1,1,0)$ | $(10;5,5,1)$ |
| $(4,2,1,0)$ | $(7;8,4,2)$ |
| $(4,1,1,1)$ | $(6;5,5,5)$ |
| $(3,3,1,0)$ | $(6;9,3,3)$ |
| $(3,2,2,0)$ | $(5;6,6,4)$ |
| $(3,2,1,1)$ | $(4;7,5,5)$ |
| $(2,2,2,1)$ | $(3;6,6,6)$ |

Every coset has an edge. Call a coset *valid* if its edge set is a nonempty quadric level set (size 4 and a 2-flat; or 6, containing no 2-flat and spanning the coset; or 8; or 10).
- The valid ones are $K_5$ (10), $K_{2,4}$ (8), $2K_3$ (6) and $C_4$ (4).
- Invalid: odd counts; $K_4$ and $K_{2,3}$ (hull dimension 3); $C_4\sqcup P_2$ (contains a 2-flat); $K_{1,4}$ and triangle+edge (not 2-flats); 2 edges.
- **So each row has at most one valid coset.**

**Theorem 3.8.** $n_6=1$ is impossible.

*Proof.* Let $A_1=V$. By Lemma 1.3, any point of $V$ outside $A_2\cup A_3\cup A_4$ would give a flat of dimension $\ge3$ inside $E$. So $A_2\cup A_3\cup A_4=V$ with all three proper.
- *Covering.* Since $3\cdot16<64$, one of them is a hyperplane $H$. The other two cover $H'=V\setminus H$. Either one of them is $H'$ (case B), or both meet $H'$ in disjoint parallel 4-flats, the cosets of some $W$. In the latter case every $A_j$ is a union of one or two $W$-cosets (case A).
- **Case A.** Each coset $K$ lies in $A_1$ and in a nonempty set $S_K$ of the other supports, with $\sum_K\lvert S_K\rvert\le2+2+2$. A coset with $\lvert S_K\rvert=1$ is a two-term 4-flat, so it is valid (Lemma 1.1(a), and every coset has an edge). At most one coset is valid, so $\sum\lvert S_K\rvert\ge1+3\cdot2=7>6$. Contradiction.
- **Case B.** $A_2=H$ and $A_3=H'$.
  - If $A_4\subseteq H$, $A_4=H$ or $A_4=H'$, a hyperplane is seen by two terms (Lemma 2.4).
  - $\dim A_4=5$ (another hyperplane): $H\setminus A_4$ and $H'\setminus A_4$ are two-term cosets of a 4-dimensional $W$, and two valid cosets are needed. Contradiction with Lemma 3.7.
  - $\dim A_4\in\{3,4\}$: exactly as in Lemma 3.5(b), $E\cap H=T\triangle(A_4\cap H)$ or $E\cap H=T$, with $T$ a level set of $H$; likewise on $H'$. So
  $$\mathbf 1_E\equiv\mathbf 1_H(1+q+a)+\mathbf 1_{H'}(1+q'+a')+\epsilon\,\mathbf 1_{A_4\cap H}+\epsilon'\,\mathbf 1_{A_4\cap H'}\pmod2,$$
  with $\epsilon,\epsilon'\in\{0,1\}$. The degree is $\le\max(3,\operatorname{codim}_V(A_4\cap H))\le4<6=\deg\mathbf 1_{K_7}$ (Deg; $21$ is odd).
  - (Lemma 3.5(b)'s argument is used with $A_4$ in place of $A_3$. The degenerate case $T\setminus A_4=\emptyset$ again forces $\le6$ edges in a hyperplane section inside a flat of dimension $\le3$, which is impossible.) $\square$

Hence **no term of a 4-term decomposition has support $V$**.

## 4. No support equal to $V$ ($n_6=0$)

All supports now have dimension 3–5. The 5-dimensional ones are hyperplanes of $V$ (Ha, Hb, Hc, Z, E).

**Lemma 4.1 (5-dimensional supports).** Let $\dim A_l=5$ and let $F_l=V\setminus A_l$ be the complementary hyperplane. Then every other support meets both $A_l$ and $F_l$. So each trace $A_m\cap F_l$ ($m\ne l$) is a hyperplane of $A_m$ (dimension 2–4) and a proper subflat of $F_l$.

*Proof.*
- If $A_m=A_l$, then $F_l$ is seen by two terms, contradicting Lemma 2.4. Every $A_m$ meets $F_l$, since $F_l$ needs three terms.
- Suppose $A_q\cap A_l=\emptyset$. The hyperplane $A_l$ needs three terms, so exactly $l,m,n$ live on $A_l$, with traces $B_m,B_n$.
- A point of $A_l$ in neither trace would give (Lemma 1.3, $k=2$) a flat of dimension $\ge3$ inside $E$. So $A_l=B_m\cup B_n$. Both are proper: $B_m=A_l$ would force $A_m\in\{A_l,V\}$. So they are complementary 4-flats, each two-term.
- By Lemma 1.1(a), $E\cap A_l$ is then a union of two level sets, one in each half. As in Lemma 3.3 this fails for every section: odd counts; the star contains no nonempty level set; $K_{2,5}$ splits only as $2\vert8$, $4\vert6$, $5\vert5$; and $K_{3,4}$ has rank 4.
- Finally, a trace equal to $F_l$ would mean $A_m=F_l$, which does not meet $A_l$. $\square$

**Theorem 4.2 (no support inside any $\{x_i=1\}$).** In particular type Ha does not occur.

*Proof.* Let $A_m\subseteq\{x_i=1\}$. Put $F=\{x_i=0\}\cap V\cong\mathrm{Even}(S)$ with $S=[7]\setminus\{i\}$. Its section is $K_6$. The other three supports meet $F$ in traces $C_n$ and give a rank-3 decomposition of $\mathbf 1_{K_6}$ on $F$.
- **Traces are proper and have dimension $\ge2$.** $A_n\supseteq F$ would mean $A_n=F$, a 5-dimensional support disjoint from $A_m$, contradicting Lemma 4.1.
- **Complement trick.** Only these three terms live on $F$. So a hyperplane $H$ of $F$ containing some $C_n$ has complement $F\setminus H$ whose section has rank $\le2$. The hyperplanes of $\mathrm{Even}(S)$ are $\{x_W=\varepsilon\}$ ($W$ up to complement in $S$). Their sections:
  - $\{x_j=0\}$: $K_5$;
  - $\{x_j=1\}$: $W_5$, rank 3;
  - $\{x_j=x_k\}$: $K_4\sqcup K_2$, 7 edges, rank $\ge3$ by Lemma 1.2;
  - $\{x_j\ne x_k\}$: $K_{2,4}$;
  - $\{\lvert x_W\rvert\text{ even}\}$ ($\lvert W\rvert=3$): $2K_3$;
  - $\{\lvert x_W\rvert\text{ odd}\}$: $K_{3,3}$, 9 edges, rank $\ge3$.

  So $H\notin\{\{x_j=0\},\{x_j\ne x_k\},\{\lvert x_W\rvert\text{ even}\}\}$. In the remaining cases $\varepsilon\equiv\lvert W\rvert=x_W(1_S)$. Hence every linear $\lambda$ vanishing on $\vec C_n$ has $\lambda(c)=\lambda(1_S)$ for $c\in C_n$. So $c+1_S\in\vec C_n$, i.e. **$1_S\in C_1\cap C_2\cap C_3$**, and $1_S$ is a non-edge.
- **Types.** Call $C_n$ *contained* if it lies in another trace. Otherwise it has a point in no other trace (*free*: by Lemma 1.3, $t_n$ takes values in $U$), or it is the union of its two proper intersections, which are then complementary halves (*halved*).
  - A halved trace has empty triple intersection. So if none is contained, all are free, and at $1_S$ the sum of three elements of $U$ is nonzero (F4). But $1_S\notin E$. Contradiction.
  - So some $C_a\subseteq C_b$. Outside $C_b$ only term $c$ lives, so $E\cap F\setminus C_b=C_c\setminus C_b\ne\emptyset$ (as $C_b$ holds $\le10<15$ edges).
  - Since $1_S\in C_c\cap C_b$, the set $C_c\setminus C_b$ contains a flat of dimension $d_c-1$ inside $E$. So $d_c\le3$, $\lvert C_c\setminus C_b\rvert\le6$, and $C_b$ holds $\ge9$ edges.
  - The 4-flats of $\mathrm{Even}(S)$ with $\ge9$ edges are $\{x_j=0\}$ ($K_5$, not containing $1_S$) and $\{\lvert x_W\rvert\text{ odd}\}$ ($K_{3,3}$). In the latter case $C_c\setminus C_b$ must be the remaining $2K_3$, whose hull is 4-dimensional, inside a 3-flat. Contradiction. $\square$

### 4.1 Types Hb and Hc

**Two-term tools on a flat $C_b$** (for $g=t_a+t_b$ with $A_a\subseteq A_b=C_b$, $\dim C_b\ge3$, $m=\lvert t_b\rvert$):
- (E) **Equal supports.** If $g$ has no zero, $\mathrm{supp}\,g=C_b$. Otherwise $t_a/t_b$ takes values in $U$, so $\lvert g\rvert\in\{\sqrt2m,2m\}$ on the support. With one modulus, the support is an affine half of $C_b$ (a flat) or a quadric level set (even size). With two moduli, the ratio is exactly $\sqrt2$, and the smaller-modulus set is an affine half of $C_b$.
- (N) **Nested, $C_a\subsetneq C_b$.** $g=t_b$ has modulus $m$ on $C_b\setminus C_a$, which has $\ge\lvert C_b\rvert/2$ points. If $g$ has a zero in $C_a$, then $\lvert g\rvert\in\{0,\sqrt2m,2m\}$ on $C_a$. Hence if $\lvert g\rvert$ is constant on its support, the support is $C_b\setminus C_a$ or $C_b$. With $\dim C_b\le4$ and $\dim C_a\ge2$ its size is in $\{4,8,12,16\}$.

**Proposition 4.3.** Neither $K_4\sqcup K_3$ nor $K_5\sqcup K_2$, on its 5-dimensional hull $F$, has a 3-term decomposition whose supports are proper subflats of dimension $\ge2$.

*Proof.* Both graphs have an odd number of edges (9, 11), so $\deg\mathbf 1_E=5$ on $F$ (Deg). The flats inside $E$ are points, lines, and the $C_4$'s of $K_4$ (resp. $K_5$). Classify the supports as contained, free or halved, as in Thm 4.2.
- **3F, 2F+1H.** Pair regions are zeros (F4) and the triple region lies in $E$. In 2F+1H the halved support is all zeros or all edges, since $\lvert t_3\rvert=1$ at zeros and $\lvert1-u\rvert\in\{\sqrt2,2\}$ at edges. So $\mathbf 1_E\equiv\sum_l\mathbf 1_{C_l}\pmod2$ has degree $\le3$. Contradiction.
- **3H.** The three pieces are cosets of one 3-dimensional subspace, since their union spans $F$. Each is a two-term 3-flat, so it carries an even number of edges (Lemma 1.1). Contradiction with oddness.
- **1F+2H.** $C_1=B_{12}\sqcup B_{13}$ and $C_2=B_{12}\sqcup B_{23}$ with halves of dimension $e\ge1$. $B_{13}\cup B_{23}$ spans an $(e+1)$-flat inside $C_3$, and the free point forces $d_3\ge e+2$, with $d_3\le4$.
  - The free region contains the complement of that $(e+1)$-flat, which is a flat of dimension $\ge e+1$ inside $E$. So $e=1$, $d_3=3$, and the free region is a 2-flat.
  - Then $E\subseteq B_{12}\cup C_3$ has at most $2+6=8$ edges. Contradiction.
- **Contained.** Take $C_b$ maximal containing $C_a$, and let $C_c$ be the third. Then $E\setminus C_b=C_c\setminus C_b\ne\emptyset$ (hull).
  - If $C_c\cap C_b=\emptyset$, then $C_c$ is a $C_4$.
  - Otherwise $C_c\setminus C_b$ contains a flat of dimension $d_c-1$ inside $E$, so $d_c\le3$.
  - On $C_b$, $g=t_a+t_b=\mathbf 1_{E\cap C_b}-t_c\vert_{C_b}$, and $t_c$ takes values in $U$ (it is $1$ on $C_c\setminus C_b$).

  The cases are [1] $C_c$ a disjoint $C_4$; [2] $d_c=2$, meeting in a point; [3] $d_c=2$, meeting in a line; [4] $d_c=3$ with $\lvert C_c\setminus C_b\rvert=6$; [5] $d_c=3$ with $\lvert C_c\setminus C_b\rvert=4$.

  In every case below, the listed support of $g$ is excluded by (E) and (N). Odd sizes with one modulus are excluded because level sets are even, flats and $C_b$ have power-of-2 sizes, and nested sizes lie in $\{4,8,12,16\}$. Supports with one exceptional modulus are excluded because (E) needs ratio $\sqrt2$ with an affine half of smaller modulus, and (N) needs $\ge\lvert C_b\rvert/2\ge4$ (resp. 8) points of one modulus forming $C_b\setminus C_a$.

  **$K_4\sqcup K_3$.** Here $F=\mathrm{Even}(T)\times\mathrm{Even}(T^c)$, with $\lvert T\rvert=3$ and $T^c=\{a,b,c,d\}$.
  - [1] $E\cap C_b=K_3\cup\{2\text{ matching edges}\}$: 5 unit points. Its hull is 4-dimensional, so $\lvert C_b\setminus C_a\rvert\ge8$. Excluded.
  - [2] $C_c=\{p_1,p_2,p_3,r\}$ with $t_c(r)=\pm1$ (F2).
    - $r\notin E$: 7 unit points. Excluded.
    - $r\in E$: 5 unit points, or 6 points with one of modulus 2. Excluded. (For (N) with $C_b$ a 3-flat: the five unit points cannot all lie in the 4-point set $C_b\setminus C_a$.)
  - [3] $E\cap C_b$ has 7 edges with hull of dimension $\le4$. This forces $C_c\setminus C_b$ to be two $K_3$-edges, $E\cap C_b=K_4\sqcup\{e\}$, $C_b=\{0,e\}\times\mathrm{Even}(T^c)$, and $C_c\cap C_b=\{(0,y),(e,y)\}$.
    - $y=\mathbf 1_{T^c}$: 9 unit points.
    - $y=0$ or $y\in K_4$: 7 unit points, or 8 points with exactly one of modulus $\lvert1-u\rvert\in\{\sqrt2,2\}$.
    - All excluded.
  - [4] $C_c=\{0\}\times\mathrm{Even}(T^c)$ (the only 6-edge 3-flat inside $E$), meeting $C_b$ in its two non-edges. $g$: $K_3$ plus 2 unit points, 5 in all. Excluded.
  - [5] $C_c\setminus C_b=\{0\}\times(\ell+W)$ is a $C_4$ of $K_4$, with $W=\{0,ab,cd,abcd\}$ its direction space and $\ell$ one of its edges. $E\cap C_b\supseteq K_3\cup\{(0,ab),(0,cd)\}$, whose hull $\mathrm{Even}(T)\times W$ is 4-dimensional, so $C_b=\mathrm{Even}(T)\times W$ and $C_c\cap C_b=\{e\}\times W$ with $e\in\mathrm{Even}(T)$. Let $u_z$ be the unit values of $t_c$ on $\{e\}\times W$.
    - $e=0$: $g$ is $1$ on $K_3$, the units $-u_0,-u_{abcd}$, and $1-u_{ab}$, $1-u_{cd}$. That is 5 unit points; or 6 points with one exceptional modulus; or 7 points, 5 of them units and 2 non-units ($1-u_{ab}$ and $1-u_{cd}$ both $\ne0$). The last case is excluded because (E) allows only the moduli $\{\sqrt2m,2m\}$ with the smaller-modulus set an affine half (8 points of the 4-flat $C_b$), and (N) needs 8 points of one modulus.
    - $e\ne0$ (an edge of $K_3$): $g$ is $1$ at $(0,ab),(0,cd)$ and at the two edges $(e',0)$ with $e'\ne e$; $1-u_0$ at $(e,0)$; and units at $(e,ab),(e,cd),(e,abcd)$. That is 7 unit points, or 8 points with one exceptional modulus.
    - All excluded.

  **$K_5\sqcup K_2$.** Here $F=X_{ab}\cong\mathbb F_2(y)\times\mathrm{Even}(R)$, $\lvert R\rvert=5$, and $E=\{0\}\times K_5\sqcup\{(1,0)\}$. Every 2-flat inside $E$ is a $C_4$ of $K_5$.
  - [1] $E\cap C_b$: 7 unit points. Excluded.
  - [2] $r\notin E$: 9 unit points. $r\in E$: 7 unit points, or 8 with one modulus 2. Here $C_b$ contains 8 edges, so it is a 4-flat with $\lvert C_b\setminus C_a\rvert\ge8$. Excluded.
  - [3] 9 edges with hull $\le4$ force $\{x,x'\}=\{ab,e\}$ and $C_b=\{y=0\}$. But the direction $ab+e$ of $C_c$ has $y=1\notin\vec C_b$, while $C_c\cap C_b$ must be a line with that direction. Contradiction.
  - [4] $C_c$ is a $K_4$- or $K_{2,3}$-hull inside $K_5$. $g$: 5 edges plus 2 unit non-edges, 7 in all. Excluded.
  - [5] $E\cap C_b\supseteq(K_5\setminus C_4)\cup\{ab\}$, whose hull is 5-dimensional. Contradiction. $\square$

**Theorem 4.4.** Types Hb $\{x_a+x_b=1\}$ and Hc $\{\lvert x_T\rvert\text{ odd}\}$ do not occur.

*Proof.* The complement $F_l$ is $X_{ab}$ (section $K_5\sqcup K_2$), resp. $\{\lvert x_T\rvert\text{ even}\}$ (section $K_4\sqcup K_3$). By Lemma 4.1 the other three terms give a decomposition of the section by proper traces of dimension 2–4. This contradicts Prop 4.3. $\square$

### 4.2 Rigidity of $W_5$ and $W_6$

**Proposition 4.5 ($W_5$).** Let $S\subseteq\mathbb F_2^4$ be 5 affinely independent points. Every decomposition $\mathbf 1_S=t_1+t_2+t_3$ with all supports of dimension 1–3 is one of:
- $\mathcal F_1$: $\mathbf 1_{\{s,s'\}}$, $\tfrac12\mathbf 1_\Pi$, $\tfrac12\sigma_\Pi$, where $\Pi=\mathrm{aff}(S\setminus\{s,s'\})$ and $\sigma_\Pi=\mathbf 1_\Pi-2\delta_h$;
- $\mathcal F_2$: $\mathbf 1_{T}-\epsilon\delta_{p}$ on $\mathrm{aff}(T)$, plus $\tfrac12\varphi_\pm$ with $\varphi_\pm=\pm1$-valued on the plane through the other two points of $S$ and $p$.

In particular **the term moduli are $\{1,\tfrac12,\tfrac12\}$**.

*Proof* (types as in Thm 4.2; $\deg\mathbf 1_S=4$).
- **3F, 2F+1H.** $\mathbf 1_S\equiv\sum\mathbf 1_{A_l}$, of degree $\le3$. Contradiction.
- **3H.** The pieces are three 2-flats, cosets of a plane.
  - A piece holds $\le3$ points of $S$ (no 2-flat in $S$), so at least two pieces meet $S$. Any two pieces share a term. On a piece $B$ meeting $S$, either $\rho=1$ on $E\cap B$ (modulus $\tfrac12$) or $\rho=\pm i$ on a line $E\cap B$ (modulus $\tfrac1{\sqrt2}$). So all three moduli are equal.
  - Modulus $\tfrac1{\sqrt2}$ makes $\lvert S\rvert$ even.
  - Modulus $\tfrac12$ gives $\rho_B=-(-1)^{\mathbf 1_{L_B}}$. On a plane the second difference of $(-1)^{\mathbf 1_L}$ is $(-1)^{\lvert L\rvert}$. Gluing each term's second-difference form across its two halves (F2) gives $\prod_B(-1)^{\lvert L_B\rvert}=1$, so $\lvert S\rvert$ is even.
- **1F+2H.** The halves have dimension $e\le1$, and $d_3\ge e+2$.
  - $e=1$: the free region is a 2-flat inside $S$.
  - $e=0$ (the H-supports are lines $\{b_{12},b_{13}\}$, $\{b_{12},b_{23}\}$): $S\subseteq\{b_{12}\}\cup A_3$. Either the plane $A_3$ holds 4 points of $S$, or the free region of a 3-flat $A_3$ has 6 points inside $S$.
  - Contradiction in all cases.
- **Contained ($A_a\subseteq A_b$ maximal, $A_c$ third).** Then $S\setminus A_b=A_c\setminus A_b\ne\emptyset$, and $g=t_a+t_b$ satisfies (E)/(N), with sizes in $\{4,6,7,8\}$ for nested supports in a 3-flat.
  - $A_c\cap A_b=\emptyset$: $A_c=\{s,s'\}$, and $g=\mathbf 1_{S\setminus\{s,s'\}}$ is a 3-point function. So $A_b$ is its plane $\Pi$ with equal supports (a 3-flat is excluded by sizes; nested needs a point term). By the full-support case of Lemma A.2 (Appendix), $\{t_a,t_b\}=\{\tfrac12\mathbf 1_\Pi,\tfrac12\sigma_\Pi\}$: this is $\mathcal F_1$.
  - $A_c=\{s,r\}$, $r\in A_b$: $A_b\supseteq\mathrm{aff}(S\setminus s)$. If $r\notin S$, $g$ has 5 unit points. If $r\in S$, the values are $(1,1,1,1-u)$ with $u\ne1$ (for $u=1$ there are 3 points). Both are excluded by (E)/(N), since $S\setminus s$ is not a flat.
  - $A_c$ a plane with $A_c\cap A_b$ a line $\{r,r'\}$:
    - if $r,r'\notin S$, there are 5 unit points;
    - if $r\in S$, then $r'\notin S$ (otherwise $S$ contains a 2-flat), and the support has 3 points (when $t_c(r)=1$) or 4 points $(1,1,1-u,\text{unit})$ with exactly one non-unit.
    - All excluded by (E)/(N), as in the previous sub-case.
  - $A_c=\{p,p',p'',r\}$ with $A_c\cap A_b=\{r\}$: $t_c(r)=\pm1$, and $g=\delta_s+\delta_q\mp\delta_r$ is a 3-point function on its plane. Lemma A.2 up to a diagonal Clifford gives $\mathcal F_2$.
  - $A_c$ a 3-flat would need a 2-flat inside $S$. $\square$

**Proposition 4.6 ($W_6$).** Let $P\subseteq\mathbb F_2^5$ be 6 affinely independent points. In every decomposition $\mathbf 1_P=t_1+t_2+t_3$ with proper supports of dimension $\ge2$, **the term moduli are $\{1,\tfrac12,\tfrac12\}$**.

*Proof.* $\deg\mathbf 1_P=4$.
- **3F, 2F+1H:** degree $\le3$. Contradiction.
- **1F+2H:** the free region contains a 2-flat or 3-flat of $P$. Contradiction.
- **3H.** The pieces are three cosets of a 3-dimensional $V'$, and the fourth coset lies in no support. On each piece $B$, $\mathbf 1_{P\cap B}=t_l(1+\rho)$. The option $\rho=\pm i$ would put a 2-flat inside $P$. So $t_l=\tfrac12\alpha$, $t_m=\tfrac12\alpha\sigma$ with $\sigma=-(-1)^{\mathbf 1_L}$, $L=P\cap B$ of even size.
  - The second-difference form of $(-1)^{\mathbf 1_L}$ on $V'$ is the polarisation $\omega(L)$. For a pair $\{a,a+d\}$ it is $\ell\wedge\ell'\leftrightarrow d$. Pairs generate the even sets, so $\omega(L)\leftrightarrow\sum_{x\in L}x$, which is well defined on a coset because $\lvert L\rvert$ is even.
  - Each term's form is the same on its two halves. This gives $\omega(L_{12})+\omega(L_{13})+\omega(L_{23})=0$, hence $\sum_{x\in P}x=0$. That is an affine dependency among six affinely independent points. Contradiction.
- **Contained**, $C_a\subseteq C_b$.
  - $C_c\setminus C_b$ is a nonempty part of $P$ containing a flat of half the size. So $\lvert C_c\rvert=4$ and $C_c\cap C_b$ is a point or a line.
  - Line $\{r,r'\}$ ($C_c=\{p_5,p_6,r,r'\}$): $C_b\supseteq$ the other 4 points $P_b$ and $r,r'$, with $r+r'=p_5+p_6\notin\vec{\mathrm{aff}(P_b)}$.
    - So exactly one of $r,r'$ lies in the 3-flat $\mathrm{aff}(P_b)$, where it is a sum of three points of $P_b$ or one of them. Hence $C_b$ is a 4-flat.
    - If $r,r'\notin P$: $g$ has 6 unit points, and the one of $r,r'$ in $\mathrm{aff}(P_b)$ completes a 2-flat with three points of $P_b$. A 6-point level set contains no 2-flat.
    - If $r\in P_b$: the support is $(P_b\setminus r)\cup\{r'\}$, possibly plus $r$ with modulus $\lvert1-t_c(r)\rvert\in\{\sqrt2,2\}$. That is 4 unit points summing to $\sum P\ne0$ (not a flat), or 5 points with two moduli.
    - All excluded by (E). (N) is excluded because $\lvert C_b\setminus C_a\rvert\ge8$.
  - Point $\{r\}$: $C_c=\{p,p',p'',r\}$ with $t_c=1,1,1,\pm1$, so modulus 1. $g=\mathbf 1_{Q}\mp\delta_r$ ($Q=P\cap C_b$, 3 points) has a 4-point support that is not a flat (its sum is $\sum P\ne0$).
    - Nesting is impossible.
    - Equal supports on a 3-flat: the support is not an affine half, so $\psi\equiv2$ there and $\lvert t_a\rvert=\lvert t_b\rvert=\tfrac12$. (A 4-flat is impossible, since there a 4-point level set is a flat.)
  - So the moduli are $\{1,\tfrac12,\tfrac12\}$. $\square$

### 4.3 The moduli argument

**Theorem 4.7.** $n_6=0$ is impossible.

*Proof.* By Thms 4.2 and 4.4 no support has type Ha, Hb or Hc. By §2, every support lies in some $\{x_v=0\}$ or some $X_{ab}$. For each term $j$ choose a **kill** $G_j$:
- **(a) $A_j\subseteq\{x_v=0\}$.** Take $G_j=\{x_v=1\}\cap V$, whose section is the star $W_6$ (an affine basis of the 5-flat $G_j$), of rank 3. The other three terms all meet $G_j$ (R).
  - Their traces have dimension $\ge2$: each is a hyperplane of its support, or the support itself.
  - The traces are proper: a support $\supseteq G_j$ would be $G_j=\{x_v=1\}$, of type Ha.
  - So Prop 4.6 applies.
- **(b) $A_j\subseteq X_{ab}$.** Take $G_j=\Sigma=\{x_a=1,x_b=0\}\cap V$, a 4-flat whose section is the 5 affinely independent edges $aj$ ($j\ne a,b$), i.e. $W_5$, of rank 3. The other three terms meet $\Sigma$.
  - A support of dimension $\ge3$ cut by two conditions has a trace of dimension $\ge1$.
  - A 4-dimensional trace means $A_m\supseteq\Sigma$. Then $A_m$ is $\Sigma$ itself (inside $\{x_a=1\}$, excluded by Thm 4.2), or a 5-dimensional hyperplane containing $\Sigma$: one of $\{x_a=1\}$ (Ha), $\{x_a+x_b=1\}$ (Hb), $\{x_b=0\}$ (Z). Only Z survives. But then both $A_m$ and $A_j$ miss the mirror $\Sigma'=\{x_a=0,x_b=1\}$, which carries $W_5$ of rank 3 and would be met by $\le2$ terms.
  - So all traces have dimension 1–3, and Prop 4.5 applies.

In both cases the three other terms restrict to a decomposition whose moduli are $\{1,\tfrac12,\tfrac12\}$. A restriction preserves each term's constant modulus $m_l=\lvert c_l\rvert$ (taking the target normalised to $1$ on the section, as it is). Hence
$$\{m_l:l\ne j\}=\{1,\tfrac12,\tfrac12\}\quad\text{for every }j\in\{1,2,3,4\}.$$
Comparing $j=1$ and $j=2$ gives $m_1=m_2$, and likewise all $m_l$ are equal. So $\{m,m,m\}=\{1,\tfrac12,\tfrac12\}$, a contradiction. $\square$

## 5. Conclusion

By Lemma 2.1 a rank-4 decomposition may be taken inside $V$. Its number $n_6$ of full supports is 4, 3, 2 or 1 (Theorem 3.8 and §§3.1–3.3: impossible) or 0 (Theorem 4.7: impossible). Hence **$\chi(D^7_2)\ge5$**. Together with the known upper bound, $\chi(D^7_2)\in\{5,6\}$. $\blacksquare$

**Dependencies.**
- Standard stabilizer facts (F1–F4) and Reed–Muller facts (Q).
- The affine-hull formula for edge sets (G), from route 5 Lemma 1.1.
- Round 3-W Theorem 2, cited as (W).
- $\gamma(3,4)=4$, Appendix A.
- Everything else is proved above.

**Steps marked or worth a second reader.**
- Lemma 3.2's table: 60 piece computations, done in `15` §10 and here, and independently recomputed in `50` (all rows agree). The zero-system solutions themselves (Lemma 3.1) were rechecked twice, in `12` and in `15`.
- The case lists of Prop 4.3 (they agree with `12` Thms 20.1 and 21.1, now with modulus arguments) and of Prop 4.5 (an independent re-derivation of `14` Thm 2.1).
- Everything else was checked at least twice across `01`, `03`, `12`, `14`, `15`.

**What was dropped relative to the historical chain.**
- `12` Thm 7.2's valid-coset lemma is kept (Lemma 3.7).
- `12` Thm 23.1 (type Z) and `14` Thm 4.2 (type E), including its twist rigidity (`14` Lemma 4.1, Lemma 1.1, Cor 4.3), are **replaced** by the uniform moduli argument of Thm 4.7. That argument now also covers the 5-dimensional supports Z and E, because Ha and Hb are excluded first.
- `01`'s Lemma A$^+$ corollaries (Cor 3, Cor 4, Thm 5, Cor 6) and `12` Thm 3.1 are not needed.

## Appendix A: $\chi(W_3\otimes W_4)=4$ (from `03` §§1–4, refereed in `15` §7)

Let $g_n=\mathbf 1_{\{0,e_1,\dots,e_n\}}$ on $\mathbb F_2^n$. Round 3-W (P3) gives, on each factor, $\chi(W_a\otimes W_b)=\chi(g_{a-1}\otimes g_{b-1})$. The upper bound 4 comes from pairings. We show $\chi(g_2\otimes g_3)\ge4$, with $A$ the 2-qubit side and $B$ the 3-qubit side. Two stabilizer vectors are **Pauli-related** ($u\sim v$) if $v\propto Pu$ for a Pauli $P$. Distinct Pauli images of one stabilizer state are parallel or orthogonal.

**Lemma A.1 (the 15 decompositions of $g_3$).** $g_3=X+Y$ (multiples of stabilizer states) holds exactly for:
- (P) $\{\mathbf 1_{\{0,e_i\}},\mathbf 1_{\{e_j,e_k\}}\}$;
- (L) $\{\mathbf 1_T\pm\delta_p,\ \delta_q\mp\delta_p\}$, with $T$ a triple of $S_3$, $p$ the fourth point of $\mathrm{aff}(T)$, $q=S_3\setminus T$;
- (F) $\{\tfrac12(-1)^Q,\tfrac12(-1)^{Q+e_2}\}$ for the 8 pure quadratic forms $Q$ (paired up).

*Proof.* Outside $S_3$ the two vectors cancel.
- Disjoint supports: two lines partitioning $S_3$.
- Equal supports: the support is $\mathbb F_2^3$. $f=-Y/X$ takes values in $U$ and is $1$ off $S_3$. The plane rule at $0$ and $e_3$ in directions $(e_1,e_2)$, and at $0$ and $e_1$ in directions $(e_1+e_2,e_1+e_3)$, forces $f\equiv-1$ on $S_3$, so $X=\tfrac12(-1)^h$ with $h$ a pure quadratic form.
- Otherwise the supports are small. A full support forces $R_3\subseteq B$, and $R_3$ is not a flat. A plane meeting $S_3$ in $\le1$ point forces equality. $\lvert A\cap S_3\rvert=2$ makes $S_3$ a plane. $\lvert A\cap S_3\rvert=3$ gives (L). $\square$

**Lemma A.2 (the 6 decompositions of $g_2$).** These are $\{\delta_p,\mathbf 1_{S_2\setminus p}\}$, and the three pairs from $\{\mathbf 1,\sigma,\delta_{11}\}$, $\sigma=(-1)^{x_1x_2}$: $g_2=\tfrac12\mathbf 1+\tfrac12\sigma=\mathbf 1-\delta_{11}=\sigma+\delta_{11}$. The only full-support pair is $\{\tfrac12\mathbf 1,\tfrac12\sigma\}$. The proof is as above; $1=u+v$ with $u,v$ units of equal modulus is impossible.

**Corollary A.3.**
- (a) Each ray of Lemma A.1 lies in exactly one decomposition.
- (b) In no decomposition of $g_3$ or $g_2$ are the two members Pauli-related. The only nontrivial Pauli class in Lemma A.1 is the 8 lines of direction $111$. P-lines have 6 other directions, and $(-1)^Q\not\sim(-1)^{Q'}$ for $Q\ne Q'$.
- (c) **Rigidity.** If $\gamma g_3=X_1+X_2$ and $\gamma'g_3=X'_1+X'_2$ with $X'_l\sim X_l$, then $X'_l/\gamma'=X_l/\gamma$.

**Frames.** The stabilizer states orthogonal to $g_2$ are exactly $\lvert11\rangle$, $\lvert0-\rangle$, $\lvert-0\rangle$ and $\Psi^-$ (a full-support one would need $1+a+b=0$ with $a,b\in U$). Their frames are $ZZ$, $ZX$, $XZ$ and Bell. The other coefficients of $g_2$ are nonzero: $(1,1,1)$, $(\sqrt2,\tfrac1{\sqrt2},\tfrac1{\sqrt2})$ twice, and $(\tfrac1{\sqrt2},\tfrac1{\sqrt2},\sqrt2)$. The four frame Lagrangians cover 9 of the 15 two-qubit Paulis. The rest, $\mathcal Y=\{Y_1,Y_2,X_1Y_2,Y_1X_2,Y_1Z_2,Z_1Y_2\}$, contains no commuting pair whose product lies in $\mathcal Y$, so it contains no Lagrangian. For $P\in\mathcal Y$, $\Pi_{\pm P}g_2$ has unequal coefficient moduli, so it is not a stabilizer vector (e.g. $\Pi_{+Y_1}g_2=\tfrac12[(1-i),1,(1+i),i]$). No nontrivial Pauli fixes $g_n$ ($n\ge2$).

**Lemma A.4 (Schmidt drop).** For a $B$-local Pauli $Q$ with $\Pi_{-Q}s\ne0$, the Schmidt exponent drops by at most 1.

**Lemma A.5.** If $\tilde u\in\mathbb C^2$ is not a stabilizer state, then $\chi(\tilde u\otimes g_3)\ge3$. (Both slices need both terms, and rigidity A.3(c) makes the terms products.)

**Lemma A.6 (Bessel).** If $w$ is not a stabilizer state, then $\chi(g_2\otimes w)\ge3$.
- Both terms have full projection in every frame, so both are maximally entangled.
- At $11$ the two $ZZ$-slices cancel. So at $x\in S_2$ the slices $X_1(x)\perp X_2(x)$ have equal norm $N$.
- Then $\lVert w\rVert^2=2N$, but Bessel over the three orthogonal $X_2(x)$ gives $\ge3N$.

**Lemma A.7.** If $w$ is a stabilizer state, every 2-term decomposition of $g_2\otimes w$ consists of products $u\otimes w$ (by A.3(b) at $y\ne0$).

**Theorem A.8.** $\chi(g_2\otimes g_3)\ge4$.

*Proof.* Suppose $\psi=X_1+X_2+X_3$.
- **Step 1: full projection in every frame.** Each nonzero frame point is covered by $\ge2$ projections, and the zero point by $0$, $2$ or $3$. Cases:
  - (a) three planes;
  - (b) two planes with $0^\ast\notin Q_3$: Pauli-related members, excluded by A.3(b);
  - (b$'$) two planes with $0^\ast\in Q_3\ne$ plane;
  - (c) plane $+\{0^\ast,x\}+\{y,z\}$: as (b);
  - (d) three lines in $\{x,y,z\}$: rigidity forces two members of one decomposition to be Pauli-related.
  - In (b$'$), rigidity gives equal slices $X_l(y)=X_l(z)$. Then $\langle y\rvert-\langle z\rvert$ is one of the four states orthogonal to $g_2$, and in its frame the zero point has coverage 0, i.e. case (d).
  - So (a) holds in all frames.
- **Step 2.** The $A$-local stabilizers lie in $\pm\mathcal Y$, so the Schmidt exponent is $k_l\ge1$. $k_l=1$ would give $\chi(\tilde u\otimes g_3)\le2$ for a non-stabilizer $\tilde u$, contradicting A.5. So $k_l=2$.
- **Step 3.** The $B$-local stabilizer group is $\{I,Q_l\}$. $\Pi_{-Q_l}$ kills $s_l$ and leaves $g_2\otimes w_l$ with $w_l\ne0$ as two terms. If $w_l$ is not a stabilizer state, this contradicts A.6. Otherwise A.7 says both terms are products, but A.4 gives them Schmidt exponent $\ge1$. $\square$

Hence $\gamma(3,4)=4$, and Lemma 2.2 and Prop 2.3 hold.
