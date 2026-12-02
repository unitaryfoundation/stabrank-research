# S42005, construction side: maps $\Phi$ with $C_2$ small and $R_2$ large

Status: complete (2026-12-02). Outcome: no construction exists. $R_2\le M_2\le\rho_1(N)^2C_2<4C_2$ for every $\Phi$, with $\rho_1(N)^2$ the exact supremum; S42005 is answered "finite". The one variant left open is the symmetric count of 2.6 and Part 4.

Notation. $N=2^n$. $\Phi:\mathbb C^N\otimes\mathbb C^N\to\mathbb C^{a\times b}$ linear.
$R_2(\Phi)=\max_\psi\mathrm{rank}\,\Phi(\psi\otimes\psi)$, $C_2(\Phi)=\max_{s,s'}\mathrm{rank}\,\Phi(s\otimes s')$ over pairs of stabilizer states.
$M_2(\Phi)=\max_{\psi,\psi'}\mathrm{rank}\,\Phi(\psi\otimes\psi')$ (the off-diagonal maximum).

Every statement is labelled PROVED, SKETCH or OPEN.

## Part 1. The two-step argument

**Outcome: the argument is correct and has no flaw. It answers S42005: the supremum is finite, at most $4$. No construction with growing $R_2/C_2$ exists.**

Notation for degree one: for a nonzero linear $\Phi_1:\mathbb C^N\to\mathbb C^{a\times b}$ put $R(\Phi_1)=\max_\psi\mathrm{rank}\,\Phi_1(\psi)$, $C(\Phi_1)=\max_s\mathrm{rank}\,\Phi_1(s)$, and
$$\rho_1(N)=\sup_{a,b}\ \sup_{\Phi_1\ne0}\frac{R(\Phi_1)}{C(\Phi_1)} .$$
S42002 (refereed) says $\rho_1(N)\le\frac{2N}{N+1}<2$. Its Description records $\rho_1(N)\ge\frac{3N}{2N+1}$, and the second referee proves $\rho_1(2)=\frac65$.

**Theorem 1 (PROVED, given S42002).** For every $n$ and every nonzero linear $\Phi:\mathbb C^N\otimes\mathbb C^N\to\mathbb C^{a\times b}$,
$$R_2(\Phi)\ \le\ M_2(\Phi)\ \le\ \rho_1(N)^2\,C_2(\Phi)\ \le\ \frac{4}{(1+1/N)^2}\,C_2(\Phi)\ <\ 4\,C_2(\Phi).$$

