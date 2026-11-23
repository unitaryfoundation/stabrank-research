# Round 58, line 04: the tower adversary

Status: DONE. No stagnating family. Barrier: binary junk-code trees with fixed registers can never refute TG$'$ (sharp exponent $\log_2\varphi$ for every number of registers). Surviving adversary family identified: sum-free $\mathbb Z_q$-gons (open question S38373). Cards S38370–S38373 in `cards-04/`.

Target: decompositions of $W_m^{\otimes(j+1)}$ with $(1+o(1))\chi(W_m^{\otimes j})$ terms at a height $j\le C\log m$ with rank in the window $[m^{4/3},m^{2+\epsilon})$, or a barrier showing natural construction families keep a constant growth factor.

## 0 Inputs read

- Brief `00-brief.md`; TG$'$ card `round57/cards-16/S38190`; junk codes `cards-13/S38090`; code-tree barrier `cards-17/S38222` (unrefereed); product descent `cards-02/S37700`.
- Ledger rows S0317–S0368 (W-product constants $\gamma(a,b)$, S0318, S0319, S0320, S0339, S0350), S0622, S0629.
- Notation. $r_j=\chi(W_m^{\otimes j})$, $f=\lceil m/2\rceil=r_1$ ([[S0030]]). $\varphi=\frac{1+\sqrt5}2$. Monotonicity $r_{j+1}\ge r_j$ (contract one block with a functional). Code trees, nodes, pieces, leaves: exactly as in S38222 (registers fixed along the tree, leaves = products of optimal decompositions of the register factors).

Not read (no listing allowed): the spread/box cards S37940, S37883 and the files of round 57 lines 13 and 17; nothing below depends on them.

## 1 Claims

### 1.1 Code trees over any number of registers (PROVED; card S38370)

For $z\in(0,1)$ and $k\ge0$ put
$$\beta_k(z)=\min_{\mathcal C\le\mathbb F_2^k}\Big(|\mathcal C|\,z^k+\sum_{w\in\mathcal C^\perp\setminus0}z^{|w|}\Big),\qquad\beta_0=1 .$$

