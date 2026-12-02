# Referee report on S42006 (degree-$k$ rank methods have ratio below $2^k$)

Date: 2026-12-02. Referee: fresh-context subagent, not the prover. Tools: Read, Write, Edit only; no computation.

## What I read

- `ledger/README.md`, lines 1 to 100 (card format, statuses).
- `ledger/cards/S42006-multilinear-rank-methods-ratio-below-two-to-the-k.md`, whole card.
- `ledger/cards/S42002-linear-rank-methods-certify-at-most-stabilizer-rank-two.md`, whole card. I take its Statement as given and did not re-referee it.
- `attacks/auto-S42005-bilinear-rank-methods/01-barrier.md`, whole file (Sections 4 and 5 line by line, the rest read once).
- `attacks/auto-S42005-bilinear-rank-methods/02-construction.md`, whole file (Parts 1 and 4 line by line).
- `ledger/cards/S42005-Q-do-bilinear-rank-methods-certify-unbounded-stabilizer-rank.md`, whole card.
- `ledger/dossiers/dossier-S42007.md` and the head of `ledger/objects/object-S0001.md`, only to confirm that S0001 and S42007 exist.

**Verdict: Correct.**

The Statement of S42006 is true and the proof in the card is complete. I found no hidden quantifier error. Four sentences outside the Statement are loosely worded (Section 7); none affects the Statement.

## 1. The proof, step by step

Notation: $c=(N+1)/(2N)$, which is the constant $(1+1/N)/2$ of S42002. For a nonzero linear $\Lambda:\mathbb C^N\to\mathbb C^{a\times b}$ write $R(\Lambda)=\max_\varphi\mathrm{rank}\,\Lambda(\varphi)$.

What S42002 gives, exactly: for EVERY nonzero complex-linear $\Lambda:\mathbb C^N\to\mathbb C^{a\times b}$ there EXISTS a stabilizer state $s$ (depending on $\Lambda$) with $\mathrm{rank}\,\Lambda(s)\ge c\,R(\Lambda)$. There is no hypothesis linking $\Lambda$ to stabilizer states, and no restriction on $a,b$.

**Step 0. $B_k\ge1$ and all maxima exist.** Ranks are integers in $[0,\min(a,b)]$, so $B_k$, $C_k$, $R_k$ are maxima of bounded integer sets and exist. Product vectors span $(\mathbb C^N)^{\otimes k}$, so a linear map that vanishes on all of them is zero; since $\Phi\ne0$, $B_k\ge1$. Fix $\psi_1,\dots,\psi_k$ with $\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k)=B_k$. Check: correct. The card's proof does not say "$B_k\ge1$" in words; `01-barrier.md` step (a) does. It is needed (for nonzero $L_1$) and it is true.

**Induction claim $P(j)$, $0\le j\le k$.** There are stabilizer states $s_1,\dots,s_j$ with
$$m_j:=\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_j\otimes\psi_{j+1}\otimes\dots\otimes\psi_k)\ \ge\ c^jB_k .$$
$P(0)$ is Step 0.

**Step $i$ ($1\le i\le k$), given $s_1,\dots,s_{i-1}$ from $P(i-1)$.** These $i-1$ states and the vectors $\psi_{i+1},\dots,\psi_k$ are now fixed. Put $L_i(\varphi)=\Phi(s_1\otimes\dots\otimes s_{i-1}\otimes\varphi\otimes\psi_{i+1}\otimes\dots\otimes\psi_k)$.