Proof.
1. $R_2\le M_2$ because $\psi\otimes\psi$ is one of the product vectors $\psi\otimes\psi'$.
2. $M_2\ge1$: product vectors span $\mathbb C^N\otimes\mathbb C^N$ and $\Phi\ne0$. Fix $(\psi_0,\psi_0')$ with $\mathrm{rank}\,\Phi(\psi_0\otimes\psi_0')=M_2$.
3. $\Phi_a(\psi):=\Phi(\psi\otimes\psi_0')$ is complex-linear in $\psi$ and nonzero. $R(\Phi_a)\le M_2$ by definition of $M_2$ and $R(\Phi_a)\ge\mathrm{rank}\,\Phi_a(\psi_0)=M_2$. By the definition of $\rho_1$ there is a stabilizer state $s$ with $\mathrm{rank}\,\Phi(s\otimes\psi_0')=C(\Phi_a)\ge M_2/\rho_1(N)$.
4. $\Phi_b(\psi'):=\Phi(s\otimes\psi')$ is complex-linear in $\psi'$, and $R(\Phi_b)\ge\mathrm{rank}\,\Phi_b(\psi_0')\ge M_2/\rho_1(N)>0$, so $\Phi_b\ne0$. There is a stabilizer state $s'$ with $\mathrm{rank}\,\Phi(s\otimes s')=C(\Phi_b)\ge R(\Phi_b)/\rho_1(N)\ge M_2/\rho_1(N)^2$.
5. $C_2\ge\mathrm{rank}\,\Phi(s\otimes s')$. With $\rho_1(N)\le2N/(N+1)$ from S42002 the chain follows. $\square$

Quantifiers, stated plainly: for every $\Phi$ there is a pair of stabilizer states $(s,s')$ whose rank is at least $\frac14(1+\frac1N)^2$ times the largest rank of $\Phi$ on ANY product vector, hence on any $\psi\otimes\psi$. The second state $s'$ depends on $s$; that is allowed, since $C_2$ is a maximum over all pairs. Nothing about the joint distribution of $(s,s')$ is used, which is why the "uncontrolled mixed marginals" of a direct second-moment proof (S42005 Description, and `08-degree-k-note.md`) do not matter: one never needs products of stabilizer states to be a design on $\mathbb C^N\otimes\mathbb C^N$, only each factor to be a 2-design, used one factor at a time.

**Theorem 2 (PROVED, given the definition of $\rho_1$ only). The constant is exactly the square of the degree-one constant:**
$$\sup_{\Phi\ne0}\frac{R_2(\Phi)}{C_2(\Phi)}=\sup_{\Phi\ne0}\frac{M_2(\Phi)}{C_2(\Phi)}=\rho_1(N)^2\qquad\text{for every }n .$$
Proof. Upper bound: steps 1-5 above. Lower bound: for a linear $\Phi_1$ put $\Phi(u\otimes v)=\Phi_1(u)\otimes\Phi_1(v)$ (Kronecker product). Rank is multiplicative under Kronecker products, so $R_2(\Phi)=R(\Phi_1)^2$ (take $\psi$ of largest rank for $\Phi_1$) and $C_2(\Phi)=C(\Phi_1)^2$. Take the supremum over $\Phi_1$. $\square$

**Corollary 3 (PROVED).** (a) $\sup_{n,\Phi}R_2/C_2=\sup_N\rho_1(N)^2\in[\frac94,4]$. (b) At $n=1$ it is exactly $\rho_1(2)^2=\frac{36}{25}$ (using the second referee's $\rho_1(2)=\frac65$, whose pencil argument I re-checked: a regular $R\times R$ pencil has at most $R$ Weierstrass blocks, the rank at a point of $\mathbb P^1$ drops by the number of blocks with that eigenvalue, six stabilizer points). (c) At $n=2$ it lies in $[\frac{16}{9},\frac{64}{25}]$. (d) The bound $r^2\ge R_2/C_2$ certifies $r\ge\lceil\sqrt{R_2/C_2}\,\rceil\le2$: a bilinear rank method with the count $r^2$ certifies exactly what a linear one does, namely that $\psi$ is not a stabilizer state.

**Consequence for the task.** A family with $R_2/C_2\to\infty$, on $T^{\otimes n}$ or on anything, does not exist. S42005 as stated is answered: yes, finite.

**Checks on small examples.**
- $\Phi(u\otimes v)=\mathrm{diag}\big(\langle s|u\rangle\langle s'|v\rangle\big)_{(s,s')}$ over all ordered pairs of stabilizer states. $R_2=M_2=|\mathrm{Stab}|^2$, $C_2=(\frac{2N+1}{3N})^2|\mathrm{Stab}|^2$. At $n=1$: $R_2=36$, $C_2=25$, ratio $1.44\le\frac{16}{9}$. Consistent, and equal to $\rho_1(2)^2$.
- $\Phi(u\otimes v)=\begin{pmatrix}u_0v_0&u_1v_1\\u_0v_1&u_1v_0\end{pmatrix}$ at $n=1$ (the rearrangement $[u(x)v(x\oplus a)]_{a,x}$). Determinant $u_0u_1(v_0^2-v_1^2)$, so $M_2=R_2=2$. On $(|+\rangle,|+\rangle)$ the rank is $1$, on $(|+\rangle,|{+i}\rangle)$ it is $2$. $C_2=2\ge\frac9{16}\cdot2$. Consistent; this is the "different quadratic forms" pair doing what Theorem 1 says some pair must do.
- $\Phi(u\otimes v)=uv^{\mathsf T}-vu^{\mathsf T}$. $R_2=0$, $M_2=2$, $C_2=2$ (any two distinct stabilizer states). So $R_2<M_2$ can happen; antisymmetrising only lowers $R_2$.

**Remarks.**
- (PROVED, same proof) Sesquilinear maps: if $\Phi(\psi\otimes\overline{\psi'})$ is linear in $\psi$ and antilinear in $\psi'$, step 4 uses S42002 for antilinear maps (conjugation, in its Scope). So any rank method linear in $\psi\psi^\dagger$ with the count $r^2$ over cross terms $s_js_k^\dagger$ also has ratio below $4$. This covers the Pauli-expansion candidate of `08-degree-k-note.md`.
- (SKETCH) Average form. Using the second referee's average form of S42002 twice, with a $\psi_0'$ generic enough to attain the largest rank of $\Phi(s\otimes\cdot)$ for all finitely many $s$ at once: $\mathbb E_{s,s'}\mathrm{rank}\,\Phi(s\otimes s')\ge\frac14(1+\frac1N)^2M_2$. Not needed below.

## Part 2. Constructions

Part 1 leaves no room for the count $r^2\ge R_2/C_2$: every family below has $R_2/C_2\le\rho_1(N)^2<4$ by Theorem 1. I record what each family gives exactly, because the values show where the bound is and is not approached, and then the one variant of the method that Part 1 does not close (2.6).

**2.1 Pointwise product then a flattening (PROVED).** $\Phi(u\otimes v)=\Phi_1(u\circ v)$ with $\Phi_1$ linear. The product $s\circ s'$ of two stabilizer states is zero or a multiple of a stabilizer state (the supports intersect in an affine subspace or not at all, and the sum of two $\mathbb Z_4$-valued quadratic forms is one), and $s\circ|{+}\rangle^{\otimes n}\propto s$. So $C_2(\Phi)=C(\Phi_1)$. The map $\psi\mapsto\psi\circ\psi$ is onto $\mathbb C^N$, so $R_2(\Phi)=M_2(\Phi)=R(\Phi_1)$. Ratio $R(\Phi_1)/C(\Phi_1)\le\rho_1(N)$: no better than degree one, and worse than the tensor square.

**2.2 Rearrangements of $uv^{\mathsf T}$ (PROVED at $n=1$; general $n$ from the background note).** $[u(x)v(x\oplus a)]_{a,x}$: at $n=1$, $R_2=C_2=2$ (Part 1, second check). For general $n$ the note `08-degree-k-note.md` finds full rank $2^n$ already on $s\otimes s$ with a nondegenerate form. Ratio $1$.

**2.3 Partial transposes across a split $n=n_A+n_B$ (PROVED).** Arranging $u(x_A,x_B)v(y_A,y_B)$ with rows $(x_A,y_B)$ and columns $(x_B,y_A)$ gives $F(u)\otimes F(v)^{\mathsf T}$, $F$ the flattening across the cut. This is a tensor square of a map with $R=C$. Ratio $1$.

**2.4 Antisymmetrised maps (PROVED).** If $\Phi(u\otimes v)=-\Phi(v\otimes u)$ then $R_2=0$. Symmetrising, $\Phi\mapsto\Phi\circ\mathrm{Sym}$, keeps $R_2$ and can only be useful through the different count of 2.6.

**2.5 Diagonal maps $\mathrm{diag}(B_i(u,v))$ (PROVED, exact value in 3.3).** $\sup R_2/C_2=(1-z^*(N))^{-2}$, $z^*(N)$ the largest fraction of stabilizer states on a hyperplane. This is the square of the diagonal degree-one value, attained by products of linear forms. A form "entangled across the two copies" vanishes on fewer pairs, not more: for example $B(u,v)=u^{\mathsf T}v$ vanishes on the fraction $z_1=\frac{N-1}{3N}$ of pairs, against $1-(1-z_1)^2$ for $\langle s|u\rangle\langle s'|v\rangle$.

So the heuristic of `08-degree-k-note.md`, that a good $\Phi$ must be far from a product across the copies, is the wrong way round for the ordered count: the extremal maps are tensor products across the copies.

**2.6 The variant Part 1 does not close: symmetric maps with the count $\binom{r+1}{2}$.**
If $\Phi(u\otimes v)=\Phi(v\otimes u)$, then $\psi\otimes\psi=\sum_jc_j^2s_j\otimes s_j+\sum_{j<k}c_jc_k(s_j\otimes s_k+s_k\otimes s_j)$ and $\Phi(s_j\otimes s_k+s_k\otimes s_j)=2\Phi(s_j\otimes s_k)$, so
$$\binom{r+1}{2}\ \ge\ \frac{R_2(\Phi)}{C_2(\Phi)}\qquad(\Phi\text{ symmetric}).\qquad\text{(PROVED)}$$
This is the count used in `08-degree-k-note.md`, and it is stronger than $r^2$. Write $\rho_2^\vee(N)=\sup\{R_2/C_2:\Phi\text{ symmetric}\}$. A symmetric $\Phi$ is a particular bilinear map, so $\rho_2^\vee(N)\le\rho_1(N)^2<4$ (PROVED). The tensor square is not symmetric, so Theorem 2 gives no lower bound on $\rho_2^\vee$.

- With this count, $R_2/C_2>1$ certifies $\chi\ge2$ and $R_2/C_2>3$ certifies $\chi\ge3$; $\chi\ge4$ would need $R_2/C_2>6$ and is impossible. So a symmetric bilinear rank method certifies at most $\chi\ge3$ (PROVED), one more than a linear method.
- Whether it ever certifies $3$ is the question $\rho_2^\vee(N)>3$. It needs $\rho_1(N)>\sqrt3$. From S42002, $\rho_1(N)\le\frac{2N}{N+1}$, which is below $\sqrt3$ for $N\le4$. So no symmetric bilinear method certifies $\chi\ge3$ at $n\le2$ (PROVED), and none does at any $n$ with $\rho_1(N)\le\sqrt3$ (PROVED implication; the hypothesis is OPEN for $n\ge3$, and would follow from $\sup_N\rho_1(N)=\frac32$, which the settled cases suggest). For $n\ge3$ the question is OPEN, with window $3<R_2/C_2\le4/(1+1/N)^2$.
- Constructions tried in the symmetric class. (i) $\mathrm{diag}\big(\ell_i(u)\ell_i(v)\big)_i$: on $(s,s)$ the nonzero count is that of $\mathrm{diag}(\ell_i)$ at $s$, so the ratio is the degree-one ratio, at most $\rho_1$. The diagonal pairs $(s,s)$ are the bottleneck. (ii) $\mathrm{diag}\big(\ell_a(u)\ell_b(v)+\ell_b(u)\ell_a(v)\big)_{a<b}$ with $\ell_a$ the forms vanishing at stabilizer states: the quadric $\ell_a\ell_b$ vanishes on two hyperplanes' worth of states $(s,s)$, but on $(s,s')$ with $\ell_a(s)=0$, $s'\ne s$, the form equals $\ell_b(s)\ell_a(s')$, which is nonzero unless a second coincidence holds. Off-diagonal pairs are now the bottleneck. This is the same death as the earlier candidates: forms small on $s\otimes s$ are not small on $s\vee s'$. (iii) The exact optimum over all symmetric diagonal maps at $n=1$ is $\frac97$ (3.4), a mixture of type (i) and three forms of rank two; it is above the degree-one value $\frac65$ and below the ordered value $\frac{36}{25}$.

I found no symmetric map with $R_2/C_2>3$, and no proof that none exists for $n\ge3$.

## Part 3. Exact small cases

Conventions. Bilinear forms are $B(u,v)=u^{\mathsf T}Mv$. One-qubit stabilizer states: $0=(1,0)$, $1=(0,1)$, $\pm=(1,\pm1)$, $\pm i=(1,\pm i)$, the six vertices of an octahedron on $\mathbb P^1$. $\mathcal S$ is the set of $n$-qubit stabilizer states, $z^*(N)$ the largest fraction of $\mathcal S$ on a hyperplane of $\mathbb C^N$. The second referee of S42002 proves $z^*(2)=\frac16$, $z^*(4)=\frac14$ and $\frac{N-1}{3N}\le z^*(N)\le\frac{N-1}{2(N+1)}$; I re-derived the case $N=2$ only.

**3.1 Zeros of one bilinear form at $n=1$ (PROVED).** Let $M\ne0$ be $2\times2$.
- $\mathrm{rank}\,M=2$: for each $u$ the form $v\mapsto u^{\mathsf T}Mv$ is nonzero and has one projective zero. So $B$ vanishes on at most $6$ of the $36$ ordered pairs. Attained: $M=I$ (zeros $(0,1),(1,0),(+,-),(-,+),(+i,+i),(-i,-i)$) and $M=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ (zeros the six pairs $(s,s)$).
- $\mathrm{rank}\,M=1$, $M=ab^{\mathsf T}$, $B=(a\cdot u)(b\cdot v)$: zero iff $a\cdot u=0$ or $b\cdot v=0$. Each condition holds for at most one stabilizer state. At most $6+6-1=11$ of $36$. Attained when both zeros are stabilizer states.
- On the diagonal, $\psi^{\mathsf T}M\psi\equiv0$ iff $M$ is antisymmetric, that is $M\propto\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ at $N=2$. Otherwise it is a nonzero quadric and is nonzero at generic $\psi$.

**3.2 Best ratio at $n=1$ (PROVED).** For diagonal maps and for all bilinear maps the answer is the same:
$$\sup_\Phi\frac{R_2}{C_2}=\frac{36}{25}\quad(n=1).$$
Diagonal maps, direct proof. Let the forms be $B_1,\dots,B_m\ne0$, of which $m_a$ are antisymmetric. $R_2=m-m_a$: a generic $\psi$ avoids the finitely many quadrics. The number of (form, pair) incidences with $B_i(s,s')=0$ is at most $11(m-m_a)+6m_a$, so some pair has at most $\frac{1}{36}(11(m-m_a)+6m_a)$ vanishing forms and
$$C_2\ \ge\ \frac{25(m-m_a)+30m_a}{36}\ \ge\ \frac{25}{36}R_2 .$$
Equality: the $36$ forms $(a\cdot u)(b\cdot v)$ with $a^\perp,b^\perp$ stabilizer states; every pair kills exactly $11$. $R_2=36$, $C_2=25$.
All bilinear maps: Corollary 3(b).
So at $n=1$ nothing beats the tensor square of the degree-one optimum, and $\sqrt{36/25}=\frac65<2$.

**3.3 Diagonal maps for every $n$ (PROVED).**

Lemma D. A nonzero bilinear form on $\mathbb C^N\times\mathbb C^N$ vanishes on at most the fraction $1-(1-z^*)^2$ of the ordered pairs in $\mathcal S\times\mathcal S$, $z^*=z^*(N)$.
Proof. $K=\{u:u^{\mathsf T}M=0\}$ is a proper subspace, so it lies in a hyperplane and contains $k_0\le z^*|\mathcal S|$ stabilizer states. For $s\notin K$ the linear form $v\mapsto s^{\mathsf T}Mv$ is nonzero and vanishes on at most $z^*|\mathcal S|$ states. The number of zeros is at most $k_0|\mathcal S|+(|\mathcal S|-k_0)z^*|\mathcal S|$, which increases with $k_0$. $\square$

Proposition D. For diagonal maps, $\sup R_2/C_2=(1-z^*(N))^{-2}$.
Proof. Upper bound: with $m$ nonzero forms, $C_2$ is at least the average over pairs of the number of nonvanishing forms, which is at least $(1-z^*)^2m\ge(1-z^*)^2R_2$ by Lemma D. Lower bound: let $\ell$ be a linear form vanishing on the fraction $z^*$ of $\mathcal S$ and take the forms $\ell(Uu)\ell(Vv)$ for $U,V$ in the Clifford group modulo phases, $G$. None is antisymmetric, so $R_2=|G|^2$. As $U$ runs over $G$, $Us$ visits every stabilizer state equally often (transitive action), so for every pair $(s,s')$ the nonvanishing count is $((1-z^*)|G|)^2$. $\square$

Values: $n=1$: $\frac{36}{25}$. $n=2$: $\frac{16}{9}$; a nonzero bilinear form on $\mathbb C^4\times\mathbb C^4$ vanishes on at most $3600-45^2=1575$ of the $3600$ pairs. General $n$: between $(\frac{3N}{2N+1})^2\to\frac94$ and $(\frac{2(N+1)}{N+3})^2\to4$.
For all bilinear maps at $n=2$: $\rho_1(4)^2\in[\frac{16}{9},\frac{64}{25}]$ (Theorem 2); the exact value needs $\rho_1(4)$, which is OPEN (non-diagonal linear maps at $n=2$ are not classified).

**3.4 Symmetric diagonal maps at $n=1$, the count of 2.6 (PROVED): the best ratio is $\frac97$.**

Setting. Forms $P_i(u,v)=u^{\mathsf T}M_iv$ with $M_i$ symmetric and nonzero, $i\le m$. Every $\psi^{\mathsf T}M_i\psi$ is a nonzero quadric, so $R_2=m$. $C_2$ is the largest number of nonvanishing forms over the $21$ unordered pairs: $6$ diagonal $\{s,s\}$, $12$ adjacent (an edge of the octahedron), $3$ antipodal.

Zero sets of one form.
- $M=aa^{\mathsf T}$. Zero at $\{u,v\}$ iff $a\cdot u=0$ or $a\cdot v=0$. If $a$ vanishes at the stabilizer state $s_0$: the $6$ pairs containing $s_0$, that is $1$ diagonal, $4$ adjacent, $1$ antipodal. Otherwise none.
- $\mathrm{rank}\,M=2$. $u^{\mathsf T}Mv=0$ iff $v=\phi(u)$ for a projective-linear map $\phi$ of $\mathbb P^1$; the relation is symmetric, so $\phi$ is an involution, and $\phi\ne\mathrm{id}$ because $M$ is not antisymmetric. A non-identity involution has exactly two fixed points (the zeros of the quadric) and is determined by them. Zeros of the form: $\{s,s\}$ for fixed stabilizer points $s$, and $\{s,s'\}$ for swapped stabilizer points.
  - Fixed points $0,1$ (antipodal): $\phi$ is the half-turn about that axis, $M\propto\begin{pmatrix}0&1\\1&0\end{pmatrix}$; it swaps $+\leftrightarrow-$ and $+i\leftrightarrow-i$. Zeros: $2$ diagonal, $2$ antipodal.
  - Fixed points $0,+$ (adjacent): in the coordinate $w=u_1/(u_0-u_1)$, $\phi$ is $w\mapsto-w$. The other four states have $w=-1,-\frac12,\frac{-1+i}2,\frac{-1-i}2$, and none of the negatives is in the set. Zeros: $2$ diagonal, nothing else. The Clifford group is transitive on the $12$ edges, so this holds for every adjacent pair.
  - One fixed stabilizer point: at most $1$ diagonal and $2$ further pairs. No fixed stabilizer point: at most $3$ pairs.

Upper bound. Give weight $\frac19$ to each diagonal pair, $\frac1{36}$ to each adjacent pair, $0$ to each antipodal pair (total $\frac69+\frac{12}{36}=1$). The weight of the zero set of a nonzero symmetric form is: $\frac19+\frac4{36}=\frac29$ for $aa^{\mathsf T}$; $\frac29$ with two fixed stabilizer points; at most $\frac19+\frac2{36}=\frac16$ with one; at most $\frac3{36}$ with none. So it is at most $\frac29$ always. Summing over the $m$ forms, some pair has at most $\frac29m$ vanishing forms: $C_2\ge\frac79m$.

Construction with equality. Nine forms: the six $(a\cdot u)(a\cdot v)$ with $a\in\{(0,1),(1,0),(1,-1),(1,1),(1,i),(1,-i)\}$ (vanishing at $0,1,+,-,+i,-i$ respectively), and the three
$$u_0v_1+u_1v_0,\qquad u_0v_0-u_1v_1,\qquad u_0v_0+u_1v_1 .$$
Vanishing forms at each pair: a diagonal pair, $1+1=2$ (for example at $\{+,+\}$: $a=(1,-1)$ and $u_0v_0-u_1v_1$); an adjacent pair, $2+0=2$ (the three rank-two forms have quadrics $2u_0u_1$, $u_0^2-u_1^2$, $u_0^2+u_1^2$ with antipodal fixed points $\{0,1\}$, $\{+,-\}$, $\{+i,-i\}$, so by the classification they have no adjacent zero; spot checks on $\{0,+\}$, $\{0,+i\}$, $\{+,+i\}$ give the values $1,1,1$; $i,1,1$; $1+i,1-i,1+i$); an antipodal pair, $2+2=4$. So $R_2=9$, $C_2=7$. $\square$

Reading. $\frac97<3$: no certificate of $\chi\ge3$, as must be at $n=1$ where $\chi\le2$. The symmetric optimum uses forms of rank two across the copies, so in the symmetric class the extremal maps are not products; but the gain over degree one is from $\frac65$ to $\frac97$, and the ordered value $\frac{36}{25}$ is not reached. For all symmetric bilinear maps at $n=1$ (not only diagonal) the best ratio lies in $[\frac97,\frac{36}{25}]$; where is OPEN.

## Part 4. Degree $k$

Definitions. For linear $\Phi:(\mathbb C^N)^{\otimes k}\to\mathbb C^{a\times b}$: $R_k=\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})$, $M_k=\max\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k)$, $C_k=\max\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)$ over stabilizer states.

**Theorem 4 (PROVED, given S42002 for the last inequality).** For every $n$ and $k$,
$$\sup_{\Phi\ne0}\frac{R_k}{C_k}=\sup_{\Phi\ne0}\frac{M_k}{C_k}=\rho_1(N)^k\le\Big(\frac{2N}{N+1}\Big)^k<2^k .$$
Proof. Upper bound. Take $(\psi_1,\dots,\psi_k)$ attaining $M_k$ and put $m_0=M_k$. For $j=1,\dots,k$ in turn, the map $\varphi\mapsto\Phi(s_1\otimes\dots\otimes s_{j-1}\otimes\varphi\otimes\psi_{j+1}\otimes\dots\otimes\psi_k)$ is linear, with largest rank at least its rank at $\varphi=\psi_j$, which is $m_{j-1}>0$. So some stabilizer state $s_j$ gives rank $m_j\ge m_{j-1}/\rho_1(N)$. After $k$ steps $C_k\ge m_k\ge M_k/\rho_1(N)^k$, and $R_k\le M_k$. Lower bound: $\Phi_1^{\otimes k}$ has $R_k=R(\Phi_1)^k$ and $C_k=C(\Phi_1)^k$. $\square$

**Corollary 5 (PROVED). Ordered count.** From $\psi=\sum_{j\le r}c_js_j$ one gets $r^k\ge R_k/C_k$, so the certified bound is $r\ge(R_k/C_k)^{1/k}\le\rho_1(N)<2$. For every $k$, and for $k$ growing with $n$ in any way, a degree-$k$ rank method with this count certifies $\chi\ge2$ and nothing more. As a real number the certified quantity $(R_k/C_k)^{1/k}$ has supremum exactly $\rho_1(N)$ for every $k$: degree $k$ is exactly as strong as degree one, and tensor powers are extremal.

**Symmetric count.** If $\Phi$ factors through $\mathrm{Sym}^k(\mathbb C^N)$, then $\psi^{\otimes k}$ is a combination of the $\binom{r+k-1}{k}$ symmetrised products of the $s_j$, and $\Phi(s_1\vee\dots\vee s_k)=\Phi(s_1\otimes\dots\otimes s_k)$, so
$$\binom{r+k-1}{k}\ \ge\ \frac{R_k}{C_k}\qquad\text{(PROVED)} .$$
Write $\rho_k^\vee(N)$ for the supremum of $R_k/C_k$ over such $\Phi$.

**Proposition 6 (PROVED).** (a) $\rho_k^\vee(N)\le\min\big(\rho_1(N)^k,\binom{N+k-1}{k}\big)$. (b) A symmetric degree-$k$ rank method certifies $\chi\ge r+1$ only if $\binom{r+k-1}{k}<\rho_1(N)^k<2^k$; this forces $r\le k$. So it certifies at most $\chi\ge k+1$.
Proof. (a) First bound: Theorem 4, a symmetric map being a particular map. Second: expand $\psi$ in a stabilizer basis; $\psi^{\otimes k}$ is a combination of $\binom{N+k-1}{k}$ symmetrised products of stabilizer states. (b) To exclude $\chi=r$ one needs $R_k/C_k>\binom{r+k-1}{k}$. If $r\ge k+1$ then $\binom{r+k-1}{k}\ge\binom{2k}{k}=\prod_{i\le k}\frac{k+i}{i}\ge2^k$. $\square$

The largest $r+1$ allowed by $\binom{r+k-1}{k}<2^k$: $2$ for $k=1$; $3$ for $k=2,3$; $4$ for $k=4,5,6$; $5$ for $k=7,8,9$; $6$ for $k=10$ ($\binom{14}{10}=1001<1024$). For large $k$ it is about $0.29k$ (SKETCH: the root of $(1+c)H_2(\frac1{1+c})=1$ is $c\approx0.294$, by hand). With $\rho_1\le\frac32$ in place of $2$ it would be about $0.13k$.

**Answers to the questions of Part 4.**
1. Best certified bound as a function of $k$. Ordered count: $2$, for all $k$ (PROVED, sharp). Symmetric count: at most $k+1$, and at most about $0.29k$ for large $k$ (PROVED and SKETCH as marked). Whether the symmetric count ever certifies more than $2$ is OPEN: no example with $R_k/C_k>k+1$ is known to me, and none exists at $n=1$ for any $k$ (there $\chi\le2$), nor at $n\le2$ for $k=2$.
2. Could $k$ growing with $n$ help? With the ordered count, no (PROVED). With the symmetric count it is not excluded by anything here, but the price is fixed by Proposition 6: a bound $\chi\ge r$ needs degree $k\ge r-1$ (about $3.4r$ for large $r$). A bound $n^{1+\epsilon}$ on $\chi(T^{\otimes n})$ would need $k\ge n^{1+\epsilon}$ and a map on $\mathrm{Sym}^k(\mathbb C^N)$ whose rank on $T^{\otimes nk}$ exceeds its rank on every product of $k$ stabilizer states by a factor more than $\binom{r+k-1}{k}$, a number that itself must lie below $\rho_1(N)^k$. So the map must be close to extremal for Theorem 4 on the exponential scale while being symmetric. The only symmetric maps I can analyse (3.4, and (i)-(ii) of 2.6) are far from extremal: their bottleneck alternates between the diagonal products $s\vee\dots\vee s$ and the mixed ones.
3. The barrier $\rho_1^k$ is not the truth for symmetric maps: at $n=1$, $\rho_k^\vee(2)\le k+1<(\frac65)^k$ for $k\ge16$. So Theorem 4 is sharp for the ordered count and not for the symmetric one.

**The smallest open test (OPEN).** Generic two-qubit states have $\chi=4$ (the vectors of rank at most $3$ lie on finitely many hyperplanes). Is there $k$ and a linear $\Phi$ on $\mathrm{Sym}^k(\mathbb C^4)$ with $R_k/C_k>k+1$? By Proposition 6(a) with $\rho_1(4)\le\frac85$ this needs $k\ge3$; with $\rho_1(4)=\frac43$ (the diagonal value) it needs $k\ge8$. A yes would be a rank certificate of $\chi\ge3$, which S42002 shows no linear method gives; a no for all $n,k$ would extend S42002 to every degree in the strong sense.

## Part 5. Strongest clean result, and what is open

**Main result (PROVED; the proof is Theorem 1, Theorem 2 and Theorem 4 above, about fifteen lines in all).**

> For every $n$, every $k\ge1$ and every nonzero linear $\Phi:(\mathbb C^N)^{\otimes k}\to\mathbb C^{a\times b}$ there are stabilizer states $s_1,\dots,s_k$ with
> $$\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)\ \ge\ \rho_1(N)^{-k}\max_{\psi_1,\dots,\psi_k}\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k)\ \ge\ \Big(\frac{N+1}{2N}\Big)^{k}\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k}),$$
> and the constant $\rho_1(N)^{-k}$ is best possible for every $n$ and $k$ (tensor powers). In particular $\sup_{n,\Phi}R_2/C_2=\sup_N\rho_1(N)^2\in[\frac94,4]$, so S42005 has the answer "finite", and the bound $\chi(\psi)^k\ge R_k/C_k$ never certifies more than $\chi\ge2$.