**Theorem A.** Let $\theta\in(0,1]$, $z=2^{-\theta}$, and suppose $\beta_{k'}(z)\ge1$ for all $k'\le k$. Then every node (S38222) over $k$ registers satisfies $h_\theta:=\sum_{\text{pieces}}\prod_b(\text{rank of the }b\text{-factor})^\theta\ \ge\ \prod_bf_b^\theta$, and every code tree for $\psi_1\otimes\cdots\otimes\psi_k$ has $N\ge(\prod_bf_b)^\theta$, $f_b=\chi(\psi_b)$. In particular:
(i) $\theta=\log_2\varphi\approx0.6942$ works for **every** $k$;
(ii) $\theta=\frac12\log_23$ works for $k\le2$ and $\theta=\frac13\log_25$ for $k\le3$ (an independent proof of S38222(b),(c));
(iii) (i) is sharp uniformly in $k$: the code trees of S38090(a) give $\chi(W_3^{\otimes k})\le8\varphi^k=8\,(2^k)^{\log_2\varphi}$.

*Proof.* **Step 1 (vertices).** Every piece has exactly one factor in register $b$, of rank $p_b=\chi(U_b)$, $n_b=\chi(V_b)$, $f_b$ or $j_b=\chi(\eta_b)$, so $h_\theta$ is homogeneous of degree $\theta$ in each register's ranks; normalise $f_b=1$. Subadditivity on $\psi=\frac12(U+V)=U-\eta=V+\eta$ gives $p+n\ge1$, $p+j\ge1$, $n+j\ge1$; replacing each rank $t$ by $\min(t,1)$ lowers $h$ and keeps these. So each register lies in $P=\{(p,n,j)\in[0,1]^3:\ p+n,\,p+j,\,n+j\ge1\}$, whose vertices are $(\frac12,\frac12,\frac12)$, $(1,0,1)$, $(0,1,1)$, $(1,1,0)$, $(1,1,1)$. With the other registers fixed, $h$ is $Ap^\theta+Bn^\theta+Cj^\theta+D$ with $A,B,C,D\ge0$, concave on $P$; replacing registers one at a time by minimising vertices, it suffices to treat vertex tuples. $h$ is nondecreasing in each coordinate, so $(1,1,1)$ may be lowered to $(1,1,0)$; swapping $U_b\leftrightarrow V_b$ (coset $a\mapsto a+e_b$, $\eta_b\mapsto-\eta_b$) turns $(0,1,1)$ into $(1,0,1)$. Writing $x_b(0),x_b(1)$ for the weights of $X_b^{(0)},X_b^{(1)}$ and $y_b(0)=1$, $y_b(1)$ for $\psi_b,\eta_b$:
$$h=\sum_{s\in a+\mathcal C}\prod_bx_b(s_b)+\sum_{w\in\mathcal C^\perp\setminus0}\prod_by_b(w_b),$$
with three register types: **B** $x_b\equiv y_b(1)=z$; **D** $x_b(0)=1,\ x_b(1)=0,\ y_b(1)=1$; **Z** $x_b\equiv1,\ y_b(1)=0$. We show $h\ge1$.

**Step 2 (a Z register $b$).** Let $\pi$ delete coordinate $b$. $\pi$ maps $a+\mathcal C$ onto $\pi a+\pi\mathcal C$ with fibres of equal size $\ge1$, so the first sum is at least the same sum over $\pi a+\pi\mathcal C$. Junk words with $w_b=1$ vanish; $w\mapsto\pi w$ is a bijection from $\{w\in\mathcal C^\perp:w_b=0\}$ onto $(\pi\mathcal C)^\perp$. Hence $h\ge h'$, the value of a node on the other $k-1$ registers (same types) with coset $\pi a+\pi\mathcal C$.

**Step 3 (a D register $b$).** If $e_b\in\mathcal C^\perp$, the junk word $w=e_b$ contributes $\prod_{b'}y_{b'}(0)=1$ and $h\ge1$. Otherwise $\mathcal C_0=\{c\in\mathcal C:c_b=0\}$ has index 2, the pieces with $s_b=1$ vanish, and $(a+\mathcal C)\cap\{s_b=0\}=a'+\mathcal C_0$ is mapped injectively by $\pi$. On $\mathcal C^\perp$ the map $\pi$ is injective (its kernel would be $\{0,e_b\}\cap\mathcal C^\perp=0$), lands in $(\pi\mathcal C_0)^\perp$, and both have dimension $k-\dim\mathcal C$; and $y_b\equiv1$. So $h=h'$ for the node on $k-1$ registers with coset $\pi a'+\pi\mathcal C_0$.

**Step 4 (all registers B).** After Steps 2–3 either $h\ge1$ or $h\ge h''$ for an all-B node on $k'\le k$ registers, where $h''=|\mathcal C|z^{k'}+\sum_{w\in\mathcal C^\perp\setminus0}z^{|w|}\ge\beta_{k'}(z)\ge1$ ($k'=0$: $h''=1$).

**Step 5 (trees).** Induction on depth: a leaf has $N=\prod f_b\ge(\prod f_b)^\theta$; at a node $N=\sum_{\text{pieces}}N_{\text{piece}}\ge h_\theta\ge(\prod f_b)^\theta$.

**(i)** MacWilliams: $\sum_{w\in\mathcal C^\perp}z^{|w|}=|\mathcal C|^{-1}\sum_{c\in\mathcal C}(1+z)^{k-|c|}(1-z)^{|c|}\ge(1+z)^k/|\mathcal C|$, all terms being $\ge0$. So the bracket in $\beta_k$ is $\ge|\mathcal C|z^k+(1+z)^k/|\mathcal C|-1\ge2\big(z(1+z)\big)^{k/2}-1$, and $z(1+z)=1$ at $z=1/\varphi$, i.e. $\theta=\log_2\varphi$.
**(ii)** $k=2$, $z^2=\frac13$: the four subspaces give $2z+2z^2$, $z+2z^2$, $3z^2$ (parity), $4z^2$; minimum $3z^2=1$; $k'=1$: $2z>1$. $k=3$, $z^3=\frac15$: $\dim\mathcal C=2$: $4z^3+z^{|u|}\ge5z^3=1$ ($\mathcal C^\perp=\langle u\rangle$); $\dim1$: $2z^3$ plus a dual with nonzero weights $\{1,1,2\}$, $\{1,2,3\}$ or $\{2,2,2\}$, each sum $\ge3z^2$, total $\ge2z^3+3z^2>1$; $\dim0$: $z^3+(1+z)^3-1>3z>1$; $\dim3$: $8z^3>1$; $k'\le2$: $3z^2=3\cdot5^{-2/3}>1$, $2z>1$.
**(iii)** S38090(a)'s random-code recursion is a code tree with product leaves; $f_b=2$; $8\varphi^k\ge2^{k\theta}$ for all $k$ forces $\theta\le\log_2\varphi$. $\square$