- Complex-linear in $\varphi$? Yes. The tensor product is linear in each factor when the others are fixed, so $\varphi\mapsto s_1\otimes\dots\otimes\varphi\otimes\dots\otimes\psi_k$ is a complex-linear map $\mathbb C^N\to(\mathbb C^N)^{\otimes k}$, and $\Phi$ is complex-linear.
- Nonzero? Yes: $L_i(\psi_i)$ is the matrix of $P(i-1)$, of rank $m_{i-1}\ge c^{i-1}B_k>0$. This uses $B_k\ge1$ and $c>0$.
- Largest rank? $R(L_i)\ge\mathrm{rank}\,L_i(\psi_i)=m_{i-1}$, because $\psi_i$ is one of the vectors in the maximum. Only this lower bound is used. (Also $R(L_i)\le B_k$, since every value of $L_i$ is a value of $\Phi$ on a product vector; not needed.)
- Apply S42002 to $L_i$: there is a stabilizer state $s_i$ with $\mathrm{rank}\,L_i(s_i)\ge c\,R(L_i)\ge c\,m_{i-1}\ge c^iB_k$.
- $L_i(s_i)=\Phi(s_1\otimes\dots\otimes s_i\otimes\psi_{i+1}\otimes\dots\otimes\psi_k)$, so $m_i\ge c^iB_k$: this is $P(i)$. The same matrix is $L_{i+1}(\psi_{i+1})$, which is what makes the next step start.

**End.** $P(k)$ gives stabilizer states with $\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)\ge c^kB_k$, and $C_k$ is the maximum over all $k$-tuples of stabilizer states, so $C_k\ge c^kB_k$. The constant compounds to $c^k=((N+1)/(2N))^k$ because each step multiplies the guaranteed rank by $c$ and the guarantee of step $i$ is the input of step $i+1$.

**Quantifier order.** $\Phi$ is given; then $(\psi_1,\dots,\psi_k)$; then $s_1$, depending on $\psi_2,\dots,\psi_k$; then $s_2$, depending on $s_1$ and $\psi_3,\dots,\psi_k$; and so on. At each step S42002 is applied to ONE map, fully determined by the earlier choices. No stabilizer state has to work for two maps at once, no statement uniform over tuples is used, and no joint property of the tuple $(s_1,\dots,s_k)$ is used. $C_k$ is a maximum over all tuples, so a tuple built adaptively is admissible.

**Is anything used that S42002 does not give?** No. I looked for these and found none of them used:
- a lower bound on the rank at the diagonal $s\otimes s$ (not claimed; $C_k$ is over tuples with independent entries);
- the design property of products of stabilizer states on the tensor power (not used; the comparison is with $B_k$, the largest rank on product vectors, not with the largest rank on all tensors, and the Statement says so);
- that the unfixed $\psi_{i+1},\dots,\psi_k$ be stabilizer states (they are arbitrary, which is harmless: S42002 has no hypothesis on the map);
- equality $R(L_i)=m_{i-1}$ (only $\ge$ is used).

**A point that could have been a trap and is not.** The Statement compares $C_k$ with $B_k$, not with $\max_\omega\mathrm{rank}\,\Phi(\omega)$ over all tensors $\omega$. The latter comparison is false: $\Phi(u\otimes v)=uv^{\mathsf T}$ has $C_2=B_2=1$ and rank $N$ on a maximally entangled $\omega$. The card does not claim it. For the application the comparison with $B_k$ is the right one, since $\psi^{\otimes k}$ is a product vector.

Verdict on the induction: correct, complete, each step checked.

## 2. The "in particular"

- $\psi^{\otimes k}$ is the product vector with $\psi_1=\dots=\psi_k=\psi$, so $\mathrm{rank}\,\Phi(\psi^{\otimes k})\le B_k$ for every $\psi$ and $R_k\le B_k$. Correct.
- Strictness. From the main inequality, $B_k\le c^{-k}C_k=\big(\frac{2N}{N+1}\big)^kC_k$. Since $\frac{2N}{N+1}<2$ and $C_k\ge c^kB_k>0$ (so $C_k\ge1$), we get $B_k<2^kC_k$. The strict inequality needs $C_k>0$, which holds. Correct.
- $R_k$ is well defined for every $\Phi$ (a maximum of integers in $[0,\min(a,b)]$). It can be $0$ while $B_k>0$: the antisymmetric map of Section 3(d) has $R_2=0$, $B_2=2$. The Statement then reads $0\le B_k<2^kC_k$, which is true and says nothing about $R_k$ beyond $R_k\le B_k$. There is no division in the Statement, so nothing is ill defined. In the Description the ratio $R_k/C_k$ is well defined because $C_k\ge1$.
- At $k=1$ the Statement is the Statement of S42002 ($B_1=R$, $C_1=\max_s\mathrm{rank}\,\Phi(s)$). Correct.