What a referee should check, line by line.
1. $R_k\le M_k$ (trivial).
2. Fixing all tensor factors but one gives a complex-linear map of the remaining factor whose largest rank is at least the current rank; the definition of $\rho_1$ (or S42002) then gives a stabilizer state in that slot losing at most the factor $\rho_1(N)\le\frac{2N}{N+1}$. Later choices may depend on earlier ones.
3. $k$ steps; the final tuple is a product of stabilizer states, so its rank is at most $C_k$.
4. Sharpness: $\mathrm{rank}(A\otimes B)=\mathrm{rank}\,A\cdot\mathrm{rank}\,B$ for Kronecker products.
The only input is S42002 (refereed twice). The first inequality of the display uses nothing but the definition of $\rho_1$.

**Exact values (PROVED).**
- $n=1$, all bilinear maps: $\sup R_2/C_2=\frac{36}{25}$ (3.2; uses $\rho_1(2)=\frac65$ from the second referee report of S42002).
- Diagonal bilinear maps, every $n$: $\sup R_2/C_2=(1-z^*(N))^{-2}$; equal to $\frac{36}{25}$ at $n=1$ and $\frac{16}{9}$ at $n=2$ (3.3; uses $z^*(4)=\frac14$ from the same report).
- Symmetric diagonal bilinear maps at $n=1$: $\sup R_2/C_2=\frac97$, attained by nine explicit forms (3.4).
- A symmetric bilinear rank method (count $\binom{r+1}{2}$) certifies at most $\chi\ge3$, and at most $\chi\ge2$ when $n\le2$ (2.6). A symmetric degree-$k$ method certifies at most $\chi\ge k+1$ (Proposition 6).