Remarks. (1) For each fixed $k$ the best exponent $\theta_k$ (largest $\theta$ with $\beta_{k'}(2^{-\theta})\ge1$ for $k'\le k$) is a finite computation over subspaces of $\mathbb F_2^k$; $\theta_1=1>\theta_2>\theta_3>\dots\ge\log_2\varphi$, and $k\theta_k\ge k\log_2\varphi$ is unbounded. (2) The proof of S38222(b) (vertex table, 20 multisets) is replaced by Steps 2–3, which remove every non-balanced register; this doubles as a referee check of S38222(b),(c): same exponents, different proof.

### 1.2 What code trees can do to the tower (PROVED; card S38371)

**Corollary B.** Let $f=\lceil m/2\rceil$, $\theta_2=\frac12\log_23\approx0.7925$.
(a) *Partitioned trees, at least three registers.* Every code tree for $W_m^{\otimes k}$ whose registers are $q\ge3$ fixed nonempty unions of blocks has $N\ge f^{\log_25}$ ($\log_25\approx2.3219$).
(b) *Black-box extension.* For every $\Psi\ne0$, every code tree for $\Psi\otimes W_m$ with the two registers (support of $\Psi$, new block) has $N\ge(f\chi(\Psi))^{\theta_2}$; hence $N\ge(1+\delta)\chi(\Psi)$ whenever $\chi(\Psi)\le\big(f^{\theta_2}/(1+\delta)\big)^{1/(1-\theta_2)}$, an exponent $\theta_2/(1-\theta_2)\approx3.82$ in $m$. Throughout $\chi(\Psi)<m^{3}$ the ratio is $N/\chi(\Psi)\ge f^{\theta_2}m^{-3(1-\theta_2)}=\Omega(m^{0.17})$, and $\Omega(m^{0.37-0.21\epsilon})$ for $\chi(\Psi)<m^{2+\epsilon}$.
(c) Consequently, for $0<\epsilon<\log_25-2\approx0.32$, any $\delta>0$ and all large $m$, no code tree of type (a), and no tree of type (b) with $\Psi=W_m^{\otimes j}$, is a witness to a violation of TG$'$ at $(\delta,\epsilon)$. Since TG$'$ is existential in $\epsilon$, code trees of these types can never refute TG$'$.
(d) Per added block, block-register code trees grow by at least $f^{\log_2\varphi}$ in geometric mean ($N\ge f^{k\log_2\varphi}$); codes over many blocks never push the growth factor toward $1$.

*Proof.* (a) Each register $G$ has $\chi(W_m^{\otimes|G|})\ge f$ (monotonicity). Theorem A: $q=3$ gives $N\ge(f^3)^{\frac13\log_25}$; $q\ge4$ gives $N\ge f^{q\log_2\varphi}\ge f^{2.776}$. (b) Theorem A(ii) with $k=2$, then algebra. (c) A violation at height $j$ needs $r_{j+1}<\min\{(1+\delta)r_j,m^{2+\epsilon}\}$; by S37700, $r_2\ge m^{6/5-o(1)}>(1+\delta)r_1$ for large $m$, so $j\ge2$ and $j+1\ge3$. A type (a) tree has $N\ge f^{\log_25}>m^{2+\epsilon}$. A type (b) tree with $\Psi=W_m^{\otimes j}$ has $r_j\le r_{j+1}<m^{2+\epsilon}<m^3$, so $N\ge(1+\delta)r_j$ by (b). (d) Theorem A(i) with $f_b=f$. $\square$

**Not covered** (the only fixed-partition code trees left): two registers $W_m^{\otimes a}\,|\,W_m^{\otimes b}$ with $a,b\ge2$ (so $j+1\ge4$). Theorem A gives $N\ge(r_ar_b)^{\theta_2}\ge r_2^{\log_23}$, which exceeds $m^{2+\epsilon}$ as soon as $\gamma(m,m)=r_2\ge m^{(2+\epsilon)/\log_23}=m^{1.262+0.631\epsilon}$. The proved $r_2\ge m^{6/5-o(1)}$ (S37385) falls short by $m^{0.06}$; any improvement of the second-layer exponent past $1.262$ closes this case too.

Calibration (SKETCH, upper side). For $6\mid m$, cut $W_m$ into $m/3$ cells $W_3$ and use per block the triangle $U=\sum_c\mathbf 1_{O_3}^{(c)}$, $V=\sum_c(-1)^{x_1x_2}\mathbf 1_{O_3}^{(c)}$, $\eta=\sum_c|111\rangle_c$ (ranks $\frac m3,\frac m3,\frac m6$; $\eta$ is a Clifford image of $W_{m/3}$). The random-code recursion of S38090 then gives $\chi(W_m^{\otimes k})\le8\lambda^k(m/2)^k$ with $\lambda^2=\frac23\lambda+\frac29$, $\lambda=\frac{1+\sqrt3}3\approx0.911$. So the best code trees known for $W_m$ beat products by a constant factor per block, and Theorem A says no code tree beats them by more than $f^{0.306}$ per block. The construction S38090(b) (cells of $W_3$, junk merged across cells) is itself a two-register code tree (parity node with the cell triangle above), so it is covered by (b).

Not covered by Theorem A at all: nodes over $\mathbb Z_q$ or $\mathbb F_q$ alphabets ($q$-gons in place of triangles), non-product leaves, terms entangled across registers (twisted terms), Clifford changes of the register structure.

### 1.3 Check of the coordinator's remark in the brief (PROVED; card S38372)

Let $\Psi\ne0$, $g=\chi(\Psi)$, and $\Psi\otimes W_m=\sum_{t=1}^Kc_t\tau_t$ with $K<(1+\delta)g$. Say $\tau_t$ *serves* slice $i$ if $\langle e_i|_C\tau_t\ne0$; let $s_t$ be the number of slices $\tau_t$ serves and $n_i$ the number of terms serving slice $i$. Since $\langle e_i|_C(\Psi\otimes W_m)=\Psi$, the nonzero contractions form a decomposition of $\Psi$, so $n_i\ge g$ and $\sum_ts_t=\sum_in_i\ge mg$. Hence, for every $\eta\in(0,1)$:
(a) fewer than $\frac{\delta}{\eta}g$ terms serve fewer than $(1-\eta)m$ slices (from $\sum_t(m-s_t)\le mK-mg<\delta mg$); a term serving $s$ slices has $C$-projection of dimension $\ge s-1$, so all but a $\delta/\eta$ fraction of terms have near-full $C$-projection;
(b) fewer than $\frac\delta\eta m$ slices have $n_i>(1+\eta)g$ (from $\sum_i(n_i-g)\le mK-mg<\delta mg$).
Correction: the remark's "every slice decomposition of $\Psi$ is near-optimal" holds for all but a $\delta/\eta$ fraction of the slices; counting alone allows a single slice with $n_i$ up to $g+\delta mg$, and a vanishing fraction of terms of small service. Arguments that need every slice (for instance a rigidity statement applied to one prescribed slice) must first choose a good slice; by (b) a uniformly random slice has $n_i\le(1+\eta)g$ with probability $>1-\delta/\eta$, and the expected number of terms missing a random slice is $\frac1m\sum_t(m-s_t)<\delta g$. With $K=g$ exactly (gain 1), (a) and (b) become exact: every term serves every slice and every slice decomposition is optimal; then every term's $C$-support contains the affine hull of $\{e_1,\dots,e_m\}$, the odd-weight hyperplane $O_m$, so cancellation must happen on all of $O_m\setminus\{e_i\}$. This is where $W_m$ differs from $T$: the slices of $T$ are its whole support, an affine set, and no cancellation is needed for $\chi(T\otimes T)=\chi(T)$.

### 1.4 The family Theorem A leaves open: junk codes over $\mathbb Z_q$ (PROVED identities; OPEN existence; card S38373)

*$G$-gon identity* (PROVED). Let $G$ be a finite abelian group, $X_b^{(\alpha)}$ ($\alpha\in G$) vectors on register $b$, $\eta_b^{(\chi)}=\frac1{|G|}\sum_\alpha\overline{\chi(\alpha)}X_b^{(\alpha)}$ for $\chi\in\hat G$, so $\psi_b:=\eta_b^{(1)}$ is the average and $X_b^{(\alpha)}=\sum_\chi\chi(\alpha)\eta_b^{(\chi)}$. For a subgroup $\mathcal C\le G^k$ and $\mathcal C^\perp=\{\vec\chi:\prod_b\chi_b(s_b)=1\ \forall s\in\mathcal C\}$,
$$\frac1{|\mathcal C|}\sum_{s\in\mathcal C}\bigotimes_bX_b^{(s_b)}=\sum_{\vec\chi\in\mathcal C^\perp}\bigotimes_b\eta_b^{(\chi_b)}$$
(expand and use orthogonality of characters). $G=\mathbb Z_2$ is S38090.

*The counting barrier degrades* (PROVED). At the balanced point of a $\mathbb Z_q$-gon (all $q$ vertices and all $q-1$ junks of normalised rank $1/q$, allowed by the subadditivity constraints $\sum_\alpha x_\alpha\ge1$, $x_\alpha+\sum_{\chi\ne1}y_\chi\ge1$), the two-register node with $\mathcal C=\{(s,-s)\}$ (dual $\{(\chi,\chi)\}$) has $h_\theta=(2q-1)q^{-2\theta}$. So a Theorem-A count over $\mathbb Z_q$-gons can give at most the exponent $\frac12\log_q(2q-1)\to\frac12$, i.e. nothing below $f^{3/2+o(1)}$ at three blocks: the cap $m^{2+\epsilon}$ is no longer out of reach by counting.

*Symmetric gons with all vertices nonzero are tied to the second layer* (PROVED). Let $q$ be prime and $W_m=\frac1q\sum_{\alpha}X^{(\alpha)}$ with $1\le\chi(X^{(\alpha)})\le a$ for all $\alpha$ and $\chi(\eta^{(\chi)})\le b$ for $\chi\ne1$. The parity-check node $\{s_1+s_2+s_3=0\}$ (dual $\{(\chi,\chi,\chi)\}$) and the node $\{(s,-s)\}$ give $r_3\le q^2a^3+(q-1)b^3$ and $r_2\le qa^2+(q-1)b^2$. If the first bound is $<m^{2+\epsilon}$ then ($qa\ge f$) $a<4m^\epsilon$, $qa<m^{1+\epsilon/2}$, $(q-1)b^3<m^{2+\epsilon}$, hence $r_2\le4m^{1+3\epsilon/2}+m^{(4+2\epsilon)/3}q^{1/3}\le2m^{5/3+5\epsilon/6}$. So under S0338 ($\gamma(m,m)\ge cm^2$) such nodes never put $W_m^{\otimes3}$ below $m^{2+\epsilon}$ for $\epsilon<\frac25$.

*Sum-free supports remove all product pieces* (PROVED). If the vertices vanish off a set $A\subseteq\mathbb Z_q$ with no solution of $s_1+s_2+s_3\equiv0$ in $A$ (e.g. the middle third $q/3<\alpha<2q/3$), the parity-check node has no product pieces and reads $W_m^{\otimes3}=-\sum_{\chi\ne1}(\eta^{(\chi)})^{\otimes3}$; if also $-2A\cap A=\emptyset$ (true for the middle third), the node $\{(s,-2s)\}$ (dual $\{(\chi^2,\chi)\}$) reads $W_m^{\otimes2}=-\sum_{\chi\ne1}\eta^{(\chi^2)}\otimes\eta^{(\chi)}$. With $y_\chi=\chi(\eta^{(\chi)})$:
$$r_2\le\sum_{\chi\ne1}y_\chi^2,\qquad r_3\le\sum_{\chi\ne1}y_\chi^3 .$$
With stabilizer junks ($y_\chi=1$) both bounds equal $q-1$: this is the only mechanism I found whose *upper bounds* on the tower do not grow from height 2 to height 3, i.e. the exact shape of a stagnating family. Necessary conditions: a vanishing vertex gives $W_m=-\sum_{\chi\ne1}\chi(\alpha)\eta^{(\chi)}$, so $\sum_{\chi\ne1}y_\chi\ge f$; and for $q$ prime the uncertainty principle on $\mathbb Z_q$ ($|\mathrm{supp}\,F|+|\mathrm{supp}\,\hat F|\ge q+1$) applied to $\alpha\mapsto X^{(\alpha)}(e_i)$, supported in $A$ with $\hat F(1)=W_m(e_i)\ne0$, shows that each $e_i$ lies in the support of at least $q-|A|$ junks, so on average a junk's support contains $\ge(1-|A|/q)m$ unit vectors: the junks must be near-full on the block, exactly as S38372 demands of any stagnating decomposition. Existence of such gons (stabilizer or low-rank junks, $q\le m^{2+\epsilon}$) is OPEN; it is the precise question S38373.

## 2 Obstruction

What a refutation of TG$'$ needs (PROVED, from S37700 and monotonicity): for every $\epsilon>0$, infinitely many $m$ with $\chi(W_m^{\otimes3})<m^{2+\epsilon}$, plus at the violating height $j\ge2$ a *lower* bound $\chi(W_m^{\otimes j})>\chi(W_m^{\otimes(j+1)})/(1+\delta)$; a violation at $j=2$ forces $\chi(W_m^{\otimes3})<(1+\delta)\gamma(m,m)=O(m^2)$ (S0319: $\gamma(m,m)=O(m^2)$). This is the contrapositive of S38192 and gives nothing new by itself; what this line adds is where such decompositions can and cannot come from.

- Closed (S38370, S38371): binary junk codes in every arrangement with fixed registers, except two registers of $\ge2$ blocks each, which closes as soon as $\gamma(m,m)\ge m^{1.262+0.631\epsilon}$; also the cell constructions of S38090(b). Codes over many blocks never push the growth factor toward 1 (geometric growth $\ge\lceil m/2\rceil^{\log_2\varphi}$ per block).
- Closed under S0338 (Section 1.4): $\mathbb Z_q$-gon nodes with all vertices nonzero and uniform rank bounds, for $\epsilon<\frac25$.
- **Surviving configuration (OPEN, S38373):** a $\mathbb Z_q$-gon of $W_m$ supported on a 3-sum-free set $A$, with $\sum_{\chi\ne1}\chi(\eta^{(\chi)})^3<m^{2+\epsilon}$. It turns $W_m^{\otimes3}$ (and, for the middle third, $W_m^{\otimes2}$) into sums over the nontrivial characters only, so stabilizer junks would give the same upper bound $q-1$ at heights 2 and 3. Any such gon has near-full junks (uncertainty principle on $\mathbb Z_q$), $q\ge m^{32/25-o(1)}$, and $\sum_\chi\chi(\eta^{(\chi)})\ge\lceil m/2\rceil$. Restatement-checked in the card.
- Not attempted: twisted terms (entangled across the new block) outside gon identities; S38372 records what any such family must satisfy (near-full service for all but a $\delta/\eta$ fraction of terms, near-optimal slices for all but a $\delta/\eta$ fraction of slices, and a $g$-term cancellation on every point of $O_m$ of weight $\ge3$ at gain exactly 1).

For the TG$'$ side the smallest statement this line can offer: **a negative answer to S38373 together with $\gamma(m,m)\ge m^{1.262+c}$** (for a $c>0$) excludes the junk-code constructions treated here (binary code trees in every fixed-register arrangement; single $\mathbb Z_q$ nodes, symmetric with nonzero vertices under S0338, or sum-free) as TG$'$ counterexamples at small $\epsilon$. Still open even inside junk codes: multi-level $\mathbb Z_q$ trees and gons with non-uniform ranks on non-sum-free supports. It does not prove TG$'$: general twisted decompositions remain.

## Hand-back

- PROVED (S38370): code-tree barrier for any number $k$ of registers: $N\ge(\prod_b\chi(\psi_b))^{\theta}$ whenever the balanced code minima $\beta_{k'}(2^{-\theta})\ge1$ ($k'\le k$); $\theta=\log_2\varphi$ for all $k$ (sharp, $W_3$ random codes), $\frac12\log_23$ ($k\le2$), $\frac13\log_25$ ($k\le3$). New proof (vertex reduction by puncturing/shortening + MacWilliams) doubles as a check of S38222(b),(c).
- PROVED (S38371): code trees cannot refute TG$'$: $\ge3$ registers give $\ge\lceil m/2\rceil^{\log_25}$; old-tower|new-block trees gain $\ge m^{0.17}$ for all $\chi(\Psi)<m^3$; codes over many blocks keep geometric growth $\ge\lceil m/2\rceil^{0.694}$ per block. Uncovered: two registers of $\ge2$ blocks each, closed once $\gamma(m,m)\ge m^{1.262+0.631\epsilon}$.
- PROVED (S38372): check of the brief's remark: near-full service and near-optimal slices hold for all but a $\delta/\eta$ fraction, not for every slice; gain exactly 1 forces cancellation on all of $O_m$.
- PROVED (file 1.4): $\mathbb Z_q$-gon junk identity; balanced $\mathbb Z_q$ nodes degrade the counting exponent to $\to\frac12$; symmetric all-nonzero gons excluded under S0338 for $\epsilon<\frac25$.
- OPEN (S38373): sum-free $\mathbb Z_q$-gons with cheap junk cubes, the one junk-code family whose tower upper bounds can stagnate.
