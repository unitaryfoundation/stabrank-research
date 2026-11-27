# Line 41: families with arbitrary supports

Round 64, wave 4. Date 2026-11-26. Pure reasoning, no computation.

## 0. Summary

(to be filled)

## 1. Setting: frames, the exact survival formula, contraction

Notation of lines 10 and 21: $\langle\lambda,f\rangle=\sum_x\lambda_xf(x)$, $W=\mathrm{span}(s_1,\dots,s_R)$, $\Phi=\{\phi_0,\phi_1,\psi_a\}$ the six single-qubit stabilizer functionals with their Pauli types and signs (table in line 10, Section 1), $t=\tan\frac\pi8=\sqrt2-1$. A stabilizer function is $s=1_A\,i^q$ with $A=\{x:Hx=h\}$, $H\in\mathbb F_2^{c\times m}$ of rank $c$ (the *codimension* of $s$), $A_0=\ker H$. Put
$$\mathrm D(m,R)=\inf\|g-\tau_m\|_\infty\ \text{over combinations of }R\text{ stabilizer functions on }\mathbb F_2^m,\qquad\mathrm D_{fs}(m,R)=\text{the same for full-support ones.}$$
TE is $\mathrm D(m,2^{c'm})\ge2^{-Bm}$; $\mathrm{TE}_{fs}(B',c'')$ is $\mathrm D_{fs}(m,2^{c''m})\ge2^{-B'm}$ for all $m$.

**Stabilizer group.** $G_s$ is the group of Pauli operators $g$ (with sign) with $gs=s$. Standard fact (S), used throughout: $G_s$ consists of $2^m$ commuting Hermitian Pauli operators and $s\,s^\dagger=\|s\|_2^2\,2^{-m}\sum_{g\in G_s}g$.

**Frames.** A *frame* is $P=(P_1,\dots,P_m)\in\{X,Y,Z\}^m$; $\langle P\rangle$ is the group of the $\pm\prod_{j\in S}P_j$. The $2^m$ functionals $\lambda=\bigotimes_j\lambda_j\in\Phi^m$ with $\lambda_j$ of type $P_j$ are the *functionals of the frame*; they are indexed by their signs $\epsilon\in\{\pm\}^m$. Put
$$k_P(s)=\dim_{\mathbb F_2}\big(G_s\cap\langle P\rangle\big).$$
$k_{Z^m}(s)$ is the codimension of $s$ (the elements of $G_s\cap\langle Z\rangle$ are the $\pm Z^v$, $v\in\mathrm{row}(H)$).

**Lemma 1.1 (exact survival in a frame). PROVED, using (S).** Exactly $2^{m-k_P(s)}$ of the $2^m$ functionals of the frame $P$ have $\langle\lambda,s\rangle\ne0$. Hence for every probability distribution $\mu$ on frames, with uniform independent signs,
$$\sigma_\mu(s):=\Pr[\langle\lambda,s\rangle\ne0]=\mathbb E_{P\sim\mu}\,2^{-k_P(s)} .$$

*Proof.* Let $e_\lambda=\bar\lambda/\|\lambda\|_2$, so $\langle\lambda,f\rangle=\|\lambda\|_2\langle e_\lambda|f\rangle$ (Hermitian product). The table of line 10 says $\langle e_\lambda|g|f\rangle=\chi_\lambda(g)\langle e_\lambda|f\rangle$ for $g=\omega\prod_{j\in S}P_j\in\langle P\rangle$, with $\chi_\lambda(g)=\omega\prod_{j\in S}\epsilon_j$. If a Pauli operator $g$ is not in $\langle P\rangle$ up to a phase, some tensor factor of $g$ anticommutes with $P_j$, and then $\langle e_\lambda|g|e_\lambda\rangle=0$ (for a unit eigenvector $e$ of $P_j$ and $Q$ anticommuting with $P_j$: $\langle e|Q|e\rangle=\langle e|P_jQP_j|e\rangle=-\langle e|Q|e\rangle$). By (S),
$$|\langle e_\lambda|s\rangle|^2=\|s\|_2^22^{-m}\sum_{g\in G_s\cap\langle P\rangle}\chi_\lambda(g)=\|s\|_2^2\,2^{k_P(s)-m}\,\big[\chi_\lambda\equiv1\text{ on }G_s\cap\langle P\rangle\big].$$
$G_s\cap\langle P\rangle$ does not contain $-I$, so it maps injectively to the supports $S\in\mathbb F_2^m$, and $\chi_\lambda\equiv1$ is a system of $k_P(s)$ independent affine conditions on $\epsilon$. $\square$

*Checks.* (i) $s=\delta_{00}+\delta_{11}$, $G_s=\{I,XX,-YY,ZZ\}$: $k_P=1$ for $P\in\{XX,YY,ZZ\}$ and $0$ for the six other frames, so $\sigma_{1/3}=\frac19(3\cdot\frac12+6)=\frac56$, the value found by hand in line 10. (ii) $s=(-1)^{x_1x_2}$, $G_s=\{I,XZ,ZX,YY\}$: over the four frames in $\{X,Y\}^2$, $k_P=0,0,0,1$, so $\sigma_0=\frac78$, as in line 10. (iii) For $\mu$ uniform on $\{X,Y\}^m$ and full-support $s$ the formula is Corollary 1.2(a) of line 21, and for $\mu=\delta_{Z^m}$ it is the size of the support.

**Theorem 1.2 (frame union bound; card S41760). PROVED.** If $\sum_{i\le R}\mathbb E_{P\sim\mu}2^{-k_P(s_i)}<1$ for some distribution $\mu$ on frames (which may depend on the family), then $\tau_m\notin W$ and $\|g-\tau_m\|_\infty\ge\sin^{h}\frac\pi8$ for all $g\in W$, where $h$ is the largest number of non-$Z$ entries of a frame in the support of $\mu$.

*Proof.* Some functional $\lambda\in\Phi^m$ of some frame in the support kills all $s_i$; Lemmas 1.1 and 1.2 of line 10 (type-$Z$ factors have ratio $1$). $\square$

Items 1 to 4 of line 10's Theorem 3.1 are the cases $\mu=\delta_{Z^m}$, $\mu$ uniform on $\{X,Y\}^m$, and $\mu$ uniform. The gain here is that $\mu$ is arbitrary: Section 5 uses $\mu=\delta_{Z_J}\otimes\mathrm{unif}\{X,Y\}^F$.

**Lemma 1.3 (contraction). PROVED, using the standard fact of line 10, Lemma 2.2.** For $J\subseteq[m]$, $F=[m]\setminus J$ and $\lambda_J\in\Phi^J$ put $(\lambda_J\lrcorner f)(x_F)=\sum_{x_J}\lambda_J(x_J)f(x_J,x_F)$. Then
1. $\lambda_J\lrcorner s$ is $0$ or a stabilizer function on $\mathbb F_2^F$;
2. $\lambda_J\lrcorner\tau_m=\langle\lambda_J,\tau_J\rangle\,\tau_F$ and $\|\lambda_J\lrcorner f\|_\infty\le\|\lambda_J\|_1\|f\|_\infty$, so with $h$ the number of non-$Z$ factors of $\lambda_J$:
$$\mathrm{dist}_\infty(\tau_m,W)\ \ge\ \sin^h\tfrac\pi8\cdot\mathrm{dist}_\infty\big(\tau_F,\ \lambda_J\lrcorner W\big);$$
if all non-$Z$ factors are $\psi_2=-(1,1)$ the factor is $\cos^h\frac\pi8$.

*Proof.* (1) is the standard fact, one coordinate at a time. (2) $\tau_m=\tau_J\otimes\tau_F$; the ratio $|\langle\lambda_J,\tau_J\rangle|/\|\lambda_J\|_1$ is a product of $1$, $\sin\frac\pi8$ or $\cos\frac\pi8$ (line 10, Section 1), and $|\langle\psi_2,\tau_1\rangle|/2=|1+\zeta|/2=\cos\frac\pi8$. $\square$

Restriction to a subcube is contraction with type-$Z$ factors. Contraction is the common generalisation of the restrictions of line 21 (Lemma 5.2) and of "apply a Hadamard on $J$ and restrict the new variables".

## 2. Restrictions that keep a T-power target

An affine subspace $V$ of dimension $d$ with a parametrisation $\iota(t)=z\oplus Lt$, $t\in\mathbb F_2^d$, where $L\in\mathbb F_2^{m\times d}$ has rank $d$ and columns $L_1,\dots,L_d\in\{0,1\}^m$. For $U\subseteq[d]$ put $c_U=|\bigwedge_{i\in U}L_i|$ and $c^z_U=|z\wedge\bigwedge_{i\in U}L_i|$ (integers). Call $\iota$ *harmless* if $\tau_m\circ\iota=\chi\cdot(\tau_O\otimes1_{[d]\setminus O})$ for a full-support stabilizer function $\chi$ on $\mathbb F_2^d$ and a set $O\subseteq[d]$ of *magic coordinates*.

**Theorem 2.1 (classification; card S41761). PROVED.** For all $t\in\mathbb F_2^d$,
$$\tau_m(\iota(t))=\zeta^{|z|}\,\zeta^{\,p(t)},\qquad p(t)=\sum_i(c_i-2c^z_i)t_i-2\sum_{i<i'}(c_{ii'}-2c^z_{ii'})t_it_{i'}+4\sum_{i<i'<i''}c_{ii'i''}t_it_{i'}t_{i''}\pmod 8 .$$
Hence $\iota$ is harmless if and only if
$$|L_i\wedge L_{i'}|\ \text{is even for all }i\ne i'\qquad\text{and}\qquad|L_i\wedge L_{i'}\wedge L_{i''}|\ \text{is even for all distinct }i,i',i'',$$
and then $O=\{i:|L_i|\text{ odd}\}$ and $\chi=i^{q}$ with $q(t)=\sum_i\big(\tfrac{c_i-[i\in O]}2-c^z_i\big)t_i+2\sum_{i<i'}\big(\tfrac{c_{ii'}}2+c^z_{ii'}\big)t_it_{i'}$. Equivalently: the symmetric trilinear form $T(u,v,w)=|u\wedge v\wedge w|\bmod2$ on $V_0=L\,\mathbb F_2^d$ is diagonal in the basis $(L_i)$, $T=\sum_{i\in O}t_it'_it''_i$. The condition does not depend on $z$.

*Proof.* For bits $u_1,\dots,u_w$: $u_1\oplus\dots\oplus u_w=\frac12\big(1-\prod_i(1-2u_i)\big)=\sum_{\emptyset\ne U}(-2)^{|U|-1}\prod_{i\in U}u_i\equiv e_1-2e_2+4e_3\pmod8$ (elementary symmetric polynomials). Coordinate $j$ of $Lt$ is the XOR of the $t_i$ with $L_{ji}=1$; summing over $j$ gives $|Lt|\equiv\sum_ic_it_i-2\sum c_{ii'}t_it_{i'}+4\sum c_{ii'i''}t_it_{i'}t_{i''}\pmod8$. In the same way $|z\wedge Lt|\equiv\sum_ic^z_it_i-2\sum c^z_{ii'}t_it_{i'}\pmod4$, and $|z\oplus u|=|z|+|u|-2|z\wedge u|$. This is the formula for $p$. A multilinear integer polynomial vanishing mod $8$ on $\{0,1\}^d$ has all coefficients divisible by $8$ (Möbius inversion), so $\zeta^{p}$ determines the coefficients of $p$ mod $8$. A function $\chi\cdot(\tau_O\otimes1)$ with $\chi=i^{c+a\cdot t+2Q_b(t)}$ has exponent $2c+\sum_i(2a_i+[i\in O])t_i+4\sum_{i<i'}b_{ii'}t_it_{i'}$. Comparing: the cubic coefficients $4c_{ii'i''}$ must vanish mod $8$; the quadratic ones need $-2c_{ii'}\equiv0\pmod4$; the linear ones fix $O$ by parity; and then $a,b$ are as stated. $\square$

*Examples (checked by hand).*
- Subcubes and block patterns (columns $\mathbf 1_{B_l}$ with disjoint supports; line 21, Lemma 5.2): all overlaps are $0$. A block of even size gives a non-magic coordinate. $\{x_1=x_2\}$ is the block $\{1,2\}$: $\zeta^{2t}=i^t$, so $\tau_m$ restricts to $i^{x_1}\tau_{m-2}$.
- $\{x_1+x_2+x_3=0\}$ is harmless in no basis. With $a=110$, $b=011$ and $e_j$, $j\ge4$: $T(a,a,b)=1$. If some basis diagonalised $T$, then for all $u,v$ the vector $u*v$ (coordinatewise product in that basis, on $O$) would satisfy $T(u,v,w)=T(u*v,u*v,w)$ for all $w$, and $(u*v)*v=u*v$. Since $T(p,p,w)=\langle p,w\rangle$ and $V_0\cap V_0^\perp=0$ here, $p=a*b$ is the unique vector of $V_0$ with $\langle p,w\rangle=T(a,b,w)$ for all $w\in V_0$, which is $p=a+b$ ($\langle a+b,a\rangle=\langle a+b,b\rangle=1=T(a,b,a)=T(a,b,b)$, and both sides vanish on the $e_j$). Then $T(a*b,b,w)=T(a,b,w)$ would have to hold for all $w$, but $T(a+b,b,w)-T(a,b,w)=T(b,b,w)=\langle b,w\rangle\ne0$ at $w=a$. Directly for $m=3$: the restriction is $(1,i,i,i)$ on $(000,110,011,101)$, and $1\cdot i\ne\pm i\cdot i$.
- A harmless restriction that is not a block pattern: $L_1=11111000$, $L_2=11000111$ in $\mathbb F_2^8$ (weights $5,5$, overlap $2$). The weights of $0,L_1,L_2,L_1+L_2$ are $0,5,5,6$, so $\tau_8\circ\iota=(1,-\zeta,-\zeta,-i)=\chi\,\tau_2$ with $\chi=(1,-1,-1,-1)=(-1)^{t_1+t_2+t_1t_2}$, a stabilizer function; the formula gives $b_{12}=c_{12}/2=1$ and $a_i=(5-1)/2=2$. No basis of this $V_0$ has disjoint supports (the three weights are $5,5,6$, and none is the sum of the other two).

**Proposition 2.2 (what harmless restrictions do to supports). PROVED.** Let $\iota$ be harmless with magic set $O$ and $s=1_Ai^q$, $A=\{Hx=h\}$.
1. $s\circ\iota$ is $0$, or a stabilizer function on $\mathbb F_2^d$ whose support has codimension $\mathrm{rank}(HL)$. It has full support iff $HL=0$ and $Hz=h$.
2. If $\mathbf 1\in\mathrm{row}(H)$ (the support of $s$ lies in one parity class) and $O\ne\emptyset$, then $s\circ\iota$ never has full support.

*Proof.* (1) $H\iota(t)=Hz+HLt$. (2) $\langle\mathbf 1,L_i\rangle=|L_i|\bmod2=1$ for $i\in O$, so $\mathbf 1^TL\ne0$. $\square$

So no restriction that keeps a single magic coordinate turns a parity-supported function into a full-support one: the two summands of $\tau_2=(\delta_{00}+i\delta_{11})+\zeta(\delta_{01}+\delta_{10})$ are of this kind. A high-weight check is removed by a contraction with $(1,1)$ instead (Theorem 3.2 below), at no cost. Harmless restrictions beyond block patterns carry a twist $\chi$ whose matrix $b_{ii'}=c_{ii'}/2+c^z_{ii'}$ is forced by $V$; after such a restriction the constant function becomes $\bar\chi$ relative to $\tau_O$, so line 10's classes are not preserved unless $\mathrm{rk}_\Delta(\chi)$ is small. I found no use for them that block patterns and contractions do not already give. **partial** (classification complete, no application).

## 3. Reduction to full support: what restriction and contraction give

### 3.1 The cost of a proper support

Let $\phi(c)$ be the least number of full-support stabilizer functions on $\mathbb F_2^c$ whose span contains $\delta_0$.

**Lemma 3.1 (card S41763). PROVED.**
1. $\delta_{00}=\frac12\big[(-1)^{y_1y_2}+(-1)^{y_1+y_2}\big]$ on $\mathbb F_2^2$. Hence $\phi(1)=\phi(2)=2$, $\phi(c+c')\le\phi(c)\phi(c')$, $\phi(c)\le2^{\lceil c/2\rceil}$, and $\phi(3)\ge3$.
2. Every stabilizer function of codimension $c$ on $\mathbb F_2^m$ is a combination of $\phi(c)$ full-support stabilizer functions. Hence $\mathrm D(m,R)\ge\mathrm D_{fs}\big(m,\phi(m)R\big)\ge\mathrm D_{fs}\big(m,2^{\lceil m/2\rceil}R\big)$.

*Proof.* (1) The values on $(00,10,01,11)$ are $(1,1,1,-1)+(1,-1,-1,1)=(2,0,0,0)$. $\phi(1)\ge2$ and $\phi(2)\ge2$ since $\delta_0$ is not of full support. Tensor products of full-support stabilizer functions are full-support stabilizer functions. For $\phi(3)\ge3$: if $\delta_0=\alpha s_1+\beta s_2$ on $\mathbb F_2^3$, then $s_1/s_2=i^{q}$ is constant on the seven nonzero points and takes another value at $0$. With $q(x)-q(0)=a\cdot x+2Q_b(x)$: all $a_j$ equal some $\theta\ne0$, the points $e_j+e_k$ give $2\theta+2b_{jk}=\theta$, so $\theta=2$ and $b_{jk}=1$, and then $q(111)-q(0)=3\theta+6\equiv0\ne\theta$. (2) Choose pivots so that $A=\{x_\Pi=Nx_{\Pi^c}+h\}$. Then $x_{\Pi^c}$ are affine coordinates on $A$, so $s=1_A\cdot\tilde s$ with $\tilde s(x)=s(Nx_{\Pi^c}+h,x_{\Pi^c})$ a full-support stabilizer function on $\mathbb F_2^m$, and $1_A(x)=\delta_0(Hx+h)$. Write $\delta_0=\sum_ka_kf_k$ with $f_k=i^{q_k}$ full-support stabilizer functions on $\mathbb F_2^c$. Each $f_k(Hx+h)$ is a full-support stabilizer function on $\mathbb F_2^m$: the entries of $Hx+h$ are XORs, $u\oplus v=u+v-2uv$, and substituting into $q_k$ gives mod $4$ a polynomial of the same shape (the products $2\cdot uv\cdot w$ and the corrections $-2uv$ in the quadratic part vanish mod $4$ after multiplication by $2$, and $a\,(u+v-2uv)$ is of the allowed shape). $\square$

So $\theta:=\lim_c\frac1c\log_2\phi(c)$ exists and $\theta\le\frac12$. **$\mathrm{TE}_{fs}$ with an exponent $c''>\theta$ implies TE with $c'=c''-\theta$ and the same $B$, with no restriction at all.** Whether $\theta=0$, and whether $\mathrm{TE}_{fs}$ can hold with $c''>\frac12$ (it requires $\chi_{fs}(\tau_m)\ge2^{c''m}$; I only know $\chi_{fs}(\tau_m)\le3^{m/2}=2^{0.79m}$, Section 6), is OPEN. A lower bound $\phi(c)\ge2^{\Omega(c)}$ is not proved here: the Gram bound gives $R\ge\lambda_{\min}$ for a family representing $\delta_0$, which is $2^{c/2}$ for the family of item 1 and says nothing for ill-conditioned ones.

### 3.2 Restriction, contraction, and the reducible families

**Lemma 3.2 (a member under restriction and under summation). PROVED.** Let $s=1_Ai^q$, $A=\{Hx=h\}$ of codimension $c$.
1. For $J\subseteq[m]$, $F=J^c$, let $k_J(s)=\dim\{v\in\mathrm{row}(H):\mathrm{supp}\,v\subseteq J\}\ge c-|F|$. For $y$ uniform in $\mathbb F_2^J$ the restriction of $s$ to $\{x_J=y\}$ is nonzero with probability $2^{-k_J(s)}$, and then its support has codimension $c-k_J(s)$ in $\mathbb F_2^F$.
2. For $P\subseteq[m]$ let $H^P$ be the submatrix of the columns in $P$. If $\mathrm{rank}\,H^P=|P|$, then $(\Sigma_Ps)(x')=\sum_{x_P}s(x_P,x')$ is a stabilizer function on $\mathbb F_2^{P^c}$ with unit values on its support, of codimension $c-|P|$.

*Proof.* (1) The projection $\pi_J(A)$ is an affine subspace with direction $\pi_J(A_0)$, and $\pi_J(A_0)^\perp=\{v\in\mathbb F_2^J:(v,0)\in\mathrm{row}(H)\}$, so $|\pi_J(A)|=2^{|J|-k_J}$. The fibres have dimension $(m-c)-(|J|-k_J)$. The bound on $k_J$: the restriction of $\mathrm{row}(H)$ to $F$ has dimension at most $|F|$. (2) $A_0\cap\mathbb F_2^P=\ker H^P=0$, so every fibre of $A\to\mathbb F_2^{P^c}$ has at most one point, $\Sigma_Ps$ is $s$ transported by the affine bijection $A\to\pi_{P^c}(A)$, and $\dim\pi_{P^c}(A)=m-c$. $\square$

**Theorem 3.3 (reduction; card S41762). PROVED.** Let $[m]=J\sqcup P\sqcup F$ with $|F|=m'$, $|P|=p$, and let $K\ge0$. Split the family into two kinds:
- kind II: any members with $\sum_{i\in\mathrm{II}}2^{-k_J(s_i)}<1$;
- kind I: members with $\mathrm{rank}\,H_i^P=p$ and $c_i-k_J(s_i)-p\le K$.

Then
$$\mathrm{dist}_\infty(\tau_m,W)\ \ge\ \cos^p\tfrac\pi8\cdot\mathrm D_{fs}\big(m',\ \phi(K)\,|\mathrm I|\big).$$

*Proof.* By Lemma 3.2(1) some $y$ makes all members of kind II vanish on $\{x_J=y\}$. Restrict to it: $\tau_m$ becomes a unit times $\tau_{P\cup F}$, the error does not grow, and a member of kind I becomes $0$ or a function of codimension $c_i-k_J(s_i)$ whose check matrix on $P\cup F$ still has independent columns in $P$ (its row space projects onto $\mathbb F_2^P$ because $\mathrm{row}(H_i)$ does). Now contract $P$ with $(1,1)^{\otimes P}$ (Lemma 1.3): the target becomes $(1+\zeta)^p\tau_F$, the error is multiplied by at most $2^p$, and by Lemma 3.2(2) each survivor has codimension at most $K$ on $\mathbb F_2^F$, hence is a combination of $\phi(K)$ full-support functions (Lemma 3.1; $\phi$ is nondecreasing since $\delta_0^{(c)}$ is a restriction of $\delta_0^{(c+1)}$). Divide by $(1+\zeta)^p$, of modulus $(2\cos\frac\pi8)^p$. $\square$

**Corollary 3.4 ($\mathrm{TE}_{fs}$ implies TE for reducible families). PROVED.** Assume $\mathrm{TE}_{fs}(B',c'')$. Let a family of $R$ stabilizer functions on $\mathbb F_2^m$ admit a partition as in Theorem 3.3 with $m'\ge\gamma m$ and $K\le\kappa m'$, $\kappa<2c''$. If $R\le2^{(c''-\kappa/2)\gamma m-1}$ then $\|g-\tau_m\|_\infty\ge2^{-(B'+0.115)m}$ for all $g\in W$.

*Proof.* $\phi(K)R\le2^{K/2+1}R\le2^{c''m'}$, and $\cos\frac\pi8=2^{-0.1142}$. $\square$

**Who is reducible.**
- *Cylinders* ($P=\emptyset$, $K=0$): all checks of all members are supported in a set $J$ of at most $(1-\gamma)m$ coordinates. This is the reduction by subcubes asked for in the brief, and it is all that subcubes give.
- *Common pivots* ($J=\emptyset$, $K=0$): all supports have the same codimension $p\le(1-\gamma)m$ and a common set $P$ of independent check columns; for instance all supports are cosets of one subspace. *Parity-supported families* are the case $p=1$, $P=\{m\}$: $\mathrm{dist}_\infty(\tau_m,W)\ge\cos\frac\pi8\,\mathrm D_{fs}(m-1,R)$. Check at $m=2$: $\{\delta_{00}+i\delta_{11},\ \delta_{01}+\delta_{10}\}$ sums over $x_2$ to $\{(1,i),(1,1)\}$, and indeed $(1+\zeta)\tau_1=(1,i)+\zeta(1,1)$.
- *Bounded codimension* ($J=P=\emptyset$): all codimensions at most $K$, cost $\phi(K)$.
- *Two scales*: codimensions either at least $m'+p+\log_2(2R)$ (kind II, since $k_J\ge c-m'-p$) or in $[p,p+K]$ with a common pivot set.

**What is not reducible, and why (the circularity).** Kind II needs $k_J(s_i)\ge\log_2R$, hence codimension above $m'+p+\log_2R$ for generic supports; kind I needs codimension at most $p+K$ with $\phi(K)R\le2^{c''m'}$, hence $K<2c''m'$ with the bound $\phi(K)\le2^{\lceil K/2\rceil}$. Members with codimension in the window $(p+2c''m',\ p+m'+\log_2R)$ and generic checks are of neither kind, for every choice of $m'$ and $p$. The window is empty only if $c''>\frac12$. So with the tools of this section the reduction of TE to $\mathrm{TE}_{fs}$ on $\gamma m$ variables is proved exactly for the families of Theorem 3.3, and for all families only under the (unverified, possibly false) strengthening $c''>\theta$ of Section 3.1. Proposition 4.4 shows that this is not a defect of the bookkeeping.

## 4. Partial Fourier transforms and product targets

(to be filled)

## 5. Mixtures

(to be filled)

## 6. Are proper supports genuinely harder?

(to be filled)

## Hand-back

(to be filled)