**Not settled (OPEN).**
1. The symmetric count. Is there any $n$, $k$ and $\Phi$ on $\mathrm{Sym}^k(\mathbb C^N)$ with $R_k/C_k>k+1$ (a certificate of $\chi\ge3$)? First cases: $k=2$, $n\ge3$, window $(3,\rho_1(N)^2]$, empty if $\rho_1(N)\le\sqrt3$; and $n=2$, $k\ge3$. This is the only version of the degree-$k$ idea left alive, and I could neither build such a map nor rule it out.
2. The true value of $\rho_k^\vee(N)$, even $\rho_2^\vee(2)\in[\frac97,\frac{36}{25}]$.
3. $\sup_N\rho_1(N)\in[\frac32,2]$ (already open in S42002). By Theorem 2 this is the whole content of the exact constant for S42005: the degree-two supremum is its square.
4. $z^*(N)$ for $n\ge3$ (open in the referee report); it fixes the diagonal constants here.
5. Real-linear maps of $\psi$ (not complex-linear or antilinear in each slot) are outside S42002 and so outside everything here.

**Suggested ledger actions (for the coordinator; I did not touch `ledger/`).**
- S42005 can be settled by a theorem card "degree-$k$ rank methods: $\sup M_k/C_k=\rho_1(N)^k<2^k$", `uses: [S42002]`, proof pointer this file, Parts 1 and 4. It needs a referee other than me.
- A new question card for OPEN 1 (the symmetric count), which is what `08-degree-k-note.md` was in fact asking.