## 3. Small cases by hand

All at $n=1$, $N=2$, $k=2$. Stabilizer states (up to scalars, which do not change ranks): $0=(1,0)$, $1=(0,1)$, $\pm=(1,\pm1)$, $\pm i=(1,\pm i)$. They form three orthogonal pairs $\{0,1\}$, $\{+,-\}$, $\{+i,-i\}$; two states from different pairs have overlap of modulus $1/\sqrt2$ after normalisation. So each stabilizer state is orthogonal to exactly one of the six. The claimed bound is $C_2\ge\frac9{16}B_2$.

**(a) $\Phi(u\otimes v)=uv^{\mathsf T}$.** Rank $1$ whenever $u,v\ne0$. $B_2=R_2=C_2=1$. Bound: $1\ge\frac9{16}$. Holds.

**(b) $\Phi(u\otimes v)=\mathrm{diag}(u_0v_0,u_1v_1)$.** $B_2=R_2=2$ at $u=v=(1,1)$, which is the stabilizer state $+$, so $C_2=2$. Bound: $2\ge\frac98$. Holds.

**(c) $\Phi(u\otimes v)=\mathrm{diag}(u_0v_0,u_0v_1,u_1v_0,u_1v_1)$.** Same: $B_2=R_2=C_2=4$ at $(+,+)$. Holds.

**(d) $\Phi(u\otimes v)=uv^{\mathsf T}-vu^{\mathsf T}$.** At $N=2$ this is $(u_0v_1-u_1v_0)\begin{pmatrix}0&1\\-1&0\end{pmatrix}$: rank $2$ when $u,v$ are linearly independent, $0$ otherwise. So $R_2=0$ and $B_2=2$. Two distinct stabilizer states are not proportional, so $C_2=2$. Bound: $2\ge\frac98$. Holds. "In particular": $0\le2<8$. This case shows that $C_2$ must be taken over pairs $(s,s')$ with $s'\ne s$ allowed (on $s\otimes s$ the rank is $0$); the Statement does take it over all pairs, and so does the certificate, whose cross terms are $s_j\otimes s_l$ with $j\ne l$. (For general $N$ the same map has rank $2$ on independent pairs and $B_2=C_2=2$, $R_2=0$.)

**(e) The diagonal map with the 36 forms $\langle s|u\rangle\langle s'|v\rangle$, $(s,s')$ over ordered pairs of stabilizer states.** The value is a $36\times36$ diagonal matrix, so its rank is the number of forms that do not vanish.
- $B_2=36$: take $u=v=(1,2)$. Then $\langle0|u\rangle=1$, $\langle1|u\rangle=2$, $\langle\pm|u\rangle\propto1\pm2$, $\langle\pm i|u\rangle\propto1\mp2i$, all nonzero, so all 36 products are nonzero.
- $R_2=36$: the same point has $u=v$.
- $C_2=25$: at a pair of stabilizer states $(t,t')$ the form indexed by $(s,s')$ is nonzero iff $s\not\perp t$ and $s'\not\perp t'$. Exactly $5$ of the six $s$ are not orthogonal to $t$ and exactly $5$ of the six $s'$ are not orthogonal to $t'$. So the rank is $25$ at EVERY pair $(t,t')$, and $C_2=25$.
- Both numbers of the notes are confirmed. Bound: $25\ge\frac9{16}\cdot36=20.25$. Holds. Ratio $R_2/C_2=\frac{36}{25}=1.44<4$.

**(f) One more, from `02-construction.md`: $\Phi(u\otimes v)=\begin{pmatrix}u_0v_0&u_1v_1\\u_0v_1&u_1v_0\end{pmatrix}$.** Determinant $u_0u_1(v_0^2-v_1^2)$. $B_2=R_2=2$. At $(+,+)$ the rank is $1$; at $(+,+i)$ the determinant is $1\cdot(1-(-1))=2$, rank $2$. $C_2=2$. Holds. (Also at the diagonal pair $(+i,+i)$ the determinant is $i\cdot2\ne0$.)

**(g) Independent check for small ranks, not using S42002.** A $t\times t$ minor of $\Phi(u\otimes v)$ is a polynomial of bidegree $(t,t)$ in $(u,v)$. At $n=1$ a nonzero binary form of degree $t$ has at most $t$ projective zeros, and there are six stabilizer points. If all $t\times t$ minors vanish at all 36 pairs and $t\le5$, then for each stabilizer $s'$ the minor is a binary form in $u$ of degree $t\le5$ with six zeros, hence zero for all $u$; then for each fixed $u$ it is a binary form in $v$ with six zeros, hence zero. So at $n=1$: $C_2\le4$ forces $B_2=C_2$. A map with $B_2>C_2$ at $n=1$ needs $C_2\ge5$ and $B_2\ge6$. This is consistent with the theorem ($B_2\le\frac{16}9C_2$) and stronger for small ranks. It also shows that no hand-sized non-diagonal example can break the theorem at $n=1$.

**(h) An S42002-free proof of the theorem at $n=1$, all $k$.** For a nonzero linear $\Lambda:\mathbb C^2\to\mathbb C^{a\times b}$ with largest rank $R$, compress to $R\times R$ so that $\det\Lambda(\varphi)$ is a nonzero binary form of degree $R$. If $\Lambda(p)$ has corank $d$ at a point $p$, the form vanishes at $p$ to order at least $d$ (every derivative of order less than $d$ along a line through $p$ is a sum of terms each containing a minor of size more than $R-d$ of $\Lambda(p)$). The multiplicities of the zeros add up to $R$, so the six stabilizer points have total corank at most $R$, and one of them has corank at most $\lfloor R/6\rfloor$: $\max_s\mathrm{rank}\,\Lambda(s)\ge\lceil5R/6\rceil$. Feeding this into the induction of Section 1 in place of S42002 gives $C_k\ge(\frac56)^kB_k$ at $n=1$, which is stronger than the card's $(\frac34)^k$ and is attained at $k=2$ by (e). So at $n=1$ the Statement holds independently of S42002, and the value $\frac{36}{25}$ quoted in the Description is right for all bilinear maps, not only diagonal ones.

No small case breaks the Statement.

## 3. Small cases by hand

(pending)

## 4. Side claims in the Description

**(a) The certificate and "at most $\chi\ge2$". Correct, with one notational slip.**
If $\psi=\sum_{j\le r}c_js_j$ then by multilinearity $\psi^{\otimes k}=\sum_{j_1,\dots,j_k}c_{j_1}\cdots c_{j_k}\,s_{j_1}\otimes\dots\otimes s_{j_k}$, a sum of $r^k$ terms. Each $\Phi(s_{j_1}\otimes\dots\otimes s_{j_k})$ has rank at most $C_k$, and rank is subadditive, so $\mathrm{rank}\,\Phi(\psi^{\otimes k})\le r^kC_k$, that is
$$\chi(\psi)^k\ \ge\ \frac{\mathrm{rank}\,\Phi(\psi^{\otimes k})}{C_k(\Phi)} .$$
The Description writes this as "$r^k\ge R_k/C_k$". As written that inequality holds only for a $\psi$ that attains $R_k$; for a given $\psi$ the numerator is $\mathrm{rank}\,\Phi(\psi^{\otimes k})$, which is at most $R_k$. The conclusion is unaffected: the right side is at most $R_k/C_k<2^k$, so the certified statement is $\chi(\psi)\ge\lceil q^{1/k}\rceil$ with $q<2^k$, hence at most $\chi(\psi)\ge2$ (and nothing when $q\le1$). This holds for every $k$ and $n$, including $k$ depending on $n$, because the bound $2^k$ is matched by the count $r^k$ at $r=2$ for every $k$.

**(b) The supremum of $R_k/C_k$ is $\rho_1(n)^k$. Correct; "attained" should read "approached".**
Here $\rho_1(n)=\sup_{\Lambda\ne0}R(\Lambda)/C(\Lambda)$ over all $a,b$, with $C(\Lambda)=\max_s\mathrm{rank}\,\Lambda(s)$. It is finite, at most $\frac{2N}{N+1}$, by S42002.
- Upper bound. By definition of the supremum, every nonzero linear $\Lambda$ has $C(\Lambda)\ge R(\Lambda)/\rho_1$, and $C(\Lambda)$ is attained at some stabilizer state (finite set). Run the induction of Section 1 with $1/\rho_1$ in place of $c$: $C_k\ge B_k/\rho_1^k\ge R_k/\rho_1^k$. Checked.
- Lower bound. For a linear $\Phi_1$ define $\Phi$ on product vectors by the Kronecker product $\Phi_1(\psi_1)\otimes\dots\otimes\Phi_1(\psi_k)$. This is multilinear, so it defines a linear map on $(\mathbb C^N)^{\otimes k}$, nonzero if $\Phi_1\ne0$. Rank is multiplicative under Kronecker products: if $A=X_1\begin{pmatrix}I_p&0\\0&0\end{pmatrix}Y_1$ and $B=X_2\begin{pmatrix}I_q&0\\0&0\end{pmatrix}Y_2$ with $X_i,Y_i$ invertible, then $A\otimes B=(X_1\otimes X_2)(D_p\otimes D_q)(Y_1\otimes Y_2)$ and $D_p\otimes D_q$ is a $0/1$ diagonal block with $pq$ ones. Hence $\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k)=\prod_i\mathrm{rank}\,\Phi_1(\psi_i)$. The factors are nonnegative and chosen independently, so $C_k(\Phi)=C_1(\Phi_1)^k$ and $B_k(\Phi)=R_1(\Phi_1)^k$; on the diagonal $R_k(\Phi)=\max_\psi(\mathrm{rank}\,\Phi_1(\psi))^k=R_1(\Phi_1)^k$. So $R_k/C_k=(R_1/C_1)^k$, and since $x\mapsto x^k$ is increasing and continuous, the supremum over $\Phi_1$ is $\rho_1^k$. Checked.
- "Attained by tensor powers": the supremum is attained if $\rho_1(n)$ is attained by some $\Phi_1$, and otherwise only approached. At $n=1$ it is attained ($R=6$, $C=5$). For general $n$ nobody knows $\rho_1(n)$, so "attained" is not established. This is a wording point; the value of the supremum is as claimed.
- "At $n=1$, $36/25$ for $k=2$": correct, by Section 3(e) and 3(h) of this report (which give $\rho_1(1)=\frac65$ without the unrefereed part of the second referee report of S42002).