**Things in the background files that need correcting.**
- S42005, Description: "the question is open in both directions" is not so; the two-step argument settles it, and the mixed marginals of a joint second-moment proof never have to be controlled. Its motivating bullet ("a ratio of $n^{4+\epsilon}$ would settle S41800") describes something that cannot happen.
- `08-degree-k-note.md`: "there is no dimension cap: a ratio $R_k/C_k$ of order $N^{k-o(k)}$ would give an exponential bound" is refuted: $R_k/C_k<2^k$ always. With the note's own symmetric count the certified bound is at most $k+1$. Its statement that $\Phi^{\otimes k}$ has ratio below $2^k$ is correct, and is in fact the extremal case, not a weak one. Its advice that a good map "must be far from a product across the $k$ copies" is wrong for the ordered count (products are extremal) and unproved for the symmetric count.
- The note's two dead candidates are consistent with Theorem 1; the second (Pauli expansion of $\psi\psi^\dagger$) is covered by the sesquilinear remark in Part 1, so it is not "outside S42002" in the relevant sense.
- I found nothing wrong in S42002 or in `07-referee-S42002-second.md`. I used from the latter: $\rho_1(2)=\frac65$ (re-checked), $z^*(4)=\frac14$ and the bounds on $z^*(N)$ (not re-checked).

**Not done.** No computation (no shell). Nothing at $n\ge2$ beyond diagonal maps. `01-barrier.md` not opened.