**(c) Antilinear slots. Correct.**
How exactly: let $\Phi$ be a map of $k$ vectors, complex-linear in the slots of a set $S$ and antilinear in the others. Put $\Phi'(w_1,\dots,w_k)=\Phi(w_1',\dots,w_k')$ with $w_i'=w_i$ for $i\in S$ and $w_i'=\bar w_i$ (entrywise conjugate in the computational basis) otherwise. $\Phi'$ is multilinear, so it is a linear map on $(\mathbb C^N)^{\otimes k}$ and the theorem applies to it. Conjugation is a bijection of $\mathbb C^N$, so $B_k(\Phi')=B_k(\Phi)$ and $\Phi'$ is nonzero iff $\Phi$ is. For $C_k(\Phi')=C_k(\Phi)$ one needs the set of stabilizer states to be closed under entrywise complex conjugation. It is: if $s$ is the common $+1$ eigenvector of a stabilizer group $G$ (abelian, order $2^n$, $-I\notin G$), then $\bar s$ is the common $+1$ eigenvector of $\bar G=\{\bar g\}$; entrywise conjugation is a group automorphism of the matrix group, it maps each Pauli string to $\pm$ itself ($\bar X=X$, $\bar Z=Z$, $\bar Y=-Y$), and $\overline{-I}=-I$, so $\bar G$ is again a stabilizer group. (Equivalently, in the form $\sum_{x\in A}i^{l(x)}(-1)^{q(x)}|x\rangle$ conjugation replaces $q$ by $q+l$.) So the theorem holds for such $\Phi$ with the same constant.
"Every complex-linear function of $\psi\psi^\dagger$ is covered": a complex-linear $\Lambda$ on $N\times N$ matrices gives the linear map $\Phi(u\otimes w)=\Lambda(u\,w^{\mathsf T})$ on $\mathbb C^N\otimes\mathbb C^N$, and $\Lambda(\psi\psi^\dagger)=\Phi(\psi\otimes\bar\psi)$ is its value on a product vector. So $\mathrm{rank}\,\Lambda(\psi\psi^\dagger)\le B_2(\Phi)<4\,C_2(\Phi)$, and $C_2(\Phi)=\max_{s,s'}\mathrm{rank}\,\Lambda(|s\rangle\langle s'|)$ by closure under conjugation. The free terms of the count are the $r^2$ operators $|s_j\rangle\langle s_l|$. Checked.

**(d) The Scope paragraph on the symmetric count. Correct; "about $k+1$" is an upper limit.**
- Let $\Phi$ be linear on $\mathrm{Sym}^k(\mathbb C^N)$ and $\Pi$ the symmetriser, a linear projection of $(\mathbb C^N)^{\otimes k}$ onto $\mathrm{Sym}^k$. Then $\Phi\circ\Pi$ is linear on the tensor power, nonzero iff $\Phi\ne0$ ($\Pi$ is onto). By definition $C_k^\vee(\Phi)=\max\mathrm{rank}\,\Phi(\Pi(s_1\otimes\dots\otimes s_k))=C_k(\Phi\circ\Pi)$. Since $\Pi\psi^{\otimes k}=\psi^{\otimes k}$, $R_k(\Phi\circ\Pi)=R_k(\Phi)$. The theorem for $\Phi\circ\Pi$ gives $R_k(\Phi)<2^kC_k^\vee(\Phi)$. Checked.
- Count: for $\psi=\sum_{j\le r}c_js_j$, $\psi^{\otimes k}=\sum_J\binom{k}{J}c^J\,\Pi(s_{j_1}\otimes\dots\otimes s_{j_k})$, the sum over multisets $J$ of size $k$ from $\{1,\dots,r\}$ with multinomial coefficients. There are $\binom{r+k-1}{k}$ multisets, so $\binom{\chi(\psi)+k-1}{k}\ge\mathrm{rank}\,\Phi(\psi^{\otimes k})/C_k^\vee$ (same slip as in (a) if written with $R_k$). Checked. $\binom{2+k-1}{k}=\binom{k+1}{k}=k+1$: correct. So excluding $r=2$ needs a ratio above $k+1$, and $k+1<2^k$ for $k\ge2$: the barrier leaves that room. This matches the Statement of S42007.
- "Room to certify rank up to about $k+1$": excluding $\chi=r$ needs $\binom{r+k-1}{k}<2^k$. For $r\ge k+1$, $\binom{r+k-1}{k}\ge\binom{2k}{k}=\prod_{i\le k}\frac{k+i}{i}\ge2^k$, so $r\le k$ and the most that could be certified is $\chi\ge k+1$. That is an upper limit, sharp as a limit only for $k\le2$. I recomputed the exact thresholds (largest certifiable statement $\chi\ge m$): $m=2$ for $k=1$; $3$ for $k=2,3$; $4$ for $k=4,5,6$; $5$ for $k=7,8,9$; $6$ for $k=10$ (for example $\binom64=15<16<\binom74$, $\binom{10}7=120<128<\binom{11}7$, $\binom{14}{10}=1001<1024$). These agree with both notes. The asymptotic constant $0.294$ of the notes also checks: at $\alpha=0.294$, $(1+\alpha)H_2(\alpha/(1+\alpha))\approx1.294\times0.773\approx1.000$.
- "Not covered: counts refined by coincidence patterns, rank arguments using more than subadditivity, real-linear maps": correct as a scope statement; the theorem says nothing about them.

**Other sentences of the Description.**
- "Products of stabilizer states are not a 2-design on the tensor product": correct (for instance $\Phi(u\otimes v)=uv^{\mathsf T}$ has rank $1$ on all of them and rank $N$ on an entangled tensor, which a 2-design could not allow under S42002).
- "An explicit map on which the single second-moment average loses a factor $R$ is in `01-barrier.md`": I checked the example $\Phi_\epsilon(u\otimes v)=c\,uv^{\mathsf T}+\epsilon\,\mathrm{diag}(u\circ v)$ of Section 2 there: the balance $\sum A_{xy}A_{xy}^\dagger=(1+2c\epsilon)I$, the value $cJ+\epsilon I$ at $u=v=(1,\dots,1)$ (invertible, so $B_2=R_2=C_2=N$), the marginal $\rho_{1a}$ and $\pi_{1a}\ge(1-\epsilon^2+2c\epsilon)^2N^2$, and $\pi_{12}=O(1)$. With the moment formulas of Proposition 1.1 there (which I re-derived from $\mathbb E\,P_s^{\otimes2}=(I+F)/(N(N+1))$) the one-shot bound tends to about $1$ against the truth $N$. Correct.
- "Exact values for diagonal maps": for $n=1$ confirmed in Section 3(e) (a nonzero bilinear form vanishes on at most $11$ of the $36$ pairs: at most $6$ if its matrix has rank $2$, at most $6+6-1$ if rank $1$). For $n\ge2$ (the value $\frac{16}9$, Proposition 3.1 of `01-barrier.md`): the reduction to the hyperplane number $p_n$ is a correct induction; the input $p_2=\frac34$ comes from the second referee report of S42002 and I did not check it. Label: unchecked beyond $n=1$.

## 5. Is S42005 answered?

**Yes.** The Statement of S42005 asks whether $\sup_{n\ge1}\sup_{\Phi\ne0}R_2(\Phi)/C_2(\Phi)$ is finite, for linear $\Phi:\mathbb C^N\otimes\mathbb C^N\to\mathbb C^{a\times b}$, with $R_2=\max_\psi\mathrm{rank}\,\Phi(\psi\otimes\psi)$ and $C_2$ the largest rank on pairs of $n$-qubit stabilizer states. These are the $R_k$, $C_k$ of S42006 at $k=2$, with the same domain and the same class of maps. For $\Phi\ne0$, $C_2\ge1$, so the ratio is defined, and S42006 gives $R_2/C_2\le\big(\frac{2N}{N+1}\big)^2<4$ for every $n$ and every nonzero $\Phi$. The bound $4$ does not depend on $n$, $a$, $b$. So the supremum is finite, at most $4$.

One precision: what is proved is that every single ratio is below $4$ and that the supremum over $n$ is at most $4$. Whether the supremum over all $n$ is strictly below $4$ is not known; it equals $(\sup_n\rho_1(n))^2$, which lies in $[\frac94,4]$. The Description of S42005 says "the supremum is finite, and it is below $4$", and the summary line of `01-barrier.md` says "less than $4$"; both should say "at most $4$ (each ratio is below $4$)". The Statement of S42005 only asks for finiteness, so the answer stands.

S42005 is a question card; its status stays `stated` under the ledger rules, with the answer recorded in its Description and History. That is how it is now.

## 6. Frontmatter of S42006

- `kind: theorem`, `status: proved`: consistent; two proof pointers are attached, both files exist in the repository, and the proof is where the Evidence says (`01-barrier.md` Section 5; `02-construction.md` Parts 1 and 4, where $B_k$ is called $M_k$).
- `uses: [S0001, S42002]`: correct and complete. S0001 is the definition of stabilizer rank (exists, refereed); S42002 is the only mathematical input and is refereed. Nothing else is used by the Statement's proof. The side claims on exact values lean on the second referee report of S42002, but they are outside the Statement, and the Description says so.
- `related: [S42005, S42007, S42000, S41800]`: fine; S42005 and S42007 exist and are the right neighbours.
- `assumes`, `concludes`: empty, correct (not a reduction card).
- `referees: []`: to be filled by the coordinator with this file if the verdict is accepted.
- `tags: [flattening, barrier, certificate, 2-design, NORM-BASED]`: acceptable. `2-design` and `NORM-BASED` describe the proof of S42002, not this card's own argument, which uses only the Statement of S42002 and no norm; they are inherited labels, harmless for search. If tags are meant to describe the method of the card itself, `NORM-BASED` could be dropped; I do not insist.
- Title: plain ASCII, accurate. "certifies at most rank 2" is the ordered count, as the title says.
- Evidence: "written by two agents working independently": `02-construction.md` states it did not open `01-barrier.md`; I cannot check the converse. Both contain the same induction.

## 7. Remarks

1. The proof is short because all the work is in S42002. The induction only needs, of S42002, the form "for every nonzero linear map there is a stabilizer state losing at most the factor $c$". It would work for any family of free states with that property in each slot, with different numbers of qubits per slot.
2. Wording corrections suggested for the Description (the Statement is immutable and needs none):
   - "so $r^k\ge R_k/C_k$" should be "so $r^k\ge\mathrm{rank}\,\Phi(\psi^{\otimes k})/C_k$, which is at most $R_k/C_k$" (Section 4(a)).
   - "attained by tensor powers" should be "approached by tensor powers (attained when $\rho_1(n)$ is)" (Section 4(b)).
   - The card's proof should say in words that $B_k\ge1$ because product vectors span; it is used to make $L_1$ nonzero.
   - In S42005's Description, "below $4$" for the supremum should be "at most $4$" (Section 5).
3. A stronger form is available at no cost and is in the notes: $C_k\ge B_k/\rho_1(n)^k$. At $n=1$ this is $C_k\ge(\frac56)^kB_k$, proved in Section 3(h) without S42002.
4. What the theorem does not say, to prevent misuse: it does not bound the rank of $\Phi$ on entangled tensors by $C_k$; it does not bound the rank on the diagonal products $s^{\otimes k}$ from below; and it does not cover the symmetric count beyond the factor $2^k$ (S42007 is the open part).
5. Fixed-error versions (mentioned in `01-barrier.md`, Section 6, not in the card): the argument given there is one sentence; I read it and it is plausible, but I did not check it. Label: unchecked.

## 8. Not done

- No computation of any kind (no shell). All small cases are by hand, at $n=1$.
- S42002 was not re-refereed; its Statement is taken as given. For $n\ge2$ the theorem rests entirely on it.
- Not checked: Proposition 3.2 of `01-barrier.md` and 3.4 of `02-construction.md` (symmetric diagonal maps at $n=1$, value $\frac97$); the values $p_2=\frac34$ and $\frac{16}9$; Observation 4.6 and Proposition 4.7 of `01-barrier.md` (pattern-refined counts); the average form (Remark 3 after Corollary 4.3); the Kempf-Ness remark; the fixed-error remark. None is part of the Statement of S42006, and none is claimed in its Description except "exact values ... for diagonal maps", which I confirmed at $n=1$ only.
- I did not run `ledger/build.py` and did not edit anything under `ledger/`.
- Novelty was not examined.
